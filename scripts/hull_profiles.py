"""Draw the hull measurements from ship-inspect at one consistent scale."""
import argparse
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / ".agent-tmp/ship-audit"
PITCH = 13
INK = "#12212e"


def profiles(name):
    image = Image.new("RGB", (1320 if name == "super-cannon" else 900, 560), INK)
    draw = ImageDraw.Draw(image)
    title = ImageFont.load_default(size=27)
    label = ImageFont.load_default(size=18)
    draw.text((32, 22), "HULL STUDIES    /    One square per block", "#ffffff", font=title)
    subtitle = ("Bow left. Blue shows the hull. Gold marks the gun shoulders. Machinery excluded."
                if name == "skybattle" else
                "Citadel mesh only. Bow faces left. Guns, superstructure, rudders and machinery excluded.")
    draw.text((32, 64), subtitle,
              "#aac4d4", font=label)
    base = 110
    heading = "SKYBATTLE" if name == "skybattle" else "LEVIATHAN"
    with (OUT / f"{name}-hull.csv").open() as stream:
        reader = csv.reader(stream)
        next(reader)
        rows = [tuple(map(float, row)) for row in reader]
    if name == "skybattle":
        rows.reverse()
    beam = max(b-a for *_, a, b in rows)
    depth = max(d-c for _, _, _, c, d, _, _ in rows)
    draw.text((32, base), f"{heading}    /    {len(rows)} long    {beam:g} wide    {depth:g} deep",
              "#ffce8a", font=title)
    for view, y, color in (("PLAN", base+148, "#85c5d2"), ("SIDE", base+270, "#db9e67")):
        draw.text((32, y), view, "#ffffff", font=label)
        for i, (_, lo, hi, bottom, top, left, right) in enumerate(rows):
            x = 150+i*PITCH
            if view == "PLAN":
                first, last = left-.5, right-.5
            else:
                first, last = 3-top, 3-bottom
            for j in range(round(last-first)):
                v = round(y+(first+j)*PITCH)
                shoulder = view == "PLAN" and not lo <= left+j < hi
                draw.rectangle((x, v, x+PITCH-2, v+PITCH-2), "#ffce8a" if shoulder else color)
            if i % 10 == 0:
                draw.text((x, base+240), str(i), "#aac4d4", font=label)
    path = OUT / f"{name}-hull.png"
    image.save(path)
    print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=("skybattle", "super-cannon"), default="skybattle")
    profiles(parser.parse_args().scene)
