"""Install the server files of a Modrinth pack into a server folder.

Usage: python3 install-mrpack-server.py <server.json> <pack.mrpack> <folder>

server.json comes from a pack script (for example
pack/build-pack.py server). This script downloads each mod, checks its
SHA-512, and copies the override paths from the .mrpack.
It does not install the mod loader.

The script writes a list of the installed files in the server folder. The
next install uses the list to remove the files that the new release does
not have. It keeps a file that is not in the list, and a file that changed
after the install.
"""
import concurrent.futures
import hashlib
import json
import os
import pathlib
import shutil
import sys
import tempfile
import urllib.request
import zipfile


LIST = ".tismcraft-installed.json"


def sha512(data):
    return hashlib.sha512(data).hexdigest()


def inside(folder, name):
    """Give the path relative to the folder. Stop if it is not in the folder."""
    root = os.path.abspath(folder)
    path = pathlib.Path(os.path.abspath(os.path.join(root, name)))
    if not path.is_relative_to(root):
        sys.exit(f"The path is not inside the server folder: {name}")
    return path.relative_to(root).as_posix()


def read_list(folder):
    """Give the path and the SHA-512 of each file of the last install."""
    try:
        files = json.loads((folder / LIST).read_text())
        return {inside(folder, name): digest for name, digest in files.items()}
    except FileNotFoundError:
        print(f"Note: there is no {LIST}. Files of an earlier release can remain.", file=sys.stderr)
        return {}
    except (ValueError, AttributeError):
        sys.exit(f"{folder / LIST} is not correct. Restore it, or delete it to keep all old files.")


def download(entry, target, staging):
    """Put a new file in the staging folder. Return None if the target is correct."""
    if target.exists() and sha512(target.read_bytes()) == entry["sha512"]:
        return None
    request = urllib.request.Request(entry["url"], headers={"User-Agent": "tismcraft/1.0"})
    data = urllib.request.urlopen(request, timeout=120).read()
    if sha512(data) != entry["sha512"]:
        raise SystemExit(f"SHA-512 does not agree for {entry['url']}")
    staged = pathlib.Path(staging, entry["sha512"])
    staged.write_bytes(data)
    return staged


def remove_old(folder, old, new):
    """Remove the files that are in the old list and not in the new one."""
    for name in sorted(old.keys() - new.keys()):
        target = folder / name
        if not target.is_file():
            continue
        # Some disks ignore case. There, Lib.jar and lib.jar can be one file.
        if any(n.casefold() == name.casefold() and target.samefile(folder / n) for n in new):
            continue
        if sha512(target.read_bytes()) == old[name]:
            target.unlink()
        else:
            print(f"Kept {name}: it is not in this release, but it changed after the install.",
                  file=sys.stderr)


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
    pack = zipfile.ZipFile(sys.argv[2])
    folder = pathlib.Path(sys.argv[3])
    old = read_list(folder)
    mods = {inside(folder, entry["path"]): entry for entry in spec["files"]}
    overrides = {inside(folder, item.filename.removeprefix("overrides/")): pack.read(item)
                 for item in pack.infolist()
                 if not item.is_dir() and any(item.filename.startswith(p) for p in spec["overrides"])}
    new = {name: entry["sha512"] for name, entry in mods.items()}
    new.update((name, sha512(data)) for name, data in overrides.items())
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".tismcraft-", dir=folder) as staging:
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            staged = list(pool.map(lambda n: download(mods[n], folder / n, staging), mods))
        # All downloads are correct. Do not change an installed file before this line.
        for name, source in zip(mods, staged):
            if source:
                (folder / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, folder / name)
        for name, data in overrides.items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_bytes(data)
        remove_old(folder, old, new)
        (folder / LIST).write_text(json.dumps(new, indent=2, sort_keys=True) + "\n")
    downloaded = sum(source is not None for source in staged)
    print(f"{len(mods)} mods ({downloaded} downloaded), {len(overrides)} override files")


if __name__ == "__main__":
    main()
