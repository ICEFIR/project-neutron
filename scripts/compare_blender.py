"""Compare corresponding details, allowing for different framing in each shot."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "docs/assets/concept"
OUT = ROOT / ".agent-tmp/blender-detail"
# Centers and widths in thousandths of frame dimensions. The panels share a
# 16:9 aspect ratio with the source frames. Recalibrate after camera changes.
SHOTS = {
    "skybattle": ("banner-skybattle", [
        ("Breech, copper bus bars and feed", (314, 521, 286), (314, 521, 286)),
        ("Diagonal cheeks and header", (357, 570, 168), (357, 570, 168)),
        ("Return bends and straps", (293, 452, 146), (293, 452, 146)),
        ("Stepped shield cells", (209, 323, 164), (209, 323, 164)),
        ("Windings and beam origin", (458, 401, 236), (454, 405, 236)),
        ("Gears, casing and propellers", (393, 771, 276), (420, 719, 292)),
        ("Stores, exhaust and transom", (149, 706, 263), (154, 702, 283)),
        ("Chase guns and bow", (490, 550, 243), (517, 528, 226)),
        ("Shield contacts and salvos", (743, 496, 500), (746, 496, 500)),
    ]),
    "super-cannon": ("concept-super-cannon", [
        ("Muzzle flash and shock fronts", (188, 239, 373), (187, 253, 370)),
        ("Barrel rails and flux collars", (444, 341, 308), (465, 360, 328)),
        ("Honey hydraulic recoil cylinders", (566, 439, 226), (575, 485, 244)),
        ("Elevation wheel and carriage", (712, 499, 244), (708, 528, 282)),
        ("Truss, hoists and chains", (731, 311, 293), (732, 368, 304)),
        ("Lanterns, steam lines and armor", (573, 762, 391), (591, 747, 400)),
        ("Bridge, boom and stern", (858, 545, 278), (862, 569, 268)),
        ("Forecastle steps and lower lamps", (436, 721, 303), (442, 728, 306)),
    ]),
}


def panel(image, region):
    x, y, width = region
    left, top = x - width / 2, y - width / 2
    box = tuple(round(value * size / 1000) for value, size in zip(
        (left, top, left + width, top + width), image.size * 2))
    return ImageOps.fit(image.crop(box), (640, 360), method=Image.Resampling.LANCZOS)


def compare(shot, folder):
    reference, regions = SHOTS[shot]
    with Image.open(ART / f"{reference}.jpg") as concept, Image.open(folder / f"render-blender-{shot}.png") as render:
        sheet = Image.new("RGB", (1304, 406 * len(regions) + 8), "#161a20")
        draw = ImageDraw.Draw(sheet)
        font = ImageFont.load_default(size=19)
        for index, (label, original, current) in enumerate(regions):
            y = index * 406
            draw.text((9, y + 9), f"Concept  /  {label}", font=font, fill="#ffcf88")
            draw.text((656, y + 9), f"Cycles  /  {label}", font=font, fill="#91e4ed")
            sheet.paste(panel(concept, original), (8, y + 38))
            sheet.paste(panel(render, current), (656, y + 38))
        path = OUT / f"{shot}.png"
        sheet.save(path)
        print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=SHOTS, default="skybattle")
    parser.add_argument("--render-dir", type=Path, default=ART, help="Directory containing candidate PNGs")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    compare(args.scene, args.render_dir)
