"""Reopen the published Blender sets without saving and project assembly origins for crop review."""
from collections import Counter
import csv
from pathlib import Path
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from cinematic_ships import Ship, battery_axes


def check_path(parts, source, start, direction, length):
    """Ray cast only the vessel. Smoke, scenery and the shot itself are separate objects."""
    for part in parts:
        if part == source or part.type != "MESH":
            continue
        inverse = part.matrix_world.inverted()
        ray = inverse.to_3x3() @ direction
        hit, *_ = part.ray_cast(inverse @ start, ray.normalized(), distance=ray.length * length)
        if hit:
            raise ValueError(f"{source.name} path from {start} crosses {part.name}")


def check_profiles(parts, sky):
    """Test the local surfaces, allowing each parent assembly to rotate in the shot."""
    required = {"End bell", "Turbine", "Rotor boss"} if sky else {
        "Coil", "Jacket", "Flux ring", "Muzzle frame", "Load", "Honey hydraulic recoil cylinder"
    }
    if sky:
        # S47–49. A square-only rule erases the painted diagonals on the accelerator.
        counts = Counter()
        for obj in parts:
            label = obj.name.split(".")[0]
            if label == "Shoulder filament":
                counts[label] += 1
            if label not in {"Field winding", "Copper winding", "Insulator", "Terminal"}:
                continue
            counts[label] += 1
            slopes = set()
            flats = set()
            for face in obj.data.polygons:
                x, y, z = face.normal
                if abs(x) > .00001:
                    continue
                if max(abs(y), abs(z)) > .99999:
                    flats.add((round(y), round(z)))
                elif abs(abs(y) - abs(z)) < .00001:
                    slopes.add((y > 0, z > 0))
            if len(slopes) != 4 or len(flats) != 4 or len(obj.data.polygons) != 10:
                raise ValueError(f"Restore four diagonal shoulders and four flats on {obj.name}")
        if counts != {"Field winding": 15, "Insulator": 15, "Copper winding": 36,
                      "Terminal": 1, "Shoulder filament": 4}:
            raise ValueError(f"Accelerator repetition changed: {counts}")
    seen = set()
    for obj in parts:
        label = obj.name.split(".")[0]
        if label not in required:
            continue
        seen.add(label)
        if obj.type != "MESH" or not obj.data.polygons:
            raise ValueError(f"Missing profile mesh on {obj.name}")
        for face in obj.data.polygons:
            if max(abs(v) for v in face.normal) < .99999:
                raise ValueError(f"Restore the square or stair-step profile of {obj.name}")
    if seen != required:
        raise ValueError(f"Missing profile groups: {sorted(required - seen)}")


def inspect_scene(name, camera):
    bpy.ops.wm.open_mainfile(filepath=str(ROOT / "studio" / f"{name}.blend"))
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    if scene.camera.name != camera:
        raise ValueError(f"Expected the {camera} review camera")
    for image in bpy.data.images:
        if image.source == "FILE" and not image.packed_file:
            raise ValueError(f"Pack {image.name} into {name}")
    valley = bpy.data.objects["Alpine river"].data
    tiles = {node.image.name for material in valley.materials for node in material.node_tree.nodes
             if node.type == "TEX_IMAGE" and node.image and node.image.packed_file
             and node.interpolation == "Closest" and tuple(node.image.size) == (16, 16)}
    for tile in ("turf", "sod", "bank", "slate", "ice", "bark", "needles", "fir", "shingle", "stream", "shoal"):
        if "alpine_" + tile not in tiles:
            raise ValueError(f"Missing packed nearest-neighbor terrain tile {tile}")
    ship = Ship.from_scene(name)
    parts = ship.root.children_recursive
    sky = name == "skybattle"
    check_profiles(parts, sky)
    ship.check_clearance(sky)
    if sky:
        guns = [p for p in parts if p.name.split(".")[0] == "Chase gun"]
        if len(guns) != 8:
            raise ValueError("Expected eight chase guns")
        for gun in guns:
            tip = gun.matrix_world @ Vector((0, 0, max(v.co.z for v in gun.data.vertices)))
            direction = (tip - gun.matrix_world.translation).normalized()
            check_path(parts, gun, tip, direction, 30)
        shell = bpy.data.objects["Containment"]
        radius = max(v.co.length for v in shell.data.vertices)
        extent = max((part.matrix_world @ v.co - shell.location).length
                     for part in parts if part.type == "MESH" for v in part.data.vertices)
        if extent >= radius:
            raise ValueError("Ship extends beyond the shield")
        print(f"Eight forward rays clear. Shield margin {radius - extent:.3f} blocks")
    else:
        ship.check_hoists()
        battery = bpy.data.objects["Siege battery"]
        mouths, direction = battery_axes(battery)
        bores = sorted((part for part in battery.children if part.name.startswith("Bore")),
                       key=lambda obj: obj.location.y)
        for bore, mouth in zip(bores, mouths, strict=True):
            for y in (-.4, 0, .4):
                for z in (-.4, 0, .4):
                    start = bore.matrix_world @ Vector((-2.78, y, z))
                    check_path(parts, bore, start, direction, (mouth - start).length + .3)
        print("27 bore samples clear. Both hoists connected by bounding boxes")
    output = ROOT / ".agent-tmp/ship-audit" / f"{name}.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("part", "parent", "grid_x", "grid_y", "camera_depth", "ship_x", "ship_y", "ship_z"))
        inverse = ship.root.matrix_world.inverted()
        for part in parts:
            origin = part.matrix_world.translation
            u, v, depth = world_to_camera_view(scene, scene.camera, origin)
            writer.writerow((part.name, part.parent.name, round(u*1344), round((1-v)*756),
                             round(depth, 3), *(round(t, 3) for t in inverse @ origin)))
    print(f"{len(parts)} projected origins in {output}")


if __name__ == "__main__":
    inspect_scene("super-cannon", "Siege")
    inspect_scene("skybattle", "Sky Duel")
