"""Reopen the published Blender sets without saving and project assembly origins for crop review."""
from array import array
from collections import Counter, defaultdict
from statistics import median
import argparse
from base64 import b64encode
from html import escape
import csv
import math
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


def check_shoulders(obj, face_count):
    slopes, flats = set(), set()
    for face in obj.data.polygons:
        x, y, z = face.normal
        if abs(x) > .00001:
            continue
        if max(abs(y), abs(z)) > .99999:
            flats.add((round(y), round(z)))
        elif abs(abs(y) - abs(z)) < .00001:
            slopes.add((y > 0, z > 0))
    if len(slopes) != 4 or len(flats) != 4 or len(obj.data.polygons) != face_count:
        raise ValueError(f"Restore four diagonal shoulders and four flats on {obj.name}")


def check_breech_steps(obj):
    """Check the saved cross section independently of the generator's outline."""
    edges = Counter()
    for face in obj.data.polygons:
        if abs(face.normal.x) > .99999:
            continue
        if max(abs(face.normal.y), abs(face.normal.z)) < .99999:
            raise ValueError(f"Continuous bevel on {obj.name}, expected square treads")
        edges[round(face.normal.y), round(face.normal.z), round(face.area, 3)] += 1
    # Local extrusion is one unit deep. Each side has one broad flat and
    # five small faces from each neighboring corner.
    expected = {(y, z, width): count for y, z in ((0, 1), (0, -1), (1, 0), (-1, 0))
                for width, count in ((1., 1), (.1, 10))}
    if edges != expected:
        raise ValueError(f"Restore five steps per shoulder on {obj.name}")


def check_discharge(scene, parts, mouths, direction):
    """Check hot gas in world space and unrotated deck fittings in ship space."""
    cores = [obj.matrix_world.translation for obj in scene.objects
             if obj.name.split(".")[0] == "Ignition core" and not obj.hide_render]
    if len(cores) != 3 or any(min((pos-mouth-direction*.41).length for pos in cores) > .001
                              for mouth in mouths):
        raise ValueError("Expect one ignition core just ahead of each muzzle")
    hardware = defaultdict(list)
    for obj in parts:
        if not obj.hide_render:
            hardware[obj.name.split(".")[0]].append(obj)
    rounds = hardware["Round"]
    for side in (-1, 1):
        if sum(obj.location.y*side > 0 for obj in rounds) != 3:
            raise ValueError("Expect three visible rounds on each tray")
    rails = hardware["Rail"] + hardware["Bulwark"] + hardware["Gate jamb"] + hardware["Rack rail"]
    for part in rounds + hardware["Case rim"] + hardware["Deck furnace"]:
        for rail in rails:
            if all(abs(a-b)*2 < w+h-.001 for a, b, w, h in
                   zip(part.location, rail.location, part.dimensions, rail.dimensions)):
                raise ValueError(f"{rail.name} crosses {part.name}")


def check_siege_scale(parts):
    hull, = [p for p in parts if p.name == "Citadel"]
    decks = [p for p in parts if p.name.split(".")[0] == "Bridge deck"]
    if abs(hull.dimensions.x-96) > .001 or len(decks) != 6 or max(p.dimensions.x for p in decks) < 26:
        raise ValueError("Check Leviathan hull length and six bridge setbacks")
    for bore in (p for p in parts if p.name.split(".")[0] == "Bore"):
        modules = Counter(obj.name.split(".")[0] for obj in bore.children)
        if modules["Barrel"] != 14 or modules["Honey hydraulic recoil cylinder"] != 7:
            raise ValueError(f"Check iron and honey sections on {bore.name}")
        labels = {"Coil", "Jacket", "Flux ring"}
        sections = [p for p in bore.children if p.name.split(".")[0] in labels]
        for section in sections:
            check_shoulders(section, 48)
        order = [p.name.split(".")[0] for p in sorted(sections, key=lambda p: p.location.x)]
        if order != ["Coil", "Flux ring", "Jacket", "Flux ring"]*2 + ["Coil"]:
            raise ValueError(f"Expected two cyan pairs between three bronze collars on {bore.name}")


def check_profiles(parts, sky):
    """Test the local surfaces, allowing each parent assembly to rotate in the shot."""
    required = {"End bell", "Turbine", "Saddle", "Rotor boss"} if sky else {
        "Muzzle frame", "Load", "Honey hydraulic recoil cylinder"
    }
    if sky:
        # S47–49. A square-only rule erases the painted diagonals on the accelerator.
        counts = Counter()
        for obj in parts:
            label = obj.name.split(".")[0]
            if label == "Shoulder filament":
                counts[label] += 1
            if label not in {"Field winding", "Copper winding", "Copper edge", "Insulator", "Terminal"}:
                continue
            counts[label] += 1
            if label in {"Field winding", "Insulator"} and obj.parent == bpy.data.objects["Receiver"]:
                counts["rear"] += 1
                check_breech_steps(obj)
            else:
                check_shoulders(obj, 10)
        if counts != {"Field winding": 12, "Insulator": 12, "Copper winding": 30, "Copper edge": 30,
                      "Terminal": 1, "Shoulder filament": 4, "rear": 6}:
            raise ValueError(f"Accelerator repetition changed: {counts}")
    else:
        check_siege_scale(parts)
    seen = set()
    for obj in parts:
        label = obj.name.split(".")[0]
        if label not in required:
            continue
        seen.add(label)
        if obj.type != "MESH" or not obj.data.polygons:
            raise ValueError(f"Missing profile mesh on {obj.name}")
        if label == "Saddle":
            sides = Counter(tuple(round(v) for v in face.normal) for face in obj.data.polygons)
            if any(sides[axis] != 5 for axis in ((0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))):
                raise ValueError(f"Restore two risers per corner on {obj.name}")
        for face in obj.data.polygons:
            if max(abs(v) for v in face.normal) < .99999:
                raise ValueError(f"Restore the square or stair-step profile of {obj.name}")
    if seen != required:
        raise ValueError(f"Missing profile groups: {sorted(required - seen)}")


