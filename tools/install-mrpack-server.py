"""Install the server files of a Modrinth pack into a server folder.

Usage: python3 install-mrpack-server.py <server.json> <pack.mrpack> <folder>

server.json comes from a pack script (for example
pack/build-pack.py server). This script downloads each
mod, checks its SHA-512, and copies the override paths from the .mrpack.
It does not install the mod loader.
"""
import concurrent.futures
import hashlib
import json
import pathlib
import sys
import tempfile
import unicodedata
import urllib.request
import zipfile


MANIFEST = ".tismcraft-installed.json"


def checked_path(folder, name):
    """Keep installed files and cleanup inside the server, without following links."""
    path = pathlib.Path(name)
    if (path.anchor or not path.parts or ".." in path.parts or ":" in name
            or "\\" in name or path.parts[0].lower() == MANIFEST
            or (folder / path).resolve() != folder / path):
        sys.exit(f"Invalid server file path: {name}")
    return path


def digest(path):
    return hashlib.sha512(path.read_bytes()).hexdigest()


def same_entry(left, right):
    """Distinguish two names for one directory entry from separate hard links."""
    if not left.parent.samefile(right.parent):
        return False
    if left.name == right.name:
        return True
    if (unicodedata.normalize("NFD", left.name).casefold()
            != unicodedata.normalize("NFD", right.name).casefold()):
        return False
    # On a case-sensitive disk both spellings can exist as distinct links.
    names = {p.name for p in left.parent.iterdir()}
    return left.name not in names or right.name not in names


def download(entry, target, staged):
    if target.is_file() and digest(target) == entry["sha512"]:
        return False
    request = urllib.request.Request(entry["url"], headers={"User-Agent": "tismcraft/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = response.read()
    if hashlib.sha512(data).hexdigest() != entry["sha512"]:
        raise SystemExit(f"SHA-512 does not agree for {entry['url']}")
    staged.parent.mkdir(parents=True, exist_ok=True)
    staged.write_bytes(data)
    return True


def install(spec, pack, folder, staging):
    manifest = folder / MANIFEST
    if manifest.is_symlink():
        sys.exit(f"Refusing to read a linked {MANIFEST}")
    if manifest.exists():
        try:
            saved = json.loads(manifest.read_bytes())
        except ValueError:
            sys.exit(f"Cannot read {MANIFEST}. Restore it from a backup before updating.")
        if not isinstance(saved, dict) or not all(isinstance(v, str) for v in saved.values()):
            sys.exit(f"Invalid file list in {MANIFEST}")
        previous = {checked_path(folder, name): value for name, value in saved.items()}
    else:
        print("First install without a file list. Old files may remain.", file=sys.stderr)
        previous = {}

    mods = {checked_path(folder, e["path"]): e for e in spec["files"]}
    if len(mods) != len(spec["files"]):
        sys.exit("Duplicate server mod path")
    current = {path: entry["sha512"] for path, entry in mods.items()}
    # Finish all downloads and reads before replacing even a same-named mod.
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        new = sum(pool.map(lambda p: download(mods[p], folder / p, staging / p), mods))
    copied = 0
    for item in pack.infolist():
        if item.is_dir() or not any(item.filename.startswith(p) for p in spec["overrides"]):
            continue
        path = checked_path(folder, item.filename.removeprefix("overrides/"))
        data = pack.read(item)
        (staging / path).parent.mkdir(parents=True, exist_ok=True)
        (staging / path).write_bytes(data)
        current[path] = hashlib.sha512(data).hexdigest()
        copied += 1

    installed = {}
    for path in current:
        target = folder / path
        if (staging / path).is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.is_file():
                (staging / path).chmod(target.stat().st_mode & 0o777)
            (staging / path).replace(target)
        info = target.stat()
        installed.setdefault((info.st_dev, info.st_ino), []).append(target)
    for path in sorted(previous.keys() - current.keys()):
        target = folder / checked_path(folder, path.as_posix())
        if target.is_file():
            # A case-only rename can still point to the current file on macOS.
            info = target.stat()
            links = installed.get((info.st_dev, info.st_ino), ())
            if links and (info.st_nlink == 1 or any(same_entry(target, p) for p in links)):
                continue
            if digest(target) == previous[path]:
                target.unlink()
            else:
                print(f"Keeping modified file: {path}", file=sys.stderr)

    files = {path.as_posix(): value for path, value in current.items()}
    (staging / MANIFEST).write_text(json.dumps(files, indent=2, sort_keys=True) + "\n",
                                    encoding="utf-8")
    (staging / MANIFEST).replace(manifest)
    print(f"{len(mods)} mods ({new} downloaded), {copied} override files")


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_bytes())
    folder = pathlib.Path(sys.argv[3]).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(sys.argv[2]) as pack, tempfile.TemporaryDirectory(dir=folder) as temp:
        install(spec, pack, folder, pathlib.Path(temp))


if __name__ == "__main__":
    main()
