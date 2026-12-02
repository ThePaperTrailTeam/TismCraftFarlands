"""Make the title screen resource pack of TC's Farlands.

Usage: python3 tools/draw-menu.py <out.zip>

The pack replaces the Minecraft logo and the "Java Edition" line with the
images in assets/menu/ (tools/draw-logo.py draws them). If pack/panorama/
has panorama_0.png to panorama_5.png, an in-game capture made with the
Panorama Screenshot key (F4), the pack also replaces the default title
screen panorama. Immersive Panoramas then shows each player the view
where they last left the server. pack/build-pack.py calls menu_pack().
Only the standard library.
"""
import io
import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).parent.parent
LOGO = ROOT / "assets" / "menu"
PANORAMA = ROOT / "pack" / "panorama"
TITLE = "assets/minecraft/textures/gui/title/"


def menu_pack():
    """Return the resource pack zip as bytes."""
    files = {
        TITLE + "minecraft.png": (LOGO / "minecraft.png").read_bytes(),
        TITLE + "minceraft.png": (LOGO / "minecraft.png").read_bytes(),
        TITLE + "edition.png": (LOGO / "edition.png").read_bytes(),
    }
    faces = [PANORAMA / f"panorama_{i}.png" for i in range(6)]
    if all(f.is_file() for f in faces):
        for i, f in enumerate(faces):
            files[TITLE + f"background/panorama_{i}.png"] = f.read_bytes()
    files["pack.mcmeta"] = json.dumps({"pack": {
        "pack_format": 34, "description": "TC's Farlands title screen"}}, indent=2).encode()
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path, data in sorted(files.items()):
            zf.writestr(path, data)
    return out.getvalue()


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pathlib.Path(sys.argv[1]).write_bytes(menu_pack())


if __name__ == "__main__":
    main()
