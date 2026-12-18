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
        ("Breech, copper bus bars and feed", (307, 493, 287), (332, 455, 280)),
        ("Windings and beam origin", (458, 401, 236), (476, 369, 236)),
        ("Gears, casing and propellers", (393, 771, 276), (440, 707, 288)),
        ("Winch, exhaust and transom", (149, 706, 263), (179, 686, 283)),
        ("Chase guns and bow", (490, 550, 243), (530, 523, 226)),
        ("Shield contacts and salvos", (743, 496, 500), (746, 496, 500)),
    ]),
    "super-cannon": ("concept-super-cannon", [
        ("Muzzle flash and shock fronts", (188, 239, 373), (187, 231, 370)),
        ("Barrel rails and flux collars", (444, 341, 308), (431, 318, 297)),
        ("Honey hydraulic recoil cylinders", (566, 439, 226), (594, 413, 229)),
        ("Elevation wheel and carriage", (712, 499, 244), (711, 462, 252)),
        ("Truss, hoists and chains", (731, 311, 293), (721, 300, 292)),
        ("Lanterns, steam lines and armor", (573, 762, 391), (595, 734, 400)),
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
    parser.add_argument("--scene", choices=SHOTS)
    parser.add_argument("--render-dir", type=Path, default=ART, help="Directory containing candidate PNGs")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for scene in [args.scene] if args.scene else SHOTS:
        compare(scene, args.render_dir)
