"""Check the packed beam fleet's launch tubes and shot guides in the firing pose."""
from math import ceil

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def check_launchers(scene, capacity):
    root = scene.objects["skybattle"]
    parts = root.children_recursive
    tubes = {o for o in parts if o.name.startswith("Launch tube ")}
    rounds = {o for o in scene.objects if o.name.startswith("Outbound round ")}
    paths = [o for o in scene.objects if o.name.startswith("Launch path ")]
    if len(tubes) != capacity or len(rounds) != 7 or len(paths) != len(rounds):
        raise ValueError("Check the launch inventory")
    loaded = set()
    for tube in tubes:
        names = [o.name.split(".")[0] for o in tube.children if not o.hide_render]
        if names.count("Tube wall") != 8 or names.count("Blast door") != 1:
            raise ValueError(f"Incomplete launch assembly at {tube.name}")
        if "Missile cap" in names or "Stowed missile" in names:
            if names.count("Missile cap") != 1 or names.count("Stowed missile") != 1:
                raise ValueError(f"Incomplete round at {tube.name}")
            loaded.add(tube)
    vertices, faces = [], []
    for obj in parts:
        if obj.type != "MESH" or obj.hide_render:
            continue
        start = len(vertices)
        world = obj.matrix_world
        vertices.extend(world @ v.co for v in obj.data.vertices)
        faces.extend([start+i for i in face.vertices] for face in obj.data.polygons)
    hull = BVHTree.FromPolygons(vertices, faces)
    up = root.matrix_world.to_quaternion() @ Vector((0, 0, 1))
    spent = tubes - loaded
    for path in paths:
        shot = path.get("round")
        if shot not in rounds or shot.get("tube") not in spent:
            raise ValueError(f"Missing, reused or loaded source at {path.name}")
        tube = shot["tube"]
        rounds.remove(shot)
        spent.remove(tube)
        points = [path.matrix_world @ p.co.xyz for p in path.data.splines[0].points]
        mouth = tube.matrix_world @ Vector((0, 0, 1.74))
        forward = shot.matrix_world.to_quaternion() @ Vector((0, 0, -1))
        if ((points[0]-mouth).length > .001 or (points[-1]-shot.matrix_world.translation).length > .001
                or (points[1]-mouth).normalized().dot(up) < .995
                or (points[-1]-points[-2]).normalized().dot(forward) < .995):
            raise ValueError(f"Misaligned launch guide at {shot.name}")
        points.insert(0, mouth-up*1.08)
        # Enclose deployed fins and the motor band. Half a sample interval
        # bounds the possible reduction in distance between samples.
        radius = .46 * max(shot.scale.x, shot.scale.y)
        for a, b in zip(points, points[1:]):
            steps = max(1, ceil((b-a).length/.08))
            for i in range(steps+1):
                pos = a.lerp(b, i/steps)
                if hull.find_nearest(pos, radius+.04)[0] is not None:
                    raise ValueError(f"Blocked launch path from {tube.name} at {pos}")
        print(tube.name, "->", shot.name)
    if spent or rounds:
        raise ValueError("Unaccounted launch tube or missile")
    print(f"{capacity} tubes, {len(paths)} launch guides, {len(loaded)} loaded")


def check_boilers(scene):
    """Mirror the installed hardware around the hull datum, independent of perspective."""
    labels = {"Boiler panel", "Inspection socket", "Socket fastener", "Regulator",
              "Regulator pin", "Regulator stud", "Flue seat", "Flue step", "Stack",
              "Flue belt", "Stack edge", "Throat", "Stack lip", "Sill board"}
    banks = [[], []]
    for part in scene.objects["skybattle"].children:
        label = part.name.split(".")[0]
        if label not in labels or part.hide_render:
            continue
        side = part.location.y > .5
        vertices = []
        for v in part.data.vertices:
            x, y, z = part.matrix_local @ v.co
            vertices.append((round(x, 4), round((y-.5) if side else (.5-y), 4), round(z, 4)))
        banks[side].append((label, part.active_material.name, sorted(vertices)))
    if {row[0] for row in banks[0]} != labels or sorted(banks[0]) != sorted(banks[1]):
        raise ValueError("Mirror the paired boilers and flues about the ship centerline")
    print(f"Mirrored {len(banks[0])} boiler parts per side")
