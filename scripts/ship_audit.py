"""Validate a ship report and make an offline viewer of the actual pixels."""
import argparse
import base64
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "docs/assets/concept"
DESIGN = ROOT / "docs/design"
OUTPUT = ROOT / ".agent-tmp/ship-audit/index.html"
SHOTS = {
    "S": ("Skybattle", 60, "banner-skybattle.jpg", "render-blender-skybattle.png"),
    "L": ("Leviathan", 64, "concept-super-cannon.jpg", "render-blender-super-cannon.png"),
}
RESULTS = ("Close", "Partial", "Missing", "Obscured")


def point(value):
    x, y = map(int, value.split(","))
    if not (0 <= x < 1344 and 0 <= y < 756):
        raise ValueError(f"Point outside 1344 × 756 grid: {value}")
    return [x, y]


def table(markdown, columns, selected):
    rows = {}
    for line in markdown.splitlines():
        if not re.match(r"^\|\s*[A-Z]+\d+", line):
            continue
        key, *fields = (field.strip() for field in line.strip("|").split("|"))
        if selected and not key.startswith(selected):
            continue
        if key in rows or len(fields) != columns or not all(fields):
            raise ValueError(f"Duplicate or malformed row: {line}")
        rows[key] = fields
    return rows


def validate(inventory, comparison, selected=None):
    shots = {selected: SHOTS[selected]} if selected else SHOTS
    original = table(inventory, 5, selected)
    audit = table(comparison, 6, selected)
    expected = [f"{prefix}{i:02d}" for prefix, (_, count, *_) in shots.items()
                for i in range(1, count + 1)]
    for name, rows in (("inventory", original), ("audit", audit)):
        delta = set(rows).symmetric_difference(expected)
        if delta:
            raise ValueError(f"Unexpected or missing {name} IDs: {sorted(delta)}")
    pairs = []
    for key in expected:
        source, name, kind, cue, role = original[key]
        label, reference, render, result, observed, check = audit[key]
        if (label, reference) != (name, source) or result not in RESULTS:
            raise ValueError(f"Check part name, reference point or result for {key}")
        pairs.append(dict(id=key, name=name, kind=kind, cue=cue, role=role, result=result,
                          observed=observed, check=check, points=[point(source), point(render)]))
    for prefix, (title, total, *_) in shots.items():
        counts = Counter(p["result"] for p in pairs if p["id"].startswith(prefix))
        summary = [title, *(str(counts[r]) for r in RESULTS), str(total)]
        if comparison.splitlines().count("| " + " | ".join(summary) + " |") != 1:
            raise ValueError(f"Update totals for {title}: {counts}")
    return pairs


def add_materials(pairs, markdown):
    choices = table(markdown, 3, pairs[0]["id"][0])
    if set(choices) != {row["id"] for row in pairs}:
        raise ValueError("Material targets must cover every selected part exactly once")
    for row in pairs:
        target, confidence, evidence = choices[row["id"]]
        if confidence not in {"Directed", "Likely", "Tentative", "Effect"}:
            raise ValueError(f"Unknown material confidence for {row['id']}")
        row["material"] = f"{target} · {confidence}. {evidence}"


def add_operations(pairs, markdown):
    operations = table(markdown, 3, pairs[0]["id"][0])
    if set(operations) != {row["id"] for row in pairs}:
        raise ValueError("Expect one operating note per component")
    for row in pairs:
        name, operation, test = operations[row["id"]]
        if name != row["name"]:
            raise ValueError(f"Operating note names the wrong part at {row['id']}")
        row.update(operation=operation, test=test)


def encode_frame(comparison, name):
    data = (ART / name).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if comparison.splitlines().count(f"- `{name}` `{digest}`") != 1:
        raise ValueError(f"Reinspect changed image {name} before revising the report")
    mime = "jpeg" if name.endswith(".jpg") else "png"
    return f"data:image/{mime};base64," + base64.b64encode(data).decode()


def images(comparison, selected=None):
    shots = {selected: SHOTS[selected]} if selected else SHOTS
    encoded = {}
    for prefix, (_, _, *files) in shots.items():
        encoded[prefix] = []
        for name in files:
            encoded[prefix].append(encode_frame(comparison, name))
    return encoded


def main():
    scenes = {"skybattle": "S", "super-cannon": "L"}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=scenes, default="skybattle")
    scene = parser.parse_args().scene
    selected = scenes[scene]
    output = OUTPUT if selected == "S" else OUTPUT.with_name(f"{scene}.html")
    comparison = (DESIGN / "ship-comparison.md").read_text()
    pairs = validate((DESIGN / "ship-anatomy.md").read_text(), comparison, selected)
    add_materials(pairs, (DESIGN / "ship-materials.md").read_text())
    add_operations(pairs, (DESIGN / "ship-operations.md").read_text())
    frames = images(comparison, selected)
    variants = []
    if selected == "S":
        for beam in (13, 15):
            variants.append(encode_frame(comparison, f"skybattle-{beam}.png"))
    payload = json.dumps(dict(rows=pairs, images=frames, variants=variants)).replace("<", r"\u003c")
    page = Path(__file__).with_name("ship_audit.html").read_text()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(page.replace("/*AUDIT*/", payload))
    print(f"Validated {len(pairs)} pairs for {scene}. Open {output.as_uri()}")


if __name__ == "__main__":
    main()
