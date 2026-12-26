"""Validate the OpenMW menu texture package with Python 3 and Pillow."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BUTTONS = ("return", "newgame", "savegame", "loadgame", "options", "credits", "exitgame")
STATES = ("", "_over", "_pressed")

def check(path, size, alpha=False):
    with Image.open(path) as image:
        image.load()
        if image.format != "DDS" or image.size != size:
            raise ValueError(f"{path}: unexpected format or size {image.format} {image.size}")
        if alpha and ("A" not in image.getbands() or image.getchannel("A").getextrema()[0] == 255):
            raise ValueError(f"{path}: missing transparency")

def main():
    check(ROOT / "textures/menu_morrowind.dds", (1920, 1080))
    for language in ("en", "ru"):
        for button in BUTTONS:
            for state in STATES:
                check(ROOT / language / "textures" / f"menu_{button}{state}.dds", (320, 64), True)
    print("Validated 43 menu textures")

if __name__ == "__main__":
    main()