def hull_stations(parts, directory, name):
    """Measure the voxel hull and applied side plating in ship axes, one transverse slice per unit."""
    hull, = [p for p in parts if p.name == "Citadel"]
    points = [hull.matrix_local @ v.co for v in hull.data.vertices]
    sections = {}
    for face in hull.data.polygons:
        corners = [points[i] for i in face.vertices]
        x = min(v.x for v in corners)
        if max(v.x for v in corners) == x:
            continue  # End caps sit on the boundary between stations.
        sections.setdefault(round(x), []).extend(corners)
    plates = [p for p in parts if p.name.startswith(("Quarter plate", "Transom return", "Rising belt"))
              and not p.hide_render]
    length, beam, depth = hull.dimensions
    print(f"{name} Citadel in blocks: {length:g} long, {beam:g} wide, {depth:g} deep")
    with (directory / f"{name}-hull.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("x_start", "y_min", "y_max", "z_min", "z_max", "fitted_min", "fitted_max"))
        for x, vertices in sorted(sections.items()):
            lo, hi = min(v.y for v in vertices), max(v.y for v in vertices)
            row = [p for p in plates if abs(p.location.x-x-.5) < (1+p.dimensions.x)/2]
            writer.writerow((x, lo, hi, min(v.z for v in vertices), max(v.z for v in vertices),
                             min([lo] + [p.location.y-p.dimensions.y/2 for p in row]),
                             max([hi] + [p.location.y+p.dimensions.y/2 for p in row])))


def check_gold(parts, sky, *, joints_per_bore=3):
    """Read the connected swatch on the specified fittings in the packed file."""
    expected = {"Field winding": 3, "Lug": 12} if sky else {
        "Cylinder rail": 12, "Sight glass joint": 3 * joints_per_bore
    }
    counts = Counter()
    for obj in parts:
        label = obj.name.split(".")[0]
        if label not in expected or (sky and obj.parent != bpy.data.objects["Receiver"]):
            continue
        counts[label] += 1
        mat = obj.active_material
        shader = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        base = shader.inputs["Base Color"]
        tex = base.links[0].from_node if base.is_linked else None
        if not tex or tex.type != "TEX_IMAGE" or not tex.image or tuple(tex.image.size) != (16, 16):
            raise ValueError(f"Missing 16px gold tile on {obj.name}")
        pixels = tex.image.pixels[:]
        red, green, blue = (sum(pixels[i::4])/256 for i in range(3))
        if not (red > .56 and .66*red < green < .85*red and blue < .2*green):
            raise ValueError(f"Expected yellow gold on {obj.name}, check against gear brass")
    if counts != expected:
        raise ValueError(f"Check gold coverage: {counts}")


def check_block_finish(parts):
    """Audit the materials actually assigned to the ship, including shared block textures."""
    materials = {slot.material for obj in parts if obj.type == "MESH" for slot in obj.material_slots}
    if not materials or None in materials:
        raise ValueError("Missing ship material")
    for mat in materials:
        nodes = mat.node_tree.nodes
        output = next(n for n in nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
        surface = output.inputs["Surface"]
        if not surface.is_linked or surface.links[0].from_node.type != "BSDF_PRINCIPLED":
            raise ValueError(f"Check the active block shader on {mat.name}")
        shader = surface.links[0].from_node
        for name, low, high in (("Metallic", 0, 0), ("Roughness", .8, 1),
                                ("Specular IOR Level", 0, .2), ("Coat Weight", 0, 0)):
            socket = shader.inputs[name]
            if socket.is_linked or not low <= socket.default_value <= high:
                raise ValueError(f"Check {name} on {mat.name}")
        if shader.inputs["Normal"].is_linked:
            raise ValueError(f"Keep flat face normals on {mat.name}")
        for node in nodes:
            if node.type == "TEX_IMAGE" and node.interpolation != "Closest":
                raise ValueError(f"Keep nearest sampling on {mat.name}")

    print(f"{len(materials)} matte ship finishes checked")


def check_cheek_plates(parts):
    """Require a single uninterrupted incline over each squared foot in the cradle."""
    braces = [p for p in parts if p.name.split(".")[0] == "Diagonal cheek"]
    if len(braces) != 2 or any(p.name.startswith("Cheek tread") for p in parts):
        raise ValueError("Expected two solid cheek plates without stair caps")
    bed = bpy.data.objects["Accelerator cradle"]
    directions = set()
    for brace in braces:
        if brace.parent != bed or brace.hide_render:
            raise ValueError("Attach both visible cheek plates to the cradle")
        points = [brace.matrix_local @ v.co for v in brace.data.vertices]
        slopes = []
        for face in brace.data.polygons:
            verts = [points[i] for i in face.vertices]
            extent = [max(axis)-min(axis) for axis in zip(*verts)]
            if extent[0] > 1.5 and extent[1] > .6 and extent[2] > 2:
                slopes.append(verts)
        if len(slopes) != 1:
            raise ValueError(f"Restore the continuous sloped face on {brace.name}")
        top = max(slopes[0], key=lambda v: v.z)
        toe = min(slopes[0], key=lambda v: v.z)
        if len(slopes[0]) != 4 or any(
                abs((v.x-top.x)*(toe.z-top.z) - (v.z-top.z)*(toe.x-top.x)) > .001
                for v in slopes[0]):
            raise ValueError(f"Keep the full width of {brace.name} on a single incline")
        if abs(top.x) > .9 or abs(toe.x) < 2.4 or top.x*toe.x <= 0:
            raise ValueError(f"Check the slope from the post to the foot of {brace.name}")
        directions.add(toe.x > 0)
    if len(directions) != 2:
        raise ValueError("Cheek plates must flank the center post")


def check_framing(scene, parts, sky):
    """Check independent landmarks in the published camera pose on the concept grid."""
    if sky:
        tolerance = 10
        targets = (("Rear pilot", 320, 402), ("Pin head", 475, 387), ("Terminal", 697, 295),
                   ("Stern post", 80, 514), ("Plug", 593, 582),
                   ("Propeller", 465, 620), ("Propeller.001", 644, 547))
    else:
        tolerance = 20
        targets = (("Muzzle frame", 325, 154), ("Muzzle frame.001", 267, 224),
                   ("Muzzle frame.002", 210, 276), ("Reduction gear hub", 960, 401),
                   ("Pilot window.049", 1083, 422), ("Load", 1036, 347),
                   ("Load.001", 930, 321), ("Topmast", 1056, 292), ("Secondary turret", 1197, 475))
        # A correctly projected origin may still be hidden behind the elevation gear.
        for load in (obj for obj in parts if obj.name.split(".")[0] == "Load"):
            start = scene.camera.matrix_world.translation
            for offset in (0, -.55):
                ray = load.matrix_world.translation + Vector((0, 0, offset)) - start
                blockers = (obj for obj in parts if obj.parent != load.parent)
                check_path(blockers, load, start, ray.normalized(), ray.length)
    for name, x, y in targets:
        obj = bpy.data.objects[name]
        u, v, depth = world_to_camera_view(scene, scene.camera, obj.matrix_world.translation)
        point = round(1344*u), round(756*(1-v))
        print(f"{name} projects to {point}")
        if depth <= 0 or max(abs(point[0]-x), abs(point[1]-y)) > tolerance:
            raise ValueError(f"Recheck {name} against painted station {(x, y)}")


def check_drive(scene, parts):
    """Compare actual paddle ends, shaft lines and the depth of each service socket."""
    pods = [ob for ob in parts if ob.name.split(".")[0] == "Drive pod"]
    if len(pods) != 2:
        raise ValueError("Expected two drive pods")
    for pod in pods:
        rotors = sorted((ob for ob in pod.children if ob.name.startswith("Propeller")),
                        key=lambda ob: ob.location.x)
        if len(rotors) != 2 or (rotors[0].location.yz - rotors[1].location.yz).length > .001:
            raise ValueError(f"Realign both rotor centers on {pod.name}")
        for rotor, expected in zip(rotors, (4, 6)):
            axis = rotor.matrix_local.to_3x3() @ Vector((1, 0, 0))
            if axis.yz.length > .001:
                raise ValueError(f"Align the spin axis of {rotor.name} with its shaft")
            # One radial direction per paddle. Its front and back plates share the same tip.
            ends = {}
            for ob in rotor.children:
                if not ob.name.startswith("Blade") or ob.hide_render:
                    continue
                direction = ob.location.yz.normalized()
                key = tuple(round(v, 4) for v in direction)
                reach = max((ob.matrix_local @ v.co).yz.dot(direction) for v in ob.data.vertices)
                ends[key] = max(ends.get(key, 0), reach)
            if len(ends) != expected or min(ends.values()) < 3.6:
                raise ValueError(f"Expected {expected} full paddles on {rotor.name}")
            angles = sorted(math.atan2(z, y) for y, z in ends)
            for a, b in zip(angles, angles[1:] + [angles[0] + math.tau]):
                if abs(b - a - math.tau/expected) > .001:
                    raise ValueError(f"Uneven paddle spacing on {rotor.name}")
            if rotor == scene.objects["Propeller.001"]:
                tips = []
                for (y, z), reach in ends.items():
                    tip = rotor.matrix_world @ Vector((0, reach*y, reach*z))
                    u, v, _ = world_to_camera_view(scene, scene.camera, tip)
                    tips.append(Vector((1344*u, 756*(1-v))))
                for target in ((620, 480), (676, 507), (690, 564), (650, 616)):
                    if min((p - Vector(target)).length for p in tips) > 10:
                        raise ValueError(f"Check forward blade at {target}")
        side = 1 if rotors[0].location.y > .5 else -1

        def outer_face(obj):
            return max(side*(obj.matrix_local @ v.co).y for v in obj.data.vertices)

        plug, = [ob for ob in pod.children if ob.name.split(".")[0] == "Plug"]
        rim = [ob for ob in pod.children if ob.name.startswith(("Service rail", "Service lintel"))]
        if (len(rim) != 4 or min(map(outer_face, rim)) - outer_face(plug) < .1
                or any(ob.hide_render or ob.active_material.name != "Drive gold" for ob in rim)):
            raise ValueError(f"Recess the service plug inside its four gold rails on {pod.name}")


def check_bays(parts):
    """Read the saved stations in gun coordinates, including the two parent transforms."""
    gun = bpy.data.objects["Linear accelerator"].matrix_world.inverted()

    def stations(label):
        return sorted((gun @ p.matrix_world.translation).x for p in parts
                      if p.name.split(".")[0] == label and not p.hide_render)

    rings = stations("Field winding")
    ribs = stations("Copper winding")
    end = stations("Terminal")
    if len(rings) != 12 or len(ribs) != 30 or len(end) != 1:
        raise ValueError("Expected three receiver bands, nine collars, thirty ribs and a muzzle")
    if not 4.8 < rings[2] - rings[1] < 5.1:
        raise ValueError("Check the exposed guide between the last two receiver bands")
    boundaries = rings[2:] + end
    for i, (left, right) in enumerate(zip(boundaries, boundaries[1:])):
        pitch = right - left
        # The final dark sleeve extends past the last nominal station.
        if abs(pitch - (2.09 if i == 9 else 1.87)) > .01:
            raise ValueError(f"Check accelerator pitch at bay {i+1}")
        group = ribs[3*i:3*i+3]
        if not left < group[0] < group[2] < right or min(group[1]-group[0], group[2]-group[1]) < .30:
            raise ValueError(f"Separate three copper ribs in bay {i+1}")
    print(f"Ten accelerator bays, long receiver interval {rings[2]-rings[1]:.3f} blocks")


def check_sky_mount(parts):
    check_bays(parts)
    collar = bpy.data.objects["Terminal"]
    seal = bpy.data.objects["Terminal seal"]
    if ((collar.matrix_world @ Vector((.5, 0, 0))) -
            (seal.matrix_world @ Vector((-.5, 0, 0)))).length > .05:
        raise ValueError("Terminal collar and seal must meet at the beam origin")
    gun = bpy.data.objects["Linear accelerator"]
    for label in ("Pivot shaft", "Bearing", "Pin head"):
        matches = [p for p in parts if p.name.split(".")[0] == label]
        if len(matches) != (1 if label == "Pin head" else 2):
            raise ValueError(f"Check the number of {label} parts")
        for p in matches:
            delta = p.matrix_world.translation - gun.matrix_world.translation
            if abs(delta.x) + abs(delta.z) > .001:
                raise ValueError(f"{p.name} misses the elevation axis")
    check_cheek_plates(parts)
    field = bpy.data.objects["Hex field"]
    if field.modifiers or not field.data.polygons or any(
            max(map(abs, face.normal)) < .99999 for face in field.data.polygons):
        raise ValueError("Keep square steps on the shield lattice")


def check_chase_battery(scene, parts):
    """Check the four twin mounts in the saved firing pose."""
    guns = [p for p in parts if p.name.split(".")[0] == "Chase gun"]
    cradles = {gun.parent for gun in guns}
    if len(guns) != 8 or len(cradles) != 4 or None in cradles:
        raise ValueError("Expected eight chase guns on four cradles")
    mounts = {cradle.parent for cradle in cradles}
    if len(mounts) != 4 or None in mounts:
        raise ValueError("Keep a separate turret for each chase pair")
    stations = sorted(mounts, key=lambda mount: mount.location.x)
    if any(abs(mount.location.y-.5) > .001 for mount in mounts):
        raise ValueError("Step the chase mounts down along the deck centerline")
    for aft, fore in zip(stations, stations[1:]):
        if aft.location.z <= fore.location.z:
            raise ValueError("Step the chase mounts down along the deck centerline")
    for cradle in cradles:
        pair = [gun for gun in guns if gun.parent == cradle]
        if len(pair) != 2 or any(gun.hide_render for gun in pair):
            raise ValueError("Keep two visible barrels per chase mount")
        nuts = [o for o in cradle.parent.children if o.name.split(".")[0] == "Trunnion nut"]
        if (len(nuts) != 2 or nuts[0].location.y*nuts[1].location.y >= 0
                or any((nut.location.xz-cradle.location.xz).length > .001 for nut in nuts)):
            raise ValueError("Align the elevation pivot with both trunnion nuts")
        # Check both ends in the common elevation frame before testing the rays.
        for z in (-.5, .5):
            a, b = [gun.matrix_local @ Vector((0, 0, z)) for gun in pair]
            if (a.xz-b.xz).length > .001 or abs(a.y+b.y) > .001 or abs(a.y-b.y) < .3:
                raise ValueError("Align the chase tubes on opposite sides of their cradle")
        for gun in pair:
            if (gun.matrix_local.to_quaternion() @ Vector((0, 0, 1))).x < .99999:
                raise ValueError("Face each tube forward along its elevation cradle")
            if (gun.matrix_local @ Vector((0, 0, -.5))).x >= 0:
                raise ValueError("Extend the chase tube root through the elevation pivot")
            tip = gun.matrix_world @ Vector((0, 0, .5))
            if cradle.parent == stations[0]:
                u, v, depth = world_to_camera_view(scene, scene.camera, tip)
                if depth <= 0 or max(abs(1344*u-594), abs(756*(1-v)-380)) > 6:
                    raise ValueError("Keep the raised chase muzzles near the painted tip")
            direction = (tip - gun.matrix_world.translation).normalized()
            check_path(parts, gun, tip, direction, 30)


def check_foredeck(parts):
    """Check both flanks in ship space before looking through the camera."""
    for side in (-1, 1):
        flank = [p for p in parts if p.parent and p.parent.name == "skybattle"
                 and not p.hide_render and side*(p.location.y-.5) > 0]
        belt = sorted((p for p in flank if p.name.startswith("Rising belt")), key=lambda p: p.location.x)
        if len(belt) != 11 or any(abs(p.location.x-12.5-i) > .01 or
                                 abs(p.location.z-.5-(i+1)/8) > .01 for i, p in enumerate(belt)):
            raise ValueError("Keep eleven rising belt plates on each bow")
        turns = sorted(p.location.x for p in flank if p.name.startswith("Belt turn"))
        if len(turns) != 4 or any(abs(x-station-.027) > .001 for x, station in zip(turns, (14, 17, 19, 22))):
            raise ValueError("Wrap the rising belt across each bow setback")
        boards = [p for p in flank if p.name.startswith("Bow plank")]
        if len(boards) != 45:
            raise ValueError("Keep three timber courses over fifteen stations per side")
        # The oak tile's grain runs along U. Read the actual outward quad, since
        # rotating the box can swap U and V without changing the silhouette.
        for board in boards:
            mesh = board.data
            rotation = board.matrix_local.to_quaternion()
            face = max(mesh.polygons, key=lambda f: side*(rotation @ f.normal).y)
            uv = mesh.uv_layers.active.data
            corners = [(board.matrix_local @ mesh.vertices[mesh.loops[i].vertex_index].co,
                        uv[i].uv) for i in face.loop_indices]
            for point, tex in corners[1:]:
                origin, base = corners[0]
                if (abs(abs(point.x-origin.x)-abs(tex.x-base.x)) > .01 or
                        abs(abs(point.z-origin.z)-.31*abs(tex.y-base.y)) > .01):
                    raise ValueError(f"Run the grain along the hull on {board.name}")


def check_sky_shadows(scene, parts):
    """Guard the static setup. Judge shadow contrast from matched render passes."""
    key = scene.objects["SunsetKeySun"]
    toward = key.matrix_world.to_quaternion() @ Vector((0, 0, 1))
    if (key.hide_render or not key.data.use_shadow or key.data.energy <= 0
            or toward.x <= 0 or toward.y > -.2 or toward.z < .2):
        raise ValueError("Check the sunset key and its angle across the visible hull")
    for obj in parts:
        if obj.type == "MESH" and not obj.visible_shadow:
            raise ValueError(f"Missing shadow caster {obj.name}")
    hull = scene.objects["Citadel"]
    # The visible flank reflects local texture X. Compare interior stripes,
    # excluding the beveled color border and without relying on the sun angle.
    plate = next(obj for obj in parts if obj.name.startswith("Quarter plate")
                 and obj.active_material.name == "Belt brass")
    shader = next(node for node in plate.active_material.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
    image = shader.inputs["Base Color"].links[0].from_node.image
    if tuple(image.size) != (16, 16):
        raise ValueError("Expected a full 16px belt tile")
    red = image.pixels[:][::4]
    bright = median(red[16*y+(16-y)] for y in range(2, 15))
    shadow = median(red[16*y+(22-y)] for y in range(8, 15))
    if bright < 1.15*shadow:
        raise ValueError("Check the rising diagonal across the belt")
    # Read both flanks directly from the saved mesh, including every taper transition.
    widths = ([3, 5, 7] + [9]*2 + [11]*2 + [13]*3 + [15]*14 + [13]*4 +
              [11]*6 + [9]*3 + [7]*2 + [5]*3 + [3]*3 + [1]*3)
    for station, width in enumerate(widths, start=-20):
        for side in (-1, 1):
            for z in ((2.5, 1.5, .5) if -13 <= station < 8 else (2.5,)):
                origin = Vector((station+.5, side*10, z))
                hit, point, _, _ = hull.ray_cast(origin, Vector((0, -side, 0)))
                if not hit or abs(point.y-(.5+side*width/2)) > .01:
                    raise ValueError(f"Check the {width}-block hull at X={station}, Z={z}")
    for x in (-15.5, -12.5, -7.5, -3.5, 3.5, 5.5, 10.5):
        edge = (1-widths[math.floor(x)+20])/2
        lower = 1 if -10 <= x < 7 else 2
        for z, expected in ((.5, edge), (-.5, edge+1), (-1.5, edge+lower)):
            hit, point, _, _ = hull.ray_cast(Vector((x, -10, z)), Vector((0, 1, 0)))
            if not hit or abs(point.y-expected) > .01:
                raise ValueError(f"Check the hull setback at X={x}, Z={z}")
    # Measure the actual projecting cap against the inner edge of the near
    # posts. The bed is offset from the hull center, so half the beam is misleading.
    inverse = hull.matrix_world.inverted()
    def lateral(obj):
        return [(inverse @ obj.matrix_world @ v.co).y for v in obj.data.vertices]

    posts = [p for p in parts if p.name.startswith("Walkway brass") and not p.hide_render
             and p.location.y < 0]
    plinth = [p for p in parts if p.name.startswith("Plinth cap") and not p.hide_render]
    if len(posts) != 4 or len(plinth) != 3:
        raise ValueError("Check the near walkway posts and plinth caps")
    gap = min(min(lateral(p)) for p in plinth) - max(max(lateral(p)) for p in posts)
    if not 2.2 <= gap <= 2.25:
        raise ValueError(f"Check the gun platform gap to the railing ({gap:.3f} blocks)")
    print(f"Gun platform clearance to inside of posts: {gap:.3f} blocks")
    stacks = [p for p in parts if p.name.split(".")[0] == "Stack" and not p.hide_render]
    if len(stacks) != 2 or any(abs(stack.dimensions.z-1.4) > .001 for stack in stacks):
        raise ValueError("Keep both chimney shafts 1.4 blocks high")
    caps = []
    for stack in stacks:
        rim = [p for p in parts if p.name.startswith("Stack lip") and not p.hide_render
               and (p.location.xy-stack.location.xy).length < .4]
        if len(rim) != 4:
            raise ValueError(f"Check the square chimney lip on {stack.name}")
        caps.append(min(756*(1-world_to_camera_view(scene, scene.camera, p.matrix_world @ v.co).y)
                        for p in rim for v in p.data.vertices))
    print(f"Chimney rim tops on the 756 grid: {caps[0]:.2f}, {caps[1]:.2f}")
    if abs(caps[0]-caps[1]) > 1:
        raise ValueError("Align the chimney caps in the firing shot")
    armor = [p for p in parts if p.name.split(".")[0] == "Lower armor" and not p.hide_render]
    if len(armor) != 68:
        raise ValueError("Check two lower armor courses on both flanks for seventeen stations")
    covers = [p for p in parts if p.name.split(".")[0] == "Closure plate"]
    if len(covers) != 3:
        raise ValueError("Expected three dark closure plates behind the rear collar")
    for cover in covers:
        check_breech_steps(cover)
    rear = sorted(covers, key=lambda p: p.location.x)
    if any(b.location.x-a.location.x < .19 or b.scale.y-a.scale.y < .24
           for a, b in zip(rear, rear[1:])) or rear[0].location.x-scene.objects["Rear pilot"].location.x < .45:
        raise ValueError("Keep the concentric steps between the pilot and the breech band")
    for part in parts:
        if part.name.startswith("Field winding") and part.parent.name != "Receiver" and part.scale.y < 2:
            raise ValueError("Keep the forward collars proud of the copper coils")
    leaf = scene.objects["Steering leaf"]
    planks = [p for p in leaf.children if p.name.startswith("Rudder plank") and not p.hide_render]
    if len(planks) != 5 or any(p.dimensions.x > .36 or p.dimensions.z > 3.1 for p in planks):
        raise ValueError("Keep the short five-plank rudder")
    mount = scene.objects["Ventral booster"]
    ribs = [p for p in mount.children if p.name.startswith("Thrust rib") and not p.hide_render]
    if len(ribs) != 8 or not .5 < mount.rotation_euler.y < .6:
        raise ValueError("Keep the canted booster with eight ribs")


def frame_sampler(path):
    """Sample display bytes from the published PNG, bypassing Blender's linear conversion."""
    frame = bpy.data.images.load(str(path), check_existing=False)
    try:
        frame.colorspace_settings.name = "Non-Color"
        width, height = frame.size
        if not width or not height or width * 9 != height * 16 or frame.channels != 4:
            raise ValueError(f"Check published ship frame {path}")
        pixels = array("f", [0]) * (width * height * 4)
        frame.pixels.foreach_get(pixels)
    finally:
        bpy.data.images.remove(frame)

    def rgb(x, y):
        # Match the ray through each grid cell center. Blender stores rows bottom first.
        col = int((x+.5)*width/1344)
        row = height - 1 - int((y+.5)*height/756)
        index = (row*width + col)*4
        return tuple(round(channel*255) for channel in pixels[index:index+3])

    return rgb


def ship_face_sampler(scene, parts):
    """First ship surface on the painting grid, excluding scenery and atmospheric effects."""
    from mathutils.bvhtree import BVHTree

    vertices, polygons, labels = [], [], []
    for obj in parts:
        if obj.type != "MESH" or obj.hide_render:
            continue
        base = len(vertices)
        transform = obj.matrix_world
        vertices.extend(transform @ v.co for v in obj.data.vertices)
        for face in obj.data.polygons:
            polygons.append(tuple(base+i for i in face.vertices))
            labels.append((obj.name, obj.material_slots[face.material_index].material.name))
    ship = BVHTree.FromPolygons(vertices, polygons)
    camera = scene.camera
    frame = camera.data.view_frame(scene=scene)
    left, right = min(v.x for v in frame), max(v.x for v in frame)
    bottom, top = min(v.y for v in frame), max(v.y for v in frame)
    origin = camera.matrix_world.translation
    rotation = camera.matrix_world.to_quaternion()

    def sample(x, y):
        local = Vector((left+(right-left)*(x+.5)/1344, top-(top-bottom)*(y+.5)/756, frame[0].z))
        index = ship.ray_cast(origin, rotation @ local.normalized())[2]
        return labels[index] if index is not None else ("Outside ship", "No ship face")

    return sample


def check_study_markers(scene, parts, page, variant):
    """Keep each published 5×5 sample tied to its variant and the original inventory."""
    import json
    from ship_audit import DESIGN, point, table

    markers, _ = json.JSONDecoder().raw_decode(page.split("const inventory=", 1)[1])
    report = table((DESIGN / "ship-comparison.md").read_text(encoding="utf-8"), 6, "L")
    operations = table((DESIGN / "ship-operations.md").read_text(encoding="utf-8"), 3, "L")
    materials = table((DESIGN / "ship-materials.md").read_text(encoding="utf-8"), 3, "L")
    if [m["id"] for m in markers] != [f"L{i:02d}" for i in range(1, 65)]:
        raise ValueError("Keep the 64 original Leviathan locations in order")
    sample = ship_face_sampler(scene, parts)
    # A visible muzzle can still leave the sloped armor hidden by a gallery pier.
    # The counter should support the hatch and rise in steps behind it.
    for x, y, expected in ((1197, 475, "Battery face"), (1245, 527, "Hatch pane"),
                           (1246, 527, "Hatch pane"), (1245, 538, "Hatch lintel"),
                           (1280, 545, "Transom strake"), (1284, 555, "Outside ship"),
                           (1270, 560, "Transom shoe"), (1270, 565, "Outside ship")):
        if sample(x, y)[0].split(".")[0] != expected:
            raise ValueError(f"Expected {expected} at {(x, y)} on {variant} stern")
    for marker in markers:
        key = marker["id"]
        title, coords = report[key][:2]
        if (marker["name"] != title or marker["art"] != point(coords) or
                marker["use"] != operations[key][1:] or marker["finish"] != materials[key]):
            raise ValueError(f"Refresh {key} from the original comparison, operations and materials reports")
        hit = marker[variant]
        if key in ("L22", "L52", "L64"):
            if hit is not None:
                raise ValueError(f"Review {key} in the rendered pixels")
            continue
        x, y, face, mat, count = hit
        if not (2 <= x < 1342 and 2 <= y < 754 and face != "Outside ship" and sample(x, y) == (face, mat)):
            raise ValueError(f"Check the first ship face for {key} on {variant}")
        if key == "L10":
            # The outer dielectric is the first hit. Trace through it to the winding too.
            behind = ship_face_sampler(scene, [o for o in parts if not o.name.startswith("Induction glass")])
            ring, finish = behind(x, y)
            if not face.startswith("Induction glass") or not ring.startswith("Flux ring") or finish != "vfx_plasma":
                raise ValueError(f"Check the powered strip under the glass on {variant}")
        coverage = sum(sample(x+i, y+j)[0] == face for i in range(-2, 3) for j in range(-2, 3))
        if count != coverage:
            raise ValueError(f"Refresh {key} coverage on {variant}")
    print(f"{variant} checked 61 ship surfaces and reserved three effect locations")


def surface_table(scene, parts, prefix):
    """Trace the foremost ship polygon at and around each saved review marker."""
    from ship_audit import ART, DESIGN, SHOTS, table, point

    report = table((DESIGN / "ship-comparison.md").read_text(encoding="utf-8"), 6, prefix)
    targets = table((DESIGN / "ship-materials.md").read_text(encoding="utf-8"), 3, prefix)
    sample = ship_face_sampler(scene, parts)
    if prefix == "S":
        # Check the arm separately from the upright. An end-on cleat and a pile
        # of boxes can preserve the hull bounds while hiding the painted details.
        stern = ((171, 687, "Hinge"), (295, 667, "Booster jacket"), (278, 684, "Exhaust lip"),
                 (430, 460, "Plinth cap"), (425, 465, "Plinth step"), (732, 384, "Stem course"),
                 (80, 514, "Stern post"), (64, 491, "Cleat"), (165, 524, "Terrace return"), (175, 523, "Stern terrace"),
                 (159, 493, "Cargo"), (223, 480, "Locker stud"), (231, 504, "Red case"),
                 (304, 437, "Stack"), (252, 432, "Stack"), (418, 589, "Lower armor"))
        for x, y, name in stern:
            obj, _ = sample(x, y)
            if obj.split(".")[0] != name:
                raise ValueError(f"Expected {name} at {(x, y)}, found {obj}")
        print("S03–09 cleat, stores and two tall stacks visible")
        # The hood and paired straps need distinct rays. The first fitting
        # can otherwise mask the second while every barrel still clears.
        fittings = ((388, 642, "Clamp catch"), (555, 401, "Deck gun"),
                    (570, 398, "Gun strap"), (575, 395, "Gun strap.001"),
                    (583, 387, "Chase gun"), (643, 391, "Chase gun.002"),
                    (593, 582, "Plug"), (597, 582, "Service stud"))
        for x, y, expected_object in fittings:
            actual, _ = sample(x, y)
            if actual != expected_object:
                raise ValueError(f"Expected {expected_object} at {(x, y)}, found {actual}")
        print("S20, S26–27 and S35 fittings visible")
        # The dark axial end and lighter terraces share one mesh.
        for x, y, finish in ((558, 535, "Saddle tread"), (548, 549, "Saddle cut edge"),
                             (578, 548, "Upper drive gold"), (387, 653, "Trim diffuser"),
                             (399, 649, "Trim diffuser")):
            obj, material = sample(x, y)
            if material != finish:
                raise ValueError(f"At {(x, y)} hit {obj} ({material}), expected {finish}")
        # Check small neighbors independently. A ray on the last gold winding
        # once stood in for the dark terminal while their crops overlapped.
        for x, y, part, finish in (
            (167, 491, "Cargo diagonal", "Fresh oak"),
            (158, 477, "Tool lid", "Oak rail cap"),
            (226, 555, "Quarter plate", "Transom steel"),
            (226, 592, "Quarter plate", "Transom brass"),
            (233, 561, "Inspection rim", "Gear brass"),
            (214, 468, "Locker knob", "Gilt seams"),
            (297, 495, "Inspection socket", "Blackened hull iron"),
            (317, 491, "Regulator pin", "Drive gold"),
            (335, 489, "Inspection socket", "Blackened hull iron"),
            (317, 501, "Sill board", "Quarterdeck oak"),
            (699, 484, "Bow knee", "Blackened hull iron"),
            (384, 490, "Walkway return", "Cradle iron"),
            (428, 527, "Waist socket", "Bearing steel"),
            (414, 556, "Citadel", "Belt brass"),
            (432, 479, "Walkway cap", "Gear brass"),
            (651, 469, "Port coupling", "Gear brass"),
            (708, 423, "Bow port", "Collar gold"),
            (648, 402, "Foredeck board", "Fresh oak"),
            (703, 284, "Terminal lip", "Gilt seams"),
            (703, 287, "Terminal gasket", "Sight markings"),
        ):
            obj, material = sample(x, y)
            if (obj.split(".")[0], material) != (part, finish):
                raise ValueError(f"Expected {part} in {finish} at {(x, y)}, got {obj} in {material}")
        # S45. A single marker cannot distinguish a clamp from its adjacent opening.
        crown = ((386, 335, "Oxidized clamp iron"), (397, 330, "Sea glass"),
                 (407, 330, "Oxidized clamp iron"), (416, 325, "Amber glass"),
                 (426, 326, "Oxidized clamp iron"), (435, 321, "Sea glass"),
                 (444, 321, "Oxidized clamp iron"))
        for x, y, finish in crown:
            obj, material = sample(x, y)
            if material != finish:
                raise ValueError(f"S45 at {(x, y)} hit {obj} ({material}), expected {finish}")
        print("S45 four iron clamps and three sight insets visible")

    else:
        for x, y, label in ((1072, 353, "Chart glazing"), (1052, 394, "Pilot brow"),
                            (1054, 401, "Bridge corbel"), (1053, 379, "Watch slit"),
                            (1074, 420, "Signal hood"),
                            (929, 277, "Inspection hatch"), (1022, 252, "Inspection hatch")):
            obj, _ = sample(x, y)
            if obj.split(".")[0] != label:
                raise ValueError(f"Expected {label} at {(x, y)}, found {obj}")

    still = ART / SHOTS[prefix][3]
    rgb = frame_sampler(still)
    yield '<h2>First ship face at each marker</h2>'
    yield ('<p>Center pixel and 9 × 9 neighborhood on the 1344 × 756 grid. '
           'Only the main ship mesh is sampled. Glass counts as a surface. '
           'Rays ignore smoke, effects, scenery and secondary ships. '
           f'RGB values are rounded channel medians from {escape(still.name)} grouped by the first ship material. '
           'They include lighting, fog, antialiasing and foreground effects. Small groups can mix edges. '
           'Use the matching render and saved camera. Empty rays have no material color.</p>')
    yield ('<table><thead><tr><th>Part</th><th>Target, confidence and evidence</th><th>Grid</th><th>Center face</th>'
           '<th>Assigned material</th><th>Materials across up to 81 rays</th><th>Rendered RGB by material</th></tr></thead><tbody>')
    # Thin features can be outnumbered by adjacent materials across the patch.
    expected = {"S20": "Blue grey enamel", "S29": "Gear brass", "S30": "Gear brass",
                "S33": "Weathered drive copper", "S34": "Fluted drive gold",
                "S35": "Blackened hull iron", "S37": "Blackened hull iron", "S44": "Breech gold",
                "S46": "Cyan conductor", "S47": "Collar gold",
                "S48": "Winding copper", "S49": "Cyan conductor",
                "L13": "Amber sight glass", "L14": "Amber sight glass",
                "L15": "Amber sight glass", "L16": "Recoil gold"}
    faces = {"S08": ("Boiler panel", "Stove plates"), "S09": ("Stack", "Flue iron"),
             "S11": ("Sill board", "Quarterdeck oak"),
             "S12": ("Quarter plate", "Warm hull steel"), "S13": ("Quarter plate", "Belt brass"),
             "S15": ("Valve collar", "Bearing steel"), "S16": ("Port return", "Annealed copper"),
             "S05": ("Cargo", "Oak rail cap"), "S06": ("Locker clasp", "Cradle iron"),
             "S21": ("Catwalk", "Shaded oak"), "S27": ("Chase gun", "Stove plates"),
             "S23": ("Port inset", "Cradle iron"), "S24": ("Rising belt", "Belt brass"),
             "S25": ("Bow end", "Collar gold"),
             "S28": ("Stem rail", "m_spruce"),
             "S31": ("Outrigger rib", "Bearing steel"), "S39": ("Bed corner", "Darkened copper"),
             "S50": ("Terminal", "Blackened hull iron"),
             "L29": ("Chain post", "Gantry brass"), "L30": ("Crane leg", "Cast bronze"),
             "L31": ("Truss", "Gantry brass"), "L32": ("Gantry end", "Cast bronze"),
             "L33": ("Upper link", "Citadel iron"), "L34": ("Hoist cover", "Cast bronze"),
             "L35": ("Load", "Gantry brass"), "L36": ("Hoist cover", "Cast bronze"),
             "L37": ("Chain link", "Citadel iron"), "L38": ("Load", "Gantry brass"),
             "L39": ("Round", "Gantry brass"), "L63": ("Counter brace", "Bilge andesite"),
             "L40": ("Post shoe", "Bilge andesite"), "L57": ("Bridge deck", "Citadel iron"),
             "L58": ("Pilot window", "Bridge glass"), "L60": ("Boom web", "Citadel iron")}
    glass = {}
    for key, (name, _, marker, verdict, *_) in report.items():
        x, y = point(marker)
        obj, material = sample(x, y)
        # S58 is a separate flight rig. Only the main ship is in this tree.
        if (obj == "Outside ship" and verdict in {"Close", "Partial"}
                and targets[key][1] != "Effect" and key != "S58"):
            raise ValueError(f"Recheck {key} at {marker}: hardware marker missed the ship")
        if key in faces and (obj.split(".")[0], material) != faces[key]:
            raise ValueError(f"Recheck {key} at {marker}: hit {obj} in {material}, expected {faces[key]}")
        if key == "S37" and obj != "Rotor boss.001":
            raise ValueError(f"Check the exposed forward hub at {marker}, hit {obj}")
        if key in expected and material != expected[key]:
            raise ValueError(f"Recheck {key} marker at {marker}: hit {material}, expected {expected[key]}")
        colors = defaultdict(list)
        counts = Counter()
        for u in range(max(0, x-4), min(1344, x+5)):
            for v in range(max(0, y-4), min(756, y+5)):
                label = sample(u, v)[1]
                counts[label] += 1
                if label != "No ship face":
                    colors[label].append(rgb(u, v))
        if key in {"L13", "L14", "L15"}:
            glass[key] = median(pixel[0] for pixel in colors["Amber sight glass"])
        summary = ", ".join(f"{label} ({count})" for label, count in counts.most_common())
        medians = []
        for label, _ in counts.most_common():
            if label in colors:
                value = "/".join(str(round(median(ch))) for ch in zip(*colors[label]))
                medians.append(f"{label} {value}")
        fields = (f"{key} · {name}", " · ".join(targets[key]), marker, obj, material, summary, ", ".join(medians))
        yield "<tr>" + "".join(f"<td>{escape(field)}</td>" for field in fields) + "</tr>"
    # The painting loses 33 red levels from near to far. Allow variation in haze.
    if prefix == "L" and min(glass["L13"], glass["L14"]) - glass["L15"] < 12:
        raise ValueError("Recheck recoil lighting. The far glass lost its shaded value")
    yield "</tbody></table>"


def landscape_meshes(scene):
    return [obj for obj in scene.objects if obj.type == "MESH" and
            obj.name.split(".")[0] in {"Alpine river", "Snow shelves", "Sky island"}]


def tile_sheet(parts, path, scene, prefix):
    """Show the packed base tiles before sunset, fog, emission or color grading."""
    page = ['<meta charset="utf-8"><title>Ship materials</title>',
            '<style>body{background:#12212e;color:#ddd;font:17px sans-serif;margin:3em}'
            'figure{display:inline-block;vertical-align:top;width:218px;margin:16px 0}'
            'table{border-collapse:collapse}td,th{text-align:left;padding:.65em;border-bottom:1px solid #445362}'
            'tr:hover{background:#253e50}img{image-rendering:pixelated}figcaption{margin-top:8px}</style>',
            f'<h1>{escape(path.stem)} / Packed base colors</h1>',
            '<p>Each square shows a 16 × 16 tile enlarged 10×. Lighting, emission and procedural surfaces are excluded.</p>']
    for group, objects in (("Ship", parts), ("Landscape", landscape_meshes(scene))):
        page.append(f'<h2>{group}</h2>')
        materials = {mat for obj in objects if obj.type == "MESH" for mat in obj.data.materials}
        for mat in sorted(materials, key=lambda m: m.name):
            surface = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            for link in surface.inputs["Base Color"].links:
                if link.from_node.type != "TEX_IMAGE":
                    continue
                image = link.from_node.image
                if tuple(image.size) != (16, 16):
                    continue
                if not image.packed_file or not image.packed_file.data.startswith(b"\x89PNG"):
                    raise ValueError(f"Pack the 16px tile {image.name} as PNG")
                data = b64encode(image.packed_file.data).decode("ascii")
                page.append(f'<figure><img width="160" height="160" src="data:image/png;base64,{data}">'
                            f'<figcaption>{escape(mat.name)}</figcaption></figure>')
    page.extend(surface_table(scene, parts, prefix))
    path.write_text("\n".join(page), encoding="utf-8")


def check_ripples(scene, center, contacts):
    """Check the two stepped outlines in each tangent plane, excluding the older echo."""
    origins = [obj.matrix_world.translation for obj in contacts]
    quadrants = set()
    for obj in scene.objects:
        if obj.name.split(".")[0] != "Ripple" or obj.hide_render:
            continue
        point = obj.matrix_world.translation
        i = min(range(len(origins)), key=lambda k: (point-origins[k]).length_squared)
        normal = (origins[i]-center).normalized()
        delta = point-origins[i]
        if abs(delta.dot(normal)) > .001:
            raise ValueError(f"{obj.name} left the tangent plane of strike {i}")
        # Round the two design radii to the nearest .196-block cell.
        ring = round(delta.length / .196)
        if ring not in (8, 12):
            raise ValueError(f"{obj.name} left the inner and outer ripple bands")
        local = normal.to_track_quat("Z", "Y").inverted() @ delta
        quadrants.add((i, ring, local.x > 0, local.y > 0))
    if len(quadrants) != 8 * len(origins):
        raise ValueError("Each strike needs both ripple bands in all four quadrants")
    print("Two tangent ripple bands around each strike")


def check_high_clouds(scene):
    """Sample the actual saved ash bounds and mast against both stepped cloud layers."""
    clouds = [o for o in scene.objects if o.name.split(".")[0] == "Cloud shelf" and not o.hide_render]
    if len(clouds) != 2:
        raise ValueError("Keep both layers of stepped clouds")
    eye = scene.camera.matrix_world.translation
    count = 0
    for name in [f"Wake {i:02}" for i in range(1, 9)] + ["Watch mast"]:
        root = scene.objects[name]
        parts = [root] if root.type == "MESH" else root.children
        if not parts:
            raise ValueError(f"Missing ash in {name}")
        for part in parts:
            for corner in part.bound_box:
                ray = part.matrix_world @ Vector(corner) - eye
                check_path(clouds, part, eye, ray.normalized(), ray.length)
                count += 1
    print(f"Clear sky at {count} upper wake and mast bounds samples")


def check_lower_wakes(scene):
    """Check projected ash in front of the ridge and above the neighboring round."""
    def clusters(number):
        for obj in scene.objects[f"Wake {number:02}"].children:
            if obj.hide_render:
                continue
            u, v, depth = world_to_camera_view(scene, scene.camera, obj.matrix_world.translation)
            if depth > 0:
                yield obj, 1344*u, 756*(1-v)

    # The lowest arc dissolves before reaching the summit trees. A broad
    # combined count could pass even with both arcs on the same spruce.
    low = list(clusters(16))
    ravine = [obj for obj, x, y in low if 1010 <= x <= 1230 and 555 <= y <= 710]
    if len(ravine) < 10 or any(y < 510 for _, _, y in low):
        raise ValueError("Fade the lower wake in the ravine below the snowline")
    for obj in ravine:
        for slot in obj.material_slots:
            shader = next(n for n in slot.material.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            if not .03 <= shader.inputs["Alpha"].default_value <= .2:
                raise ValueError("Keep the ravine ash translucent")
    pale = [obj for obj, x, y in clusters(17) if 1200 <= x <= 1255 and 451 <= y <= 494
            and any(slot.material.name == "Pearl ash" for slot in obj.material_slots)]
    if len(pale) < 3:
        raise ValueError("Carry a separate pale wake across the western snow shelf")
    nose = scene.objects["Salvo round.012"]
    u, v, depth = world_to_camera_view(scene, scene.camera, nose.matrix_world.translation)
    across = [obj for obj, x, y in clusters(12) if abs(x-1344*u) < 10]
    if depth <= 0 or not across:
        raise ValueError("Check the rose trail above the neighboring round")
    bottom = max(756*(1-world_to_camera_view(scene, scene.camera, obj.matrix_world @ Vector(p)).y)
                 for obj in across for p in obj.bound_box)
    gap = 756*(1-v)-bottom
    print(f"Ravine and shelf clusters {len(ravine)}, {len(pale)}. Rose trail to nose center {gap:.1f} pixels")
    if not 8 <= gap <= 26:
        raise ValueError("Separate the pink ash from the neighboring nose")


def check_sky_fleet(scene):
    """Verify the physical end of the beam and the separate silhouettes on the horizon."""
    battleship = scene.objects["Struck battleship"]
    beam = scene.objects["Arc"]
    start, end = (beam.matrix_world @ Vector((0, 0, z)) for z in
                  (min(v.co.z for v in beam.data.vertices), max(v.co.z for v in beam.data.vertices)))
    plate = scene.objects["Strike plate"]
    inverse = plate.matrix_world.inverted()
    ray = end - start
    hit, point, _, _ = plate.ray_cast(inverse @ start, (inverse.to_3x3() @ ray).normalized())
    if not hit or plate.hide_render or (plate.matrix_world @ point - end).length > .001:
        raise ValueError("End the beam at the first face of the battleship strike plate")
    check_path(battleship.children_recursive, plate, start, ray.normalized(), ray.length)
    # The emissive tiles straddle the front surface, in unit cube coordinates.
    crust = [o for o in scene.objects if o.name.split(".")[0] == "Strike crust" and not o.hide_render]
    if not crust or min((o.matrix_world.translation-end).length for o in crust) > .35:
        raise ValueError("Keep the heated plate under the beam core")
    for tile in crust:
        corners = [inverse @ tile.matrix_world @ Vector(c) for c in tile.bound_box]
        if not (min(v.x for v in corners) < -.5 < max(v.x for v in corners)
                and all(max(abs(v.y), abs(v.z)) <= .501 for v in corners)):
            raise ValueError("Seat each hot tile on the front of the strike plate")
    fragments = [inverse @ o.matrix_world.translation for o in scene.objects
                 if o.name.split(".")[0] == "Impact debris" and not o.hide_render]
    if not fragments or max(v.x for v in fragments) >= -.5 or max(v.z for v in fragments) <= 1.2:
        raise ValueError("Throw armor fragments outward and above the battleship bow")
    u, v, depth = world_to_camera_view(scene, scene.camera, end)
    print(f"S60 projects to ({1344*u:.1f}, {756*(1-v):.1f})")
    if depth <= 0 or max(abs(1344*u-1084), abs(756*(1-v)-179)) > 2:
        raise ValueError("Check the projected beam contact against S60")
    hull = scene.objects["Battleship armored hull"]
    if hull.hide_render or any(abs(dim-size) > .01 for dim, size in zip(hull.dimensions, (60, 11, 6))):
        raise ValueError("Keep the full 60 by 11 by 6 battleship hull")
    for x in range(60):
        hit, *_ = hull.ray_cast(Vector((x+.5, -12, .5)), Vector((0, 1, 0)))
        if not hit:
            raise ValueError(f"Missing battleship belt at station {x}")
    turrets = [o for o in battleship.children if o.name.split(".")[0] == "Battleship turret"]
    if len(turrets) != 3:
        raise ValueError("Keep three battleship mounts")
    for turret in turrets:
        mouths = [o for o in turret.children if o.name.split(".")[0] == "Bore shadow"]
        if len(mouths) != 2:
            raise ValueError("Expected twin guns")
        axis = turret.matrix_world.to_quaternion() @ Vector((-1, 0, 0))
        for mouth in mouths:
            check_path(battleship.children_recursive, mouth, mouth.matrix_world.translation, axis, 70)
    fans = [o for o in battleship.children if o.name.split(".")[0] == "Battleship rotor"]
    if len(fans) != 2:
        raise ValueError("Keep both stern rotors")
    shafts = [o for o in battleship.children if o.name.split(".")[0] == "Battleship shaft"]
    radii = []
    for fan in fans:
        local = fan.matrix_world.inverted()
        # A static blade gap can hide a collision a quarter turn later.
        axis = fan.matrix_local.to_quaternion() @ Vector((1, 0, 0))
        if (axis - Vector((1, 0, 0))).length > .001:
            raise ValueError("Keep fan spin axes parallel to the hull")
        aligned = [o for o in shafts if (o.location.yz - fan.location.yz).length < .001]
        if len(aligned) != 1 or aligned[0].hide_render:
            raise ValueError("Center each fan on one visible shaft")
        shaft = aligned[0]
        ends = [local @ shaft.matrix_world @ Vector((x, 0, 0)) for x in (-.5, .5)]
        if max(p.yz.length for p in ends) > .001 or not min(p.x for p in ends) < 0 < max(p.x for p in ends):
            raise ValueError("Carry each shaft through its fan hub")
        for name, count in (("Fan boss", 1), ("Fan paddle", 2), ("Fan tip", 2)):
            if sum(o.name.split(".")[0] == name and not o.hide_render for o in fan.children) != count:
                raise ValueError(f"Restore {name} on {fan.name}")
        radii.append(max((part.matrix_local @ v.co).yz.length for part in fan.children
                         for v in part.data.vertices))
        gap = min((local @ part.matrix_world @ v.co).x for part in fan.children for v in part.data.vertices)
        gap -= max((local @ part.matrix_world @ v.co).x for part in battleship.children
                   if part.type == "MESH" and part.name.split(".")[0] != "Battleship shaft"
                   for v in part.data.vertices)
        if gap < .1:
            raise ValueError("Keep the battleship fan clear of its engine")
        print(f"{fan.name} gap {gap:.3f} blocks")
    disc_gap = (fans[0].location.yz - fans[1].location.yz).length - sum(radii)
    if disc_gap < .1:
        raise ValueError("Keep both battleship fan discs separate")
    print(f"Battleship fan disc gap {disc_gap:.3f} blocks")
    for root, bounds in ((battleship, (1065, 120, 1196, 220)),
                         (scene.objects["Sunward destroyer"], (1206, 176, 1303, 220))):
        points = [world_to_camera_view(scene, scene.camera, part.matrix_world @ v.co)
                  for part in root.children_recursive if part.type == "MESH" and not part.hide_render
                  for v in part.data.vertices]
        xs = [1344*p.x for p in points]
        ys = [756*(1-p.y) for p in points]
        box = tuple(round(v) for v in (min(xs), min(ys), max(xs), max(ys)))
        print(f"{root.name} projects to {box} against {bounds}")
        if any(abs(a-b) > 9 for a, b in zip(box, bounds)):
            raise ValueError(f"Recheck the silhouette of {root.name}")
    strike_cam = scene.objects["Battleship Strike"]
    corners = [world_to_camera_view(scene, strike_cam, part.matrix_world @ Vector(corner))
               for part in battleship.children_recursive if part.type == "MESH" and not part.hide_render
               for corner in part.bound_box]
    span = max(p.x for p in corners) - min(p.x for p in corners)
    print(f"Battleship Strike covers {span:.1%} of the frame width")
    if span < .5 or any(p.z <= 0 or not (0 < p.x < 1 and 0 < p.y < 1) for p in corners):
        raise ValueError("Frame the entire battleship at half width or larger in Battleship Strike")
    print("S60 strike on armor, six clear barrels")


def check_sky_rim(scene, shell, radius):
    """Compare the apparent sphere with unoccluded landmarks on the 1344 × 756 painting."""
    if shell.hide_render or any(abs(scale-1) > .0001 for scale in shell.matrix_world.to_scale()):
        raise ValueError("Keep the containment sphere visible at unit scale")
    crown = (368, 323, 287, 257, 232, 213, 196, 184, 175, 168, 166, 167, 170, 177, 188, 204)
    samples = [(25+40*i, y) for i, y in enumerate(crown)]
    samples.extend(((816, 350), (832, 375), (846, 400), (870, 450), (880, 475), (888, 500),
                    (894, 525), (898, 550), (905, 625), (903, 650), (899, 700), (893, 750)))
    camera = scene.camera
    tr, _, bl, tl = camera.data.view_frame(scene=scene)
    center = camera.matrix_world.inverted() @ shell.matrix_world.translation
    if center.z >= -radius:
        raise ValueError("Keep the field in front of the battle camera")
    # Convert the signed miss distance of each camera ray to pixels at center depth.
    scale = 1344 * abs(tl.z) / ((tr.x-tl.x) * -center.z)
    errors = []
    for x, y in samples:
        ray = tl + (tr-tl)*(x/1344) + (bl-tl)*(y/756)
        errors.append((center.cross(ray.normalized()).length-radius)*scale)
    rms = math.sqrt(sum(e*e for e in errors)/len(errors))
    worst = max(map(abs, errors))
    print(f"S54 rim at {len(samples)} rays, RMS {rms:.2f}, maximum {worst:.2f} equivalent pixels")
    if rms > 2 or worst > 5:
        raise ValueError("Check the whole S54 silhouette, including the left shoulder and right limb")


def check_salvo(scene, center, radius):
    """Check the static shot's nose centers and pair each strike with one round."""
    missiles = [obj for obj in scene.objects if obj.name.split(".")[0] == "Missile" and not obj.hide_render]
    contacts = [obj for obj in scene.objects if obj.name.split(".")[0] == "Hot contact" and not obj.hide_render]
    distant = {(981, 250), (948, 277), (936, 301)}
    outbound = {(1040, 230), (1019, 251), (1125, 222), (1139, 215), (1162, 214), (1172, 208), (1151, 246)}
    if len(missiles) != 17 + len(distant) + len(outbound) or len(contacts) != 4:
        raise ValueError("Expected seventeen main rounds, three distant rounds, seven outbound and four hot contacts")
    rigs = {obj.parent for obj in missiles}
    if None in rigs or len(rigs) != len(missiles):
        raise ValueError("Each missile needs a separate rig")
    low_pass = []
    side_view = []
    pending = {obj.name: obj.matrix_world.translation for obj in contacts}
    for obj in missiles:
        caps = [part for part in obj.parent.children
                if part.name.split(".")[0] == "Nose cap" and not part.hide_render]
        if len(caps) != 1:
            raise ValueError(f"{obj.name} needs one visible nose cap")
        cap = caps[0]
        ends = [cap.matrix_world @ Vector((0, 0, z)) for z in
                (min(v.co.z for v in cap.data.vertices), max(v.co.z for v in cap.data.vertices))]
        tip, rear = ends
        axis = cap.matrix_world.to_quaternion() @ Vector((0, 0, 1))
        front = obj.matrix_world @ Vector((0, 0, -.5))
        if not .001 < (front-tip).dot(axis) < (rear-tip).length or (front-tip).cross(axis).length > .001:
            raise ValueError(f"Seat {obj.name} inside the cap behind the nose face")
        separation = (tip - center).length - radius
        if separation < -.001 or (obj.matrix_world.translation - center).length <= radius:
            raise ValueError(f"{obj.name} entered the shield")
        if separation <= .001:
            name = min(pending, key=lambda key: (pending[key] - tip).length, default=None)
            if name is None or (pending[name] - tip).length > .001:
                raise ValueError(f"{obj.name} has no matching hot contact")
            del pending[name]
        else:
            # The pale jacket at the lower rim passes in front of the sphere in this pose.
            u, v, depth = world_to_camera_view(scene, scene.camera, tip)
            if obj.parent.name.startswith("Outbound round "):
                point = next((xy for xy in outbound if abs(1344*u-xy[0]) <= 2
                              and abs(756*(1-v)-xy[1]) <= 2), None)
                target = scene.objects["Strike plate"].matrix_world.translation
                motors = [p for p in obj.parent.children if p.name.startswith("Motor jet") and not p.hide_render]
                if point is None or depth <= 0 or (tip-target).normalized().dot(axis) < .99 or len(motors) != 1:
                    raise ValueError("Aim all outbound rounds at the battleship with visible motors")
                motor = motors[0]
                end = motor.matrix_world @ Vector((0, 0, max(p.co.z for p in motor.data.vertices)))
                a, b, _ = world_to_camera_view(scene, scene.camera, end)
                # Direct jets trail down-left. The flanking jets trail down-right.
                sign = -1 if point[0] < 1090 else 1
                if sign*(a-u)*1344 < 2 or (v-b)*756 < 1:
                    raise ValueError(f"Check visible motor direction at {point}")
                outbound.remove(point)
                continue
            match = next((point for point in distant if abs(1344*u-point[0]) <= 3
                          and abs(756*(1-v)-point[1]) <= 3), None)
            if match:
                if depth < 90:
                    raise ValueError("Keep the distant rounds behind the near salvo")
                ray = tip - scene.camera.matrix_world.translation
                check_path(scene.objects["Struck battleship"].children_recursive, obj,
                           scene.camera.matrix_world.translation, ray.normalized(), ray.length)
                distant.remove(match)
            # S58 can hit the right pixel while pointing nearly into the camera.
            if depth > 0 and abs(1344*u-896) <= 6 and abs(756*(1-v)-344) <= 6:
                end = obj.matrix_world @ Vector((0, 0, .5))
                x, y, z = world_to_camera_view(scene, scene.camera, end)
                dx, dy = 1344*(x-u), 756*(y-v)
                if z <= 0 or not (12 <= dx <= 20 and 2 <= dy <= 8):
                    raise ValueError("Show the pale jacket rising to the right at S58")
                side_view.append(obj.name)
                print(f"S58 nose to jacket end spans {dx:.1f} right and {dy:.1f} up")
            if depth > 0 and abs(1344*u-845) <= 8 and abs(756*(1-v)-650) <= 8:
                ray = (tip - scene.camera.matrix_world.translation).normalized()
                to_center = center - tip
                if to_center.dot(ray) <= 0 or to_center.cross(ray).length >= radius:
                    raise ValueError("Low incoming round must overlap the field from the front")
                low_pass.append(obj.name)
    if outbound:
        raise ValueError(f"Missing outbound rounds at {sorted(outbound)}")
    if distant:
        raise ValueError(f"Missing distant rounds below the beam at {sorted(distant)}")
    if pending:
        raise ValueError(f"Unpaired shield contacts {sorted(pending)}")
    if len(side_view) != 1:
        raise ValueError("Expected one incoming round at S58")
    if len(low_pass) != 1:
        raise ValueError("Expected one low incoming round in front of the field")
    check_ripples(scene, center, contacts)
    print(f"Seventeen main, three distant and seven outbound round centers outside the shield, four paired strikes, low pass by {low_pass[0]}")


def check_sky_landscape(scene):
    """Sample solid terrain faces on the review grid, before smoke and leaf alpha."""
    camera = scene.camera
    upper_right, lower_right, lower_left, upper_left = camera.data.view_frame(scene=scene)

    def samples(names, bounds):
        layers = []
        for name in names:
            obj = scene.objects[name]
            if obj.hide_render:
                raise ValueError(f"Missing landscape mesh {name}")
            local = obj.matrix_world.inverted() @ camera.matrix_world
            layers.append((obj, local.translation, local.to_3x3()))
        x0, y0, x1, y1 = bounds
        for y in range(y0, y1, 2):
            left = upper_left.lerp(lower_left, (y+.5)/756)
            right = upper_right.lerp(lower_right, (y+.5)/756)
            for x in range(x0, x1, 2):
                ray = left.lerp(right, (x+.5)/1344)
                nearest, material = float("inf"), None
                for obj, origin, basis in layers:
                    hit, point, _, index = obj.ray_cast(origin, basis @ ray)
                    if hit:
                        distance = (obj.matrix_world @ point - camera.matrix_world.translation).length
                        if distance < nearest:
                            nearest = distance
                            slot = obj.data.polygons[index].material_index
                            material = obj.data.materials[slot].name
                yield y, material

    leaves = [y for y, mat in samples(["Sky island"], (885, 400, 1040, 490)) if mat == "Alpine oak"]
    if not leaves or not 430 <= min(leaves) <= 445:
        raise ValueError("Recheck the top of the near oak canopy against y = 438")
    layers = ["Alpine river", "Snow shelves"]
    crest = Counter(mat for _, mat in samples(layers, (1140, 460, 1320, 510)))
    cliff = Counter(mat for _, mat in samples(layers, (1140, 510, 1320, 581)))
    rock = cliff["Alpine slate"] + cliff["m_mtn_stone"]
    if rock < .75 * cliff.total():
        raise ValueError("Keep the exposed rock face below the snow shelves")
    if not crest["Alpine ice"] or not crest["Alpine needles"]:
        raise ValueError("Keep snow and spruce on the crest")
    print(f"Near canopy starts at y = {min(leaves)}, rock at {rock}/{cliff.total()} cliff samples")

    # One surviving tree can satisfy a combined crest count. Check the
    # individual crowns, the exposed ledge and the gap above the lower grove.
    for label, bounds, materials, minimum in (
            ("west spruce", (1192, 452, 1217, 478), {"Alpine needles"}, .35),
            ("middle spruce", (1256, 451, 1281, 477), {"Alpine needles"}, .35),
            ("east spruce", (1286, 451, 1310, 477), {"Alpine needles"}, .35),
            ("snow ledge", (1164, 482, 1210, 499), {"Alpine ice"}, .35),
            ("ravine", (1140, 606, 1290, 661), {"Alpine slate", "m_mtn_stone", "Alpine bank"}, .75),
            ("pine terrace", (1140, 681, 1290, 747), {"Alpine needles", "Alpine fir"}, .35)):
        hits = [mat in materials for _, mat in samples(layers, bounds)]
        if sum(hits) < minimum * len(hits):
            raise ValueError(f"Recheck {label} at {bounds}, only {sum(hits)}/{len(hits)} hits")
        print(f"Ridge {label} at {sum(hits)}/{len(hits)} samples")

    # Test the connected course as three separate views. A wide lake alone
    # can cover the same pixel count as a pool with a narrow outlet.
    water = {"Alpine stream", "Alpine run", "Alpine shallows", "Alpine shoal"}
    for label, bounds, allowed, fraction in (
            ("pool", (503, 645, 549, 675), water, .90),
            ("bend", (425, 696, 445, 712), water, .85),
            ("outlet", (382, 732, 402, 750), water, .85),
            ("bank oak", (449, 678, 483, 707), {"Alpine oak"}, .50),
            ("gravel terrace", (509, 690, 579, 713), {"Alpine shingle"}, .65),
            ("rock spur", (515, 721, 567, 751), {"Alpine scree", "Alpine slate"}, .50)):
        hits = [mat in allowed for _, mat in samples(layers, bounds)]
        if sum(hits) < fraction * len(hits):
            raise ValueError(f"Recheck {label} beneath the drive, only {sum(hits)}/{len(hits)} hits")
        print(f"Valley {label} at {sum(hits)}/{len(hits)} samples")


def check_river_tiles(mesh):
    """Check UV pitch and phase diversity on the visible river surface."""
    names = {"Alpine " + key for key in ("stream", "run", "shallows", "shoal")}
    slots = {i: mat.name for i, mat in enumerate(mesh.materials) if mat.name in names}
    phases = {name: set() for name in names}
    cells = set()
    uv = mesh.uv_layers.active.data
    for face in mesh.polygons:
        if face.material_index not in slots or face.normal.z < .99:
            continue
        # Each quad has independent vertices. Compare centers in voxel units.
        pitch = 1.75/1.85
        cells.add(tuple(round(c/pitch - .5) for c in face.center.xy))
        corners = [uv[i].uv for i in face.loop_indices]
        if any(abs(t*16-round(t*16)) > .001 for corner in corners for t in corner):
            raise ValueError("Water UVs must start on whole texels")
        if sorted((v-corners[0]).length_squared for v in corners) != [0, 1, 1, 2]:
            raise ValueError("Keep one full ripple tile per water block")
        phases[slots[face.material_index]].add(tuple(t % 1 for t in corners[0]))
    # Reject isolated puddles and diagonal-only links between adjacent bends.
    if cells:
        stack = [cells.pop()]
        while stack:
            x, y = stack.pop()
            for neighbor in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                if neighbor in cells:
                    cells.remove(neighbor)
                    stack.append(neighbor)
        if cells:
            raise ValueError("Restore the continuous Skybattle river surface")
    for name, offsets in sorted(phases.items()):
        if len(offsets) < 16:
            raise ValueError(f"Vary the ripple offsets on {name}")
        print(f"{name} uses {len(offsets)} ripple offsets")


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

    def check_tiles(mesh, required):
        tiles = {node.image.name for material in mesh.materials for node in material.node_tree.nodes
                 if node.type == "TEX_IMAGE" and node.image and node.image.packed_file
                 and node.interpolation == "Closest" and tuple(node.image.size) == (16, 16)}
        for tile in required:
            if "alpine_" + tile not in tiles:
                raise ValueError(f"Missing packed nearest-neighbor terrain tile {tile} on {mesh.name}")

    required = ("turf", "sod", "bank", "slate", "bark", "oak", "moss", "needles", "fir", "shingle", "stream", "shoal")
    if name == "skybattle":
        required += ("run", "shallows", "scree")
        check_tiles(scene.objects["Snow shelves"].data, ("ice",))
        check_tiles(scene.objects["Sky island"].data, ("turf", "sod", "bank", "slate", "bark", "oak", "moss"))
    else:
        required += ("ice",)
    check_tiles(valley, required)
    ship = Ship.from_scene(name)
    parts = ship.root.children_recursive
    sky = name == "skybattle"
    check_profiles(parts, sky)
    ship.check_clearance(sky)
    check_block_finish(parts)
    check_gold(parts, sky)
    check_framing(scene, parts, sky)
    if sky:
        check_river_tiles(valley)
        check_sky_landscape(scene)
        check_drive(scene, parts)
        check_sky_mount(parts)
        check_sky_shadows(scene, parts)
        check_chase_battery(scene, parts)
        check_foredeck(parts)
        shell = bpy.data.objects["Containment"]
        radius = max(v.co.length for v in shell.data.vertices)
        extent = max((part.matrix_world @ v.co - shell.location).length
                     for part in parts if part.type == "MESH" for v in part.data.vertices)
        if radius - extent < .24:
            raise ValueError("Keep at least .24 blocks between fittings and the shield radius")
        check_sky_rim(scene, shell, radius)
        check_sky_fleet(scene)
        check_high_clouds(scene)
        check_lower_wakes(scene)
        check_salvo(scene, shell.matrix_world.translation, radius)
        print(f"Eight forward rays clear. Shield margin {radius - extent:.3f} blocks")
    else:
        ship.check_hoists()
        battery = bpy.data.objects["Siege battery"]
        mouths, direction = battery_axes(battery)
        check_discharge(scene, parts, mouths, direction)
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
    tile_sheet(parts, output.with_name(f"{name}-materials.html"), scene, "S" if sky else "L")
    hull_stations(parts, output.parent, name)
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


def check_barrel_profile(part):
    """Match four rectangular plates, including the returns at all four corners."""
    expected = {
        (-1.11, -.6, -.6, .6), (.6, 1.11, -.6, .6),
        (-.65, .65, .6, 1.11), (-.65, .65, -1.11, -.6),
    }
    # Identify disconnected solids by mesh connectivity, independent of vertex order.
    mesh = part.data
    adjacent = [set() for _ in mesh.vertices]
    for edge in mesh.edges:
        a, b = edge.vertices
        adjacent[a].add(b)
        adjacent[b].add(a)
    pending = set(range(len(adjacent)))
    while pending:
        stack = [pending.pop()]
        group = []
        while stack:
            i = stack.pop()
            group.append(mesh.vertices[i].co)
            unseen = adjacent[i] & pending
            pending -= unseen
            stack.extend(unseen)
        y = sorted({round(v.y, 4) for v in group})
        z = sorted({round(v.z, 4) for v in group})
        if len(group) != 8 or len(y) != 2 or len(z) != 2 or (*y, *z) not in expected:
            raise ValueError(f"Restore the four stepped plates on {part.name}")
        expected.remove((*y, *z))
    if expected or len(mesh.polygons) != 24 or any(max(map(abs, f.normal)) < .9999 for f in mesh.polygons):
        raise ValueError(f"Missing or beveled plate on {part.name}")


def check_chamber_joints(bore):
    """Fit each band to the meeting faces in bore space, independent of object origins."""
    def bounds(part):
        xs = [(part.matrix_local @ v.co).x for v in part.data.vertices]
        return min(xs), max(xs)

    def radii(obj, diagonal):
        # The flats and their diagonal midpoints can drift independently.
        points = [obj.matrix_local @ v.co for v in obj.data.vertices]
        return sorted({round(abs(p.y), 4) for p in points
                       if abs(p.y) + .0001 >= abs(p.z) and (abs(abs(p.y) - abs(p.z)) < .0001) == diagonal})

    chambers = [o for o in bore.children if o.name.startswith("Honey hydraulic recoil cylinder")]
    joints = [o for o in bore.children if o.name.startswith("Sight glass joint")]
    panes = [o for o in bore.children if o.name.startswith("Sight glass pane")]
    if len(chambers) != 7 or len(panes) != 7 or len(joints) != 6:
        raise ValueError(f"Expected seven honey cores, seven sight glasses and six joints on {bore.name}")
    for part in chambers + joints + panes:
        check_shoulders(part, 48)
    for pane, fill in zip(sorted(panes, key=bounds), sorted(chambers, key=bounds)):
        if (pane.location - fill.location).length > .001:
            raise ValueError(f"Misaligned sight glass on {fill.name}")
        if pane.active_material.name != "Protective sight glass" or fill.active_material.name != "Honey fill":
            raise ValueError(f"Separate the glass and liquid materials on {fill.name}")
        for diagonal in (False, True):
            aperture, honey = radii(fill, diagonal)
            inner, outer = radii(pane, diagonal)
            if not aperture < honey < inner < outer:
                raise ValueError(f"Glass intersects the honey core on {fill.name}")
    spans = sorted(map(bounds, chambers))
    for left, right, band in zip(spans, spans[1:], sorted(map(bounds, joints))):
        if abs(left[1] - right[0]) > .002 or not band[0] < left[1] <= right[0] < band[1]:
            raise ValueError(f"Uncovered sight glass seam on {bore.name} at {left[1]:.3f}")


def check_carriage_trim(parts):
    """Each bronze strip must follow the same support from the foot to the bearing."""
    legs = [p for p in parts if p.name.split(".")[0] == "Carriage"]
    strips = [p for p in parts if p.name.split(".")[0] == "Bearing trim"]
    attached = Counter()
    for strip in strips:
        for leg in legs:
            local = leg.matrix_world.inverted() @ strip.matrix_world
            # Leg and trim are centered unit cubes scaled by Ship.spar.
            points = [local @ Vector((0, 0, z)) for z in (-.42, 0, .42)]
            if all(max(map(abs, p)) <= .501 for p in points):
                attached[leg.name] += 1
                break
        else:
            raise ValueError(f"Detached carriage trim on {strip.name}")
    if len(legs) != 4 or any(attached[leg.name] != 2 for leg in legs):
        raise ValueError("Each carriage leg needs two attached bronze strips")


def check_outer_width(bore):
    """Measure the four exterior limits normal to each saved barrel axis, in blocks."""
    frame = bore.matrix_world.normalized().inverted()
    # World half-spans, measured normal to the bore. The collar stands proud
    # of the straight four-plate jacket, clear coil cover and amber damper.
    radii = {"Muzzle frame": 1.3875, "Barrel": 1.3875, "Coil": 1.675,
             "Flux ring": 1.35, "Field retainer": 1.35, "Induction glass": 1.445,
             "Sight glass pane": 1.3, "Sight glass joint": 1.3, "Gland": 1.3}
    limits = {name: 1.675 for name in ("Coil clamp", "Stage key", "Stage plaque")}
    limits.update({name: 1.366 for name in ("Conduit", "Pulse tap", "Insulator",
                   "Winding contact", "Coil rib", "Jacket", "Corona speck")})
    limits.update({"Cylinder rail": 1.3, "Winding seat": 1.492})
    for part in bore.children:
        label = part.name.split(".")[0]
        if label not in radii and label not in limits:
            continue
        pose = frame @ part.matrix_world
        points = [pose @ vertex.co for vertex in part.data.vertices]
        for axis in (1, 2):
            low = min(p[axis] for p in points)
            high = max(p[axis] for p in points)
            if label in limits:
                if max(-low, high) > limits[label] + .001:
                    raise ValueError(f"{part.name} projects beyond its housing")
            elif max(abs(low + radii[label]), abs(high - radii[label])) > .001:
                raise ValueError(f"Uneven section at {part.name}: {low:.3f} to {high:.3f} blocks")


def check_accelerators(bore):
    """Two glass-covered windings each carry a pair of cyan rings."""
    def positions(name):
        return sorted(o.location.x for o in bore.children
                      if o.name.split(".")[0] == name and not o.hide_render)

    collars = positions("Coil")
    jackets = positions("Jacket")
    rings = positions("Flux ring")
    if (len(collars), len(jackets), len(rings)) != (3, 2, 4):
        raise ValueError(f"Check the accelerator stage count on {bore.name}")
    if positions("Induction glass") != jackets or len(positions("Winding seat")) != 4:
        raise ValueError(f"Check the two induction covers on {bore.name}")
    for cover in (o for o in bore.children if o.name.startswith("Induction glass")):
        if (not cover.active_material or cover.active_material.name != "Fused coil cover"
                or len(cover.data.vertices) != 48 or len(cover.data.polygons) != 48):
            raise ValueError(f"Missing clear dielectric on {cover.name}")
        # Two turns around each corner, unlike the flat chamfer on a honey pane.
        for x in (-1.336, 1.336):
            for y, z in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                for radius in (1.094, 1.156):
                    for u, v in ((.52, 1), (.799, .799), (1, .52)):
                        target = Vector((cover.location.x + x, y*u*radius, z*v*radius))
                        if not any((cover.matrix_local @ p.co - target).length < .001
                                   for p in cover.data.vertices):
                            raise ValueError(f"Check the glass clearance on {cover.name}")
    # Use bore coordinates. Recessing a clamp must preserve its axial station.
    clamps = [p for p in bore.children if p.name.split(".")[0] == "Coil clamp"]
    if len(clamps) != 4 * len(collars):
        raise ValueError(f"Expected four clamps per collar on {bore.name}")
    for x in collars:
        for y, z in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            # The clamp follows the recessed seat on the enlarged casting.
            seat = Vector((x, 1.126*y*1.34/1.2, 1.126*z*1.34/1.2))
            if not any(not p.hide_render and (p.matrix_local.translation - seat).length < .001
                       for p in clamps):
                raise ValueError(f"Missing seated clamp on {bore.name} at {seat}")
    taps = [p for p in bore.children if p.name.split(".")[0] == "Pulse tap" and not p.hide_render]
    for i, x in enumerate(jackets):
        for side in (-1, 1):
            row = sorted(p.location.x - x for p in taps
                         if side*p.location.y > 0 and abs(p.location.x - x) < .4)
            if len(row) != 3 or any(abs(a - b) > .04 for a, b in zip(row, (-.27, 0, .27))):
                raise ValueError(f"Check the three side terminals on {bore.name} at {x:.2f}")
        if not (collars[i] < rings[2*i] < x < rings[2*i+1] < collars[i+1]):
            raise ValueError(f"Misplaced field rings on {bore.name}")
        if (abs(collars[i+1] - collars[i] - 3.45) > .001
                or abs(x - (collars[i]+collars[i+1])/2) > .001
                or abs(rings[2*i] - (x-.696)) > .001 or abs(rings[2*i+1] - (x+.696)) > .001):
            raise ValueError(f"Check the accelerator pitch on {bore.name}")


def check_study_optics(scene):
    """Trace the live surface and compositor connections in each packed study."""
    def source(socket, kind):
        if len(socket.links) != 1 or socket.links[0].from_node.type != kind or socket.links[0].from_node.mute:
            raise ValueError(f"Check {kind} into {socket.node.name} / {socket.name}")
        return socket.links[0].from_node

    nodes = bpy.data.materials["Protective sight glass"].node_tree.nodes
    output, = (n for n in nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
    mix = source(output.inputs["Surface"], "MIX_SHADER")
    glass = source(mix.inputs[1], "BSDF_GLASS")
    factor = source(mix.inputs[0], "MAP_RANGE")
    if (glass.inputs["Roughness"].default_value > .12 or glass.inputs["IOR"].default_value < 1.3
            or factor.inputs["To Min"].default_value > .35):
        raise ValueError("Check the gloss and reflection of the clear cover")

    effect, = (effect for effect in scene.compositor_effects if effect.enable_for_render)
    nodes = effect.node_group.nodes
    output, = (n for n in nodes if n.type == "GROUP_OUTPUT" and n.is_active_output)
    grade = source(output.inputs[0], "HUE_SAT")
    glare = source(grade.inputs[0], "GLARE")
    warp = source(glare.inputs[0], "DISPLACE")
    scale = source(warp.inputs[1], "VECT_MATH")
    blur = source(scale.inputs[0], "BLUR")
    source(blur.inputs[0], "R_LAYERS")
    if (scale.operation != "SCALE" or scale.inputs[3].default_value <= 0
            or blur.inputs[0].links[0].from_socket.name != "Air gradient"):
        raise ValueError("Feed a nonzero air gradient into the pressure displacement")
    for name in ("Pressure", "Pressure fringe"):
        nodes = bpy.data.materials[name].node_tree.nodes
        field, = (n for n in nodes if n.type == "OUTPUT_AOV" and n.aov_name == "Air gradient")
        source(field.inputs["Color"], "VECT_MATH")


def check_study_valley(scene):
    """Check the separate terrain layers and the geometry behind the firing effects."""
    layers = {"Alpine river": "bank moss shingle shoal slate sod stream turf",
              "Valley woodland": "bark fir needles oak", "Summit drifts": "ice"}
    for name, keys in layers.items():
        obj = scene.objects[name]
        tiles = {node.image.name for mat in obj.data.materials for node in mat.node_tree.nodes
                 if node.type == "TEX_IMAGE" and node.image and node.image.packed_file
                 and node.interpolation == "Closest" and tuple(node.image.size) == (16, 16)}
        if obj.hide_render or not obj.data.polygons or any("alpine_" + k not in tiles for k in keys.split()):
            raise ValueError(f"Check visible geometry and packed pixel tiles on {name}")
    for name in ("EnemyCruiser", "EnemyEscort", "EnemyFlagship"):
        for obj in scene.objects[name + "_rigging"].children_recursive:
            if obj.type == "MESH" and (not obj.material_slots or any(not s.material for s in obj.material_slots)):
                raise ValueError(f"Missing distant ship finish on {obj.name}")

    lamps = [o for o in scene.objects if o.name.split(".")[0] == "Signal lamp"]
    if len(lamps) != 3 or any(o.hide_render for o in lamps):
        raise ValueError("Keep the three signal lamps under the hood")
    start = scene.camera.matrix_world.translation
    parts = scene.objects["super-cannon"].children_recursive
    for lamp in lamps:
        ray = lamp.matrix_world.translation - start
        check_path(parts, lamp, start, ray.normalized(), ray.length)

    expected = {"Wave skirt": 9, "Pressure front": 6, "Compression": 9}
    rings = [o for o in scene.objects if o.name.split(".")[0] in expected]
    if Counter(o.name.split(".")[0] for o in rings) != expected:
        raise ValueError("Keep all three pressure wave assemblies")
    for ring in rings:
        # A wrong assumed section size can leave the vertex count intact while
        # stretching an edge through the tube. Compare neighbors in the actual mesh.
        mesh = ring.data
        if len(mesh.vertices) != 480 or ring.hide_render:
            raise ValueError(f"Check the pressure surface on {ring.name}")
        for edge in mesh.edges:
            a, b = (mesh.vertices[i].co for i in edge.vertices)
            angle = a.xy.angle(b.xy)
            if min(angle, abs(angle - math.tau/40)) > .001 or abs(a.z-b.z) > .32:
                raise ValueError(f"Broken pressure section on {ring.name}")


def check_study_gear(parts):
    """Surface intersections in the saved pose, including the far side of the battery."""
    from mathutils.bvhtree import BVHTree

    def surface(obj):
        vertices = [obj.matrix_world @ v.co for v in obj.data.vertices]
        return BVHTree.FromPolygons(vertices, [list(face.vertices) for face in obj.data.polygons])

    saddle, = (o for o in parts if o.name == "Elevation saddle")
    if bpy.data.objects["Siege battery"].parent != saddle:
        raise ValueError("The complete battery must elevate on its saddle")
    frame = saddle.matrix_world.inverted()
    for name in ("Reduction gear hub", "Axle", "Axle boss", "Axle stub", "Axle collar"):
        pair = [frame @ o.matrix_world.translation for o in parts if o.name.split(".")[0] == name]
        if (len(pair) != 2 or pair[0].y * pair[1].y >= 0 or abs(pair[0].y + pair[1].y) > .001
                or any(math.hypot(pt.x, pt.z) > .001 for pt in pair)):
            raise ValueError(f"{name} must share the transverse elevation axis on both sides")

    gears = {o: surface(o) for o in parts if o.type == "MESH" and o.name.startswith("Reduction gear")}
    expected = {"Receiver lip": 12, "Receiver rim": 12, "Lip stud": 24, "Trunnion web": 14,
                "Carriage foot": 6, "Foot band": 6, "King post": 4, "Carriage": 4,
                "Socket flange": 36, "Bearing cheek": 4, "Bearing rebate": 4, "Cheek outline": 4,
                "Cast ledge": 4, "Recoil gusset": 6, "Gusset edge": 6, "Gusset seat": 3,
                "Bed casting": 3, "Bed strap": 6}
    guards = [o for o in parts if o.name.split(".")[0] in expected]
    if not gears or Counter(o.name.split(".")[0] for o in guards) != expected:
        raise ValueError("Check the elevation gear, three receiver surrounds and two bearing supports")
    for guard in guards:
        mesh = surface(guard)
        for gear, other in gears.items():
            if mesh.overlap(other):
                raise ValueError(f"{guard.name} cuts into {gear.name}")


def check_study_stern(scene, parts):
    """A turret center alone misses extra gun tiers and an obscured service light."""
    near = []
    tiers = Counter()
    for tube in parts:
        if tube.name.split(".")[0] != "Broadside":
            continue
        side = tube.location.y < .5
        upper = tube.location.z > 11
        tiers[side, upper] += 1
        end = max(v.co.z for v in tube.data.vertices)
        tip = tube.matrix_world @ Vector((0, 0, end))
        direction = (tip - tube.matrix_world.translation).normalized()
        check_path(parts, tube, tip, direction, 40)
        if side:
            u, v, depth = world_to_camera_view(scene, scene.camera, tip)
            x, y = round(1344*u), round(756*(1-v))
            tx, ty = (1190, 422) if upper else (1252, 455)
            if depth <= 0 or abs(x-tx) > 14 or abs(y-ty) > 6:
                raise ValueError(f"Recheck {tube.name} tip at {(x, y)} against {(tx, ty)}")
            near.append((x, y))
    if len(tiers) != 4 or set(tiers.values()) != {2}:
        raise ValueError("Check both pairs of stern guns on each side")
    pane, = [o for o in parts if o.name.split(".")[0] == "Hatch pane" and o.location.y < .5]
    start = scene.camera.matrix_world.translation
    ray = pane.matrix_world.translation - start
    check_path(parts, pane, start, ray.normalized(), ray.length)
    print(f"Clear stern tips {sorted(near)} and visible service light")


def inspect_leviathan_study(filename, variant):
    """Measure the 120-block studies independently of the numbered baseline."""
    import json

    bpy.ops.wm.open_mainfile(filepath=str(ROOT / "studio/studies" / filename))
    scene = bpy.context.scene
    ship = Ship.from_scene("super-cannon")
    parts = ship.root.children_recursive
    ship.check_clearance(False)
    ship.check_hoists(inner_links=8)
    check_study_stern(scene, parts)
    check_study_gear(parts)
    check_study_valley(scene)
    check_study_optics(scene)
    check_framing(scene, parts, False)
    check_gold(parts, False, joints_per_bore=6)
    if variant == "solis":
        check_carriage_trim(parts)
    if any(im.source == "FILE" and not im.packed_file for im in bpy.data.images):
        raise ValueError("Pack all study images")
    hull = scene.objects["Citadel"]
    if any(abs(a-b) > .001 for a, b in zip(hull.dimensions, (120, 17, 13))):
        raise ValueError("Check the Leviathan study hull bounds")
    points = [hull.matrix_world @ vertex.co for vertex in hull.data.vertices]
    start = min(p.x for p in points)
    top = max(p.z for p in points)
    mid = (max(p.y for p in points)+min(p.y for p in points))/2
    sections = [{} for _ in range(120)]
    for face in hull.data.polygons:
        if abs(face.normal.y) < .9:
            continue
        pos = hull.matrix_world @ face.center
        row = sections[int(pos.x-start)]
        k = int(top-pos.z)
        row[k] = max(row.get(k, 0), round(2*abs(pos.y-mid)))
    widths = [[row[k] for k in range(len(row))] for row in sections]
    page = (ROOT / "docs/assets/concept/leviathan-study.html").read_text()
    check_study_markers(scene, parts, page, variant)
    if widths != json.loads(page.split("const rows=", 1)[1].splitlines()[0]):
        raise ValueError("Refresh the station widths from the packed hull")

    turret = scene.objects["Siege battery"]
    battery_axes(turret)
    regions, _ = json.JSONDecoder().raw_decode(page.split("const regions=", 1)[1])
    centers = {row[0]: tuple(row[3:5]) for row in regions}
    bores = sorted((o for o in turret.children if o.name.split(".")[0] == "Bore"),
                   key=lambda o: o.location.y)
    for label, bore in zip(("Near", "Middle", "Far"), bores, strict=True):
        frames = [o for o in bore.children if o.name.startswith("Muzzle frame")]
        if len(frames) != 1:
            raise ValueError(f"Check the jacket at {bore.name}")
        check_outer_width(bore)
        check_barrel_profile(frames[0])
        jackets = [o for o in bore.children if o.name.split(".")[0] == "Barrel"]
        if len(jackets) != 14:
            raise ValueError(f"Expected fourteen jacket sections on {bore.name}")
        for jacket in jackets:
            check_barrel_profile(jacket)
        check_chamber_joints(bore)
        check_accelerators(bore)
        chambers = sorted((o for o in bore.children if o.name.startswith("Honey hydraulic recoil cylinder")),
                          key=lambda o: o.location.x)
        for title, obj in ((label + " muzzle", frames[0]), (label + " honey damper", chambers[3])):
            u, v, depth = world_to_camera_view(scene, scene.camera, obj.matrix_world.translation)
            if depth <= 0 or centers.get(title) != (round(1344*u), round(756*(1-v))):
                raise ValueError(f"Refresh the centered gallery crop for {title}")
        for y in (-.598, 0, .598):
            for z in (-.598, 0, .598):
                a = bore.matrix_world @ Vector((-30.51, y, z))
                b = bore.matrix_world @ Vector((-2.77, y, z))
                check_path(bore.children, bore, a, (b-a).normalized(), (b-a).length)
    print(f"{filename} matches 120 hull sections, 21 chambers, 18 gold joints, "
          "6 accelerator stages and 27 dry bore rays")


if __name__ == "__main__":
    sets = {"skybattle": "Sky Duel", "super-cannon": "Siege"}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", choices=sets, default="skybattle")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    inspect_scene(args.scene, sets[args.scene])
    if args.scene == "skybattle":
        from inspect_launchers import check_boilers, check_launchers

        for width, capacity in ((13, 8), (15, 16)):
            study = ROOT / "studio" / "studies" / f"skybattle-{width}.blend"
            bpy.ops.wm.open_mainfile(filepath=str(study))
            scene = bpy.context.scene
            shell = scene.objects["Containment"]
            radius = max(v.co.length for v in shell.data.vertices)
            check_boilers(scene)
            check_launchers(scene, capacity)
            check_salvo(scene, shell.matrix_world.translation, radius)
            check_chase_battery(scene, scene.objects["skybattle"].children_recursive)
    else:
        inspect_leviathan_study("Leviathan-120.blend", "base")
        inspect_leviathan_study("Leviathan-Solis.blend", "solis")
