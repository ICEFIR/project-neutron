"""Trailer sets for the sky duel and the triple-bore siege battery. One unit per block."""
import math
import random

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import render_blender as art


FIELD_BAYS = 10
FIELD_PITCH = 1.87
FIELD_START = 2.35
MOUNT_X = -2.75
PIVOT_Z = 7.69
GANTRY_X = 19


def group(name, parent=None, location=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.parent = parent
    return obj


# Local YZ outlines. The accelerator has broad chamfers between the four flats.
CHAMFERED = ((-1, -.42), (-.42, -1), (.42, -1), (1, -.42),
             (1, .42), (.42, 1), (-.42, 1), (-1, .42))
SQUARE = ((-1, -1), (1, -1), (1, 1), (-1, 1))
STEPPED = ((-1, -.625), (-.625, -.625), (-.625, -1), (.625, -1),
           (.625, -.625), (1, -.625), (1, .625), (.625, .625),
           (.625, 1), (-.625, 1), (-.625, .625), (-1, .625))


def breech_outline():
    """Five small square steps per shoulder between the four wide flats."""
    quarter = [(1, .5)]
    for i in range(1, 6):
        y = 1 - .1 * i
        quarter.extend(((y, .5 + .1 * (i - 1)), (y, .5 + .1 * i)))
    points = []
    for _ in range(4):
        points.extend(quarter)
        quarter = [(-z, y) for y, z in quarter]
    return tuple(points)


BREECH = breech_outline()
SADDLE = ((1, .5), (.8, .5), (.8, .75), (.56, .75), (.56, 1),
          (-.56, 1), (-.56, .75), (-.8, .75), (-.8, .5), (-1, .5),
          (-1, -.5), (-.8, -.5), (-.8, -.75), (-.56, -.75), (-.56, -1),
          (.56, -1), (.56, -.75), (.8, -.75), (.8, -.5), (1, -.5))


def sky_half_width(x):
    """Count full blocks on either side of the centerline at each station."""
    # Broaden the boiler shelf into the gun deck before the first wheel.
    if x < -15:
        return min(4, x + 21)
    if x < -13:
        return 5
    if x < -10:
        return 6
    if x < 4:
        return 7
    # Hold two extra courses through the ports before narrowing to the stem.
    if x < 8:
        return 6
    if x < 14:
        return 5
    if x < 17:
        return 4
    if x < 19:
        return 3
    if x < 22:
        return 2
    return 1 if x < 25 else 0


class Ship:
    def __init__(self, name, materials):
        self.root = group(name)
        self.mats = materials

    @classmethod
    def from_scene(cls, name):
        """Read an existing rig for inspection without creating another root."""
        rig = cls.__new__(cls)
        rig.root = bpy.data.objects[name]
        rig.mats = {}
        return rig

    def box(self, name, center, size, finish, parent=None, rotation=None):
        return art.add_box(name, Vector(center), Vector(size), self.mats[finish], rotation, parent or self.root)

    def spar(self, name, start, end, width, finish, parent=None):
        delta = Vector(end) - Vector(start)
        return self.box(name, Vector(start) + delta / 2, (width, width, delta.length), finish,
                        parent, delta.to_track_quat("Z", "Y").to_euler())

    def axle(self, name, x, y, z, radius, length, finish, parent=None, *, outline=None):
        if outline is None:
            outline = SQUARE if radius <= .48 else STEPPED
        mesh_name = f"Axle.{len(outline)}.{finish}"
        mesh = bpy.data.meshes.get(mesh_name)
        if mesh is None:
            n = len(outline)
            verts = [(end, u, v) for end in (-.5, .5) for u, v in outline]
            faces = [tuple(reversed(range(n))), tuple(range(n, 2*n))]
            for i in range(n):
                j = (i+1) % n
                faces.append((i, j, j+n, i+n))
            mesh = bpy.data.meshes.new(mesh_name)
            mesh.from_pydata(verts, [], faces)
            uv = mesh.uv_layers.new().data
            for face in mesh.polygons:
                for index, corner in zip(face.loop_indices, face.vertices):
                    a, b, c = verts[corner]
                    if face.index < 2:
                        uv[index].uv = ((1+b)/2, (1+c)/2)
                    else:
                        uv[index].uv = (a+.5, (1+(b if abs(face.normal.z) > .5 else c))/2)
            mesh.materials.append(self.mats[finish])
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        obj.parent = parent or self.root
        obj.location = (x, y, z)
        obj.scale = (length, radius, radius)
        return obj

    def wheel(self, x, y, z, radius, teeth=None, phase=0):
        # Leave daylight between the spokes. All parts rotate with the Y axle.
        wheel = group("Reduction gear", self.root, (x, y, z))
        # The skyship gears share a tooth pitch. The large siege wheel is isolated.
        rim_width = radius * .15
        if teeth is None:
            teeth = 24
            spoke_length = radius * .61
            rim_center, rim_length = .79 * radius, radius * 5.1 / teeth
            tooth_center, tooth_depth, tooth_width = .92 * radius, .17 * radius, radius * 2.6 / teeth
        else:
            spoke_length = radius * .70
            rim_center = radius - .16 - rim_width / 2
            rim_length = 2 * (radius - .16) * math.tan(math.pi / teeth)
            tooth_center, tooth_depth, tooth_width = radius - .035, .27, .21
        self.box("Reduction gear hub", (0, 0, 0), (.48 * radius, .8, .48 * radius), "iron", wheel)
        for i in range(teeth):
            angle = i * math.tau / teeth + phase
            radial = Vector((math.cos(angle), 0, math.sin(angle)))
            turn = Euler((0, -angle, 0))
            self.box("Reduction gear rim", radial * rim_center, (rim_width, .55, rim_length),
                     "brass", wheel, turn)
            self.box("Reduction gear tooth", radial * tooth_center, (tooth_depth, .49, tooth_width),
                     "brass", wheel, turn)
            if i % 2 == 0:
                self.box("Reduction gear spoke", radial * (.46 * radius), (spoke_length, .39, radius * .108),
                         "brass", wheel, turn)

    def check_clearance(self, sky):
        """Keep the outboard fittings beyond the moving gears on both flanks."""
        bpy.context.view_layer.update()
        parts = self.root.children_recursive
        # Pitch about the transverse axis preserves lateral distances.
        midline = .5 if sky else 0
        inboard = ("Reduction gear", "Citadel") if sky else ("Reduction gear", "Round", "Ogive")
        limit = max(abs((obj.matrix_world @ vertex.co).y - midline)
                    for obj in parts if obj.type == "MESH" and obj.name.startswith(inboard)
                    for vertex in obj.data.vertices)
        # Keep all struts between the blade planes, including the displaced pod origin.
        if sky:
            self.check_drive_clearance(parts)
            braces = [p for p in parts if p.name.split(".")[0] == "Strut"]
            rotors = [p for p in parts if p.name.split(".")[0] == "Propeller"]
            if len(braces) != 2 or len(rotors) != 4:
                raise ValueError("Expected two braced pods with twin rotors")
            for rotor in rotors:
                inverse = rotor.matrix_world.inverted()
                thickness = max(abs((blade.matrix_local @ v.co).x)
                                for blade in rotor.children for v in blade.data.vertices)
                for brace in braces:
                    pose = inverse @ brace.matrix_world
                    xs = [(pose @ v.co).x for v in brace.data.vertices]
                    if min(xs) <= thickness and max(xs) >= -thickness:
                        raise ValueError(f"{brace.name} enters the sweep plane of {rotor.name}")
        for obj in parts:
            if sky and obj.name.startswith("Blade"):
                # Sweep the entire disc about local X, including the blade corners.
                rotor = obj.parent
                radius = max(math.hypot(point.y, point.z) for point in
                             (obj.matrix_local @ vertex.co for vertex in obj.data.vertices))
                clearance = abs(rotor.matrix_world.translation.y - midline) - radius
            elif not sky and obj.name.startswith(("Crane leg", "Gantry foot", "Brace", "Lattice ")):
                clearance = min(abs((obj.matrix_world @ vertex.co).y) for vertex in obj.data.vertices)
            else:
                continue
            if clearance <= limit:
                raise ValueError(f"Move {obj.name} outboard past {limit:.3f} blocks from the centerline")

    def check_drive_clearance(self, parts):
        """The continuous waist needs lateral clearance behind all six wheels."""
        hull, = [p for p in parts if p.name == "Citadel"]
        edge = max(abs((hull.matrix_local @ v.co).y-.5) for v in hull.data.vertices)
        wheels = [p for p in parts if p.name.split(".")[0] == "Reduction gear"]
        if len(wheels) != 6:
            raise ValueError("Check the three wheels on each flank")
        for wheel in wheels:
            half = max(abs((obj.matrix_local @ v.co).y)
                       for obj in wheel.children for v in obj.data.vertices)
            if abs(wheel.location.y-.5)-half <= edge:
                raise ValueError(f"{wheel.name} intersects the hull")

    def check_hoists(self, *, inner_links=3):
        """Detect detached static components using projected bounds in the ship frame."""
        parts = self.root.children_recursive
        inverse = self.root.matrix_world.inverted()

        def bounds(obj):
            pose = inverse @ obj.matrix_world
            corners = [pose @ Vector(corner) for corner in obj.bound_box]
            return [(min(axis), max(axis)) for axis in zip(*corners)]

        def connected(objects, anchor):
            # Broad phase only. This catches gaps, not stress, mesh contact or load capacity.
            pending = {obj: bounds(obj) for obj in objects}
            frontier = [pending.pop(anchor)]
            while frontier:
                origin = frontier.pop()
                for obj, box in list(pending.items()):
                    if all(low <= b+.001 and a <= high+.001 for (low, high), (a, b) in zip(origin, box)):
                        frontier.append(pending.pop(obj))
            if pending:
                raise ValueError(f"Detached crane part: {next(iter(pending)).name}")

        def members(label):
            return [o for o in parts if o.name.split(".")[0] == label and not o.hide_render]

        def ordered(label, axis):
            pair = members(label)
            if len(pair) != 2:
                raise ValueError(f"Expected two visible {label} members")
            return sorted(pair, key=lambda o: o.location[axis])

        lower, upper = ordered("Girder", 2)
        back_low, back_high = ordered("Rear chord", 2)
        # A solid slab can pass a connectivity test while filling every opening.
        for front, rear in ((lower, back_low), (upper, back_high)):
            if bounds(rear)[0][0] - bounds(front)[0][1] < .8:
                raise ValueError("Keep the front and rear chords separated")
        if len(members("Truss")) != 80 or len(members("Cross web")) != 80:
            raise ValueError("Keep crossed braces across all twenty gantry bays")
        for end in ordered("Gantry end", 1):
            for rail in (lower, upper, back_low, back_high):
                connected([rail, end], rail)
        for post in ordered("Chain post", 1):
            connected([upper, post], upper)
        for sill, shoe in zip(ordered("Crane sill", 1), ordered("Post shoe", 1)):
            connected([sill, shoe], sill)
            legs = [o for o in members("Crane leg") if abs(o.location.y-shoe.location.y) < .6]
            if len(legs) != 2:
                raise ValueError("Each crane shoe needs two upright legs")
            for leg in legs:
                connected([leg, sill], sill)
            connected([*legs, lower, back_low, shoe], shoe)
        for hoist, intervals in zip(ordered("Hoist", 1), (24, inner_links)):
            children = [o for o in hoist.children if not o.hide_render]
            # Each interval has two sides and two ends in each of the two falls.
            for name, count in (("Trolley", 1), ("Spreader", 1), ("Sling eye", 2), ("Sling", 2),
                                ("Transit lock", 2), ("Load", 1), ("Chain link", 4*intervals),
                                ("Chain end", 4*intervals)):
                if sum(obj.name.split(".")[0] == name for obj in children) != count:
                    raise ValueError(f"Check {name} on {hoist.name}")
            carriage, = [o for o in children if o.name.split(".")[0] == "Trolley"]
            for rail in (lower, back_low):
                connected([rail, carriage], rail)
            connected([lower, *children], lower)
            if inner_links > 3:
                # A transit lock can keep a broken fall connected in the broad-phase graph.
                case, = [o for o in children if o.name.split(".")[0] == "Gearcase step"]
                beam, = [o for o in children if o.name.split(".")[0] == "Spreader"]
                top = bounds(case)[2][0]
                bottom = bounds(beam)[2][1]
                if top - bottom < (intervals - 3) * .23:
                    raise ValueError(f"Show the exposed chains below {hoist.name}")
                for side in (-1, 1):
                    fall = [o for o in children if o.name.split(".")[0] in ("Chain link", "Chain end")
                            and side * o.location.x > 0]
                    if len(fall) != 4 * intervals:
                        raise ValueError(f"Unbalanced chain pair on {hoist.name}")
                    connected([beam, *fall, case], beam)

    def hull(self, siege):
        grid = art.VoxelGrid()
        end = 74 if siege else 27
        start = -21 if siege else -20
        for x in range(start, end + 1):
            # The siege vessel faces -X. Its forecastle overhangs a stepped, deep keel.
            if siege:
                width = min(6, 1 + (x - start) // 2, 1 + (end - x) // 2)
                depth = min(10, 1 + (x - start) // 2, 2 + (end - x) // 4)
                # Carry the aft battery on a full deck over a raked counter.
                # Shorten each successive lower course before narrowing it.
                if x >= 45:
                    depth = min(depth, 2 + (end-x)//5)
            else:
                # Broad transom shoulders over a recessed timber course and a narrow keel.
                # Terminate the three-wide forecastle with a single square stem.
                width = sky_half_width(x)
                depth = min(7, 3 + (x-start)//2, 2 + (end-x)//2)
                if x >= 15:
                    depth = min(depth, 1 + (end-x)//3)
                if x >= 20:
                    # Carry the rising stripe over the shoe and end it at the stem.
                    depth = 3 if x < 22 else 1
                if x < -5 or x >= 13:
                    depth = min(depth, 6)
                if -18 <= x <= -10:
                    depth = 5 if x in (-18, -17, -14, -13) else 6
            # Continue the same finish over the structural cells and projecting plates.
            upper, stripe = ("stern steel", "stern belt") if x < -15 else ("waist steel", "belt")
            for layer in range(depth):
                if siege:
                    beam = max(0, width - max(0, layer - 1) // 2)
                    if x >= 48 and layer >= 2:
                        beam = min(beam, max(0, 6 - (x-48)//4 - (layer-2)//2))
                    if 4 <= layer < 9 and width == 6 and x < 48:
                        beam += 1
                else:
                    setback = (0, 0, 0, 1, 2, 2, 3)[layer]
                    # Carry the armored cheeks down behind the driven wheels.
                    # Keep the top of the drum clear beneath the last course.
                    if -10 <= x < 7:
                        setback = (0, 0, 0, 1, 1, 2, 3)[layer]
                    beam = max(0, width - setback)
                if siege and layer >= 4:
                    beam = max(0, min(beam, 13 - layer + (x // 2) % 2))
                    for side in (-1, 1):
                        if beam > 1 and (x + layer) % 3 == 0:
                            pos = (x + .5, .5 + side * (beam + .6), 2.5 - layer)
                            self.box("Bilge plate", pos, (.97, .62, .97), "andesite")
                for y in range(-beam, beam + 1):
                    finish = "iron" if (x + layer) % 5 else "andesite"
                    if layer == 0:
                        finish = "spruce" if abs(y) < beam else "bronze" if siege else "iron"
                    if siege and layer == 0 and x < start + 2:
                        finish = "andesite"
                    if not siege and layer == 3:
                        finish = "spruce"
                    if not siege and layer < 2 and x <= 13 and abs(y) == beam:
                        finish = upper
                    if not siege and layer == 2 and x < 12:
                        finish = stripe
                    if layer == 4 and abs(y) == beam and siege and x in (2, 3, 12, 13):
                        finish = "lantern"
                    grid.set(x, y, 2 - layer, finish)
            open_bow = not siege and x >= 19
            if open_bow and x >= end-2:
                continue
            gauge = .085 if open_bow else .14
            if x > start and width != previous_width and (siege or x >= 0):
                for side in (-1, 1):
                    for z in (3.34, 3.78):
                        self.box("Corner rail", (x, .5 + side * ((width + previous_width) / 2 + .27), z),
                                 (gauge if open_bow else .15, 1.14, gauge), "spruce")
            previous_width = width
            for side in (-1, 1):
                edge = .5 + side * (width + .5)
                if siege and x % 3 == 0 and depth >= 4 and x <= 48:
                    self.box("Knee", (x + .5, edge, 1.16), (.31, .31, 3.63), "iron")
                    for z in (.36, 2.46):
                        self.box("Rivet", (x + .5, edge + side * .18, z), (.22, .14, .22), "brass")
                if not siege and x < -17:
                    # Half-block returns break up the full-block steps at the transom.
                    for layer in range(3):
                        self.box("Transom return", (x+.76, edge+side*.237, 2.5-layer),
                                 (.48, .49, .989), stripe if layer == 2 else upper)
                    for tier in range(3):
                        self.box("Transom shelf", (x+.66, edge-side*.17, -.089-tier*.156),
                                 (.68, .86-tier*.105, .15), "plank")
                if not siege and -17 <= x < 18:
                    # Carry a continuous outer skin from the stores to the valve bank.
                    raised = x < -10
                    if raised:
                        for layer in range(3):
                            self.box("Quarter plate", (x+.5, edge + side*.18, 2.5-layer),
                                     (.995, .39, .995), stripe if layer == 2 else upper)
                        self.box("Armor lip", (x+.5, edge+side*.38, 2.96),
                                 (.98, .09, .08), "pewter")
                    # Three narrow timber lips follow the armor relief. The lower
                    # iron shoes step inward over the rudder and nozzle cradle.
                    if -10 <= x < 7:
                        projection = .84 if -7 <= x < 5 else .58
                        for tier in range(2):
                            self.box("Broadside step", (x+.5, edge-side*(1-projection/2), -.23-tier*.43),
                                     (.997, projection, .413), "plank")
                        for tier in range(2):
                            reach = projection-.16-tier*.17
                            self.box("Lower armor", (x+.5, edge-side*(1+tier-reach/2), -1.46-tier*.93),
                                     (.997, reach, .92), "iron")
                        self.box("Chine cap", (x+.5, edge-side*2.14, -3.15),
                                 (.997, 1.13, .32), "spruce")
                    elif raised:
                        for tier in range(3):
                            shelf = .98 - tier*.077
                            self.box("Belt shelf", (x+.5, edge-side*(1-shelf/2), -.108-tier*.212),
                                     (.997, shelf, .198), "plank")
                        shoe = 1.41
                        height = 1.32 if depth == 6 else 1.1
                        self.box("Chine shoe", (x+.5, edge-side*(2-shoe/2), -.625-height/2),
                                 (.985, shoe, height), "iron")
                        self.box("Chine board", (x+.5, edge-side*1.74, -.778-height),
                                 (.31, .77, .99), "plank", rotation=Euler((0, math.pi/2, 0)))
                    else:
                        shelf = .61 if x % 4 in (1, 2) else .31
                        self.box("Belt shelf", (x+.5, edge-side*(1-shelf/2), -.21),
                                 (.995, shelf, .42), "spruce")
                if not siege and x < 0:
                    continue
                if not siege and 12 <= x < 23:
                    # Wrap the exposed end of each wider step before continuing uphill.
                    rise = (x-11)/8
                    self.box("Rising belt", (x+.5, edge+side*.028, .5+rise),
                             (.996, .084, .995), "belt")
                    if width < sky_half_width(x-1):
                        self.box("Belt turn", (x+.027, edge+side*.53, .4375+rise),
                                 (.08, 1.06, .995), "belt")
                if not siege and 4 <= x < 19:
                    if 7 <= x <= 13:
                        # Let the dark lower course show underneath the return pipes.
                        self.box("Forward chine", (x+.5, edge-side*1.31, -1.49),
                                 (.995, 1.42, 1.1), "iron")
                    # The raised timber bulwark replaces the open rail beside the battery.
                    # Rotate the shared box so the oak grain follows each horizontal board.
                    for tier in range(3):
                        self.box("Bow plank", (x+.5, edge-side*(.19-.04*tier), 3.17+tier*.32),
                                 (.31, .63, .997), "plank", rotation=Euler((0, math.pi/2, 0)))
                    self.box("Cap rail", (x+.5, edge-side*.17, 4.01), (1, .83, .105), "oak cap")
                    continue
                if open_bow:
                    # Leave the fairlead clear between the two horns.
                    if x in (19, 21, 22, 24):
                        station = x + (.9 if x == 24 else .5)
                        self.box("Bow stanchion", (station, edge-side*.23, 3.4), (.107, .12, .84), "spruce")
                        self.box("Stanchion cap", (station, edge-side*.23, 3.85), (.15, .15, .09), "brass")
                    # Terminate both handrails on the final stanchion.
                    span = .9 if x == 24 else 1
                    for z in (3.34, 3.78):
                        self.box("Bow rail", (x+span/2, edge-side*.23, z), (span, gauge, gauge), "spruce")
                    continue
                # Leave service openings at the outboard grate and both shell trays.
                gap = siege and ((side < 0 and -5 <= x < -2) or 13 <= x < 19)
                if gap:
                    if x in (-5, -3, 13, 18):
                        post = x if x in (-5, 13) else x + 1
                        self.box("Gate jamb", (post, edge-side*.23, 3.41), (.15, .18, .88), "spruce")
                else:
                    if x % 2 == 0 or width < 6:
                        self.box("Bulwark", (x + .5, edge - side * .23, 3.41), (.15, .18, .88), "spruce")
                    for z in (3.34, 3.78):
                        if (x < -17 or x > end - 2) and width < 4:
                            self.box("Rail return", (x + .5, edge - side * .66, z), (.14, 1, .14), "spruce")
                        self.box("Rail", (x + .5, edge - side * .23, z), (1, .14, .14), "spruce")
                if siege and x % 2 == 0:
                    for dx in (-.35, .35):
                        self.box("Belt stud", (x + .5 + dx, edge + side * .04, 2.79),
                                 (.105, .11, .105), "gold")
                if siege and width == 6 and x >= -8:
                    self.box("Steam line", (x + .5, edge + side * .19, 1.22), (1, .24, .24), "copper")
                    if x % 4 == 0:
                        self.box("Flange", (x + .5, edge + side * .19, 1.22), (.25, .43, .43), "brass")
                if siege and x in (12, 25):
                    self.box("Scuttle", (x + .5, edge, 1.88), (.92, .38, .73), "brass")
                    self.box("Glow", (x + .5, edge + side * .25, 1.88), (.59, .15, .42), "lantern")
        grid.build_object("Citadel", self.mats, world_matrix=Matrix.Identity(4), voxel_size=1).parent = self.root

    def bridge(self):
        # Each upper storey steps aft. The forward pilot windows face the crane.
        for level, (front, back, half) in enumerate(((27, 56, 5), (29, 50, 4), (31, 47, 4),
                                                     (33, 45, 3), (35, 44, 3), (36, 43, 2))):
            z = 3 + level*2.18
            # Group six working levels into an armored lower body and one
            # projecting pilot gallery. Leave the upper lookout independent.
            gallery = level in (0, 4)
            overhang = .77 if gallery else .18
            for x in range(front, back):
                for side in (-1, 1):
                    y = .5 + side*(half-.5)
                    self.box("Bridge wall", (x+.5, y, z+.54), (1, 1, 1.08), "iron")
                    self.box("Window pier", (x+.09, y, z+1.53), (.18, 1, .96), "andesite")
                    self.box("Side light", (x+.59, y, z+1.5), (.78, .79, .62),
                             "pilot light" if (x+3*level)%9 in (2, 3) else "glass")
                    self.box("Window sill", (x+.5, y+side*.48, z+1.04), (1, .33, .15), "bronze")
            for x, sign in ((front, -1), (back-1, 1)):
                for y in range(2-half, half):
                    self.box("Bridge fascia", (x+.5, y, z+.52), (1, 1, 1.04), "andesite")
                    self.box("Pilot window", (x+.5, y, z+1.53), (.75, .95, .62), "glass")
                    if (level, y) in ((1, -2), (2, 1), (3, 2)):
                        for dz in (-.12, .12):
                            self.box("Bridge slit", (x+.5+sign*.39, y, z+1.53+dz),
                                     (.05, .31, .13), "pilot light")
                    self.box("Glazing bar", (x+.5+sign*.41, y-.45, z+1.5), (.17, .12, 1), "iron")
            mid = (front+back)/2
            self.box("Bridge deck", (mid, .5, z+2.08), (back-front+2*overhang, 2*half+2*overhang, .26), "iron")
            for side in (-1, 1):
                if not gallery:
                    # Vertical piers interrupt the long window runs on the after wing.
                    for x in range(front+1, back, 3):
                        self.box("Tower rib", (x, .5+side*(half+.08), z+1.04),
                                 (.29, .26, 2.08), "andesite")
                    continue
                y = .5+side*(half+.6)
                self.box("Gallery rim", (mid, y, z+2.12), (back-front+1.54, .24, .13), "bronze")
                self.box("Gallery rail", (mid, y, z+2.87), (back-front+1.54, .1, .11), "iron")
                for x in range(front, back+1, 2):
                    self.box("Stanchion", (x, y, z+2.5), (.11, .11, .79), "bronze")
        # A broad forward pilot house with recessed panes. The corners step back
        # twice into the narrower chart room above it.
        for y in range(-2, 5):
            face = 32.6 + .57*max(0, abs(y-1)-2)
            start = 36 if y in (-1, 0, 1, 2) else 38
            span = start-face
            self.box("Pilot armor", (face+span/2, y, 14.35), (span, 1, .92), "andesite")
            self.box("Pilot parapet", (face-.12, y, 14.61), (.34, 1, .34), "gunmetal")
            self.box("Watch slit", (face+.18, y, 15.14), (.23, .94, .64), "glass")
            if y in (0, 2, 3):
                self.box("Bridge glint", (face+.05, y, 15.14), (.06, .28, .23), "pilot light")
            self.box("Pilot jamb", (face+.08, y-.44, 15.13), (.48, .12, .76), "iron")
            self.box("Pilot roof", (face+span/2-.35, y, 15.72), (span+.7, 1, .46), "iron")
            self.box("Roof trim", (face-.71, y, 15.78), (.14, 1, .12), "bronze")
            if y in (-2, 4):
                self.box("Pilot return", (face+span/2, y, 15.14), (span, .83, .7), "glass")
                for dx in range(1, 5):
                    self.box("Wing post", (face+dx, y, 15.14), (.13, 1, .7), "iron")
        # Shelter the narrow signal bay below the pilot overhang.
        self.box("Signal bay", (32.84, -.04, 11.01), (.42, 1.18, .75), "gunmetal")
        self.box("Signal hood", (32.74, -.04, 11.44), (.72, 1.27, .17), "red")
        for y in (-.43, -.06, .31):
            self.box("Signal lamp", (32.61, y, 11.1), (.08, .19, .16), "pilot light")
        for y in (-1.6, 1.35, 3.5):
            self.spar("Bridge corbel", (35.22, y, 11.87), (32.83, y, 13.98), .49, "andesite")
        for x in (48, 51, 54):
            base = {48:7.36, 51:5.18, 54:5.18}[x]
            self.box("Funnel", (x+.6, .5, (base+12)/2), (1.33, 1.48, 12-base), "iron")
            for z in (10,11.87):
                self.box("Funnel band", (x+.6, .5, z), (1.54, 1.67, .29), "bronze")
            for i in range(8):
                puff("Stack plume", (x+.6+i*.87, .5, 12+i*.94), (1+i*.35, 1+i*.26, 1.32), self.mats["soot"])


def engine_room(ship):
    # Separate uptake banks leave a clear central aisle. The fore and aft outlets
    # rise from independent stepped seats, with a dark opening between four lips.
    for side in (-1, 1):
        y = .5 + side*2.43
        # Lower the far casing to align the cap silhouettes without shortening either shaft.
        seat = 0 if side < 0 else -.74
        for i in range(5):
            x = -13.38 + i*.94
            ship.box("Boiler panel", (x, y, 3.47+seat/2), (.94, 1.8, .94+seat), "pewter")
            ship.box("Boiler panel", (x, y, 4.41+seat), (.94, 1.8, .94), "pewter")
            if i in (1, 3):
                for depth, width, finish in ((.94, .49, "iron"), (1.02, .36, "bearing steel"), (1.08, .28, "iron")):
                    ship.box("Inspection socket", (x, y+side*depth, 3.63+seat/2), (width, .1, width), finish)
                for dx in (-.1, .1):
                    for dz in (-.1, .1):
                        ship.box("Socket fastener", (x+dx, y+side*1.14, 3.63+seat/2+dz),
                                 (.065, .062, .065), "bearing steel")
            if i == 2:
                ship.box("Regulator", (x, y+side*.99, 3.65+seat/2), (.65, .25, .47), "bronze")
                ship.box("Regulator pin", (x, y+side*1.17, 3.65+seat/2), (.18, .16, .18), "drive gold")
                for dx, dz in ((-.19, 0), (.19, 0), (0, .15), (0, -.15)):
                    ship.box("Regulator stud", (x+dx, y+side*1.15, 3.65+seat/2+dz),
                             (.13, .14, .11), "gold")
        shaft_base, shaft_height = 5.26, 1.4
        for i, height in enumerate((5.17, shaft_base+shaft_height)):
            top = height + seat
            x = (-12.91, -11.36)[i] if side < 0 else (-13.23, -11.34)[i]
            # Low square exhaust and narrower raised stack, each with an open rim.
            width = .59 if i else .91
            ship.box("Flue seat", (x, y, 4.96+seat), (1.02, 1.01, .16), "iron")
            if i:
                ship.box("Flue step", (x, y, 5.15+seat), (.77, .75, .22), "pewter")
                body = "pewter" if side < 0 else "stack iron"
                ship.box("Stack", (x, y, top-shaft_height/2), (.54, .54, shaft_height), body)
                for z in (5.34+seat, top-.24):
                    ship.box("Flue belt", (x, y, z), (.63, .63, .091), "iron")
                for dx in (-.22, .22):
                    ship.box("Stack edge", (x+dx, y+side*.27, top-shaft_height/2),
                             (.047, .046, shaft_height), "bearing steel")
            throat = .16 if i else .13
            ship.box("Throat", (x, y, top-throat/2), (width-.08, width-.08, throat), "grate")
            for sign in (-1, 1):
                lip = (width-.1)*sign/2
                ship.box("Stack lip", (x+lip, y, top+.061), (.1, width, .14), "iron")
                ship.box("Stack lip", (x, y+lip, top+.061), (width-.2, .1, .14), "iron")
            if i:
                continue
            wind = random.Random(812 + side)
            for j in range(17):
                drift = .0028*j*j + .23*math.sin(j*1.7+side)
                for sign in (-1, 1):
                    size = (.27 + j*.024)*wind.uniform(.65, 1.27)
                    local = Vector((x-drift+wind.uniform(-.32, .32), y+sign*size*.65,
                                    top+.12+j*.177+wind.uniform(-.11, .11)))
                    puff("Steam", ship.root.matrix_world @ local, (size, size, size*1.37), ship.mats["stack vapor"])


def quarterdeck(ship):
    # Recessed courses follow the narrowing transom. Leave the working edge
    # in front of the cargo clear enough to see between the timber posts.
    for i, half in enumerate((1.42, 2.29, 3.19, 3.79, 4.12)):
        for tier in range(3):
            ship.box("Stern terrace", (-18.87+i*.97, .5, 3.1+tier*.2),
                     (.2, 2*half-tier*.14, .966), "plank", rotation=Euler((0, math.pi/2, 0)))
            if i < 4:
                for side in (-1, 1):
                    ship.box("Terrace return", (-18.63+i*.97, .5+side*(half+.112-tier*.07),
                                                3.1+tier*.2), (.192, .26, .48), "plank",
                             rotation=Euler((0, math.pi/2, 0)))
    # Step the timber back from the outer steel course. The far bank
    # sits lower, so its regulator needs a deeper recess than the near one.
    for side in (-1, 1):
        inset = 3.43 if side < 0 else 3.73
        for i, reach in enumerate((5.12, 5.98, 5.98, 5.98)):
            for tier in range(3):
                inner = inset if tier < 2 else 3.79
                width = reach - tier*.04 - inner
                ship.box("Sill board", (-14+i, .5+side*(inner+width/2), 3.078+tier*.156),
                         (.156, width, .99), "plank", rotation=Euler((0, math.pi/2, 0)))
    # Low stair onto the machinery deck at the forward edge of the stores.
    for tier in range(2):
        ship.box("Locker step", (-14.19, .5, 3.1+tier*.2), (.61, 6.8-tier*.25, .2), "plank")
    for side in (-1, 1):
        # Short returns follow the stair between the two rail runs.
        for j in range(3):
            x = -18.87+j*.97
            y = .5 + side*(1.25, 2.02, 2.94)[j]
            for u in (-.41, .41):
                ship.box("Cargo rail post", (x+u, y, 3.87), (.089, .1, .56), "spruce")
                ship.box("Post cap", (x+u, y, 4.15), (.107, .12, .07), "bronze")
            for z in (3.73, 4.03):
                ship.box("Cargo rail", (x, y, z), (.82, .072, .077), "spruce")
                if j < 2:
                    gap = (.77, .92)[j]
                    ship.box("Cargo return", (x+.485, y+side*gap/2, z), (.105, gap, .077), "spruce")
    # A single framed crate sits behind the near rail.
    ship.box("Cargo", (-17.01, .21, 4.03), (.9, .92, .86), "oak cap")
    for y in (-.19, .61):
        ship.box("Crate stile", (-17.56, y, 4.03), (.06, .08, .85), "brass")
    for z in (3.66, 4.4):
        ship.box("Crate batten", (-17.56, .21, z), (.06, .77, .08), "heartwood")
    for side in (-1, 1):
        ship.box("Cargo strap", (-17.01+side*.49, .21, 4.05), (.091, .98, .90), "heartwood")
        ship.box("Cargo rim", (-17.01, -.266, 4.03+side*.38), (1.07, .074, .074), "heartwood")
    ship.spar("Cargo diagonal", (-17.44, -.273, 3.71), (-16.58, -.273, 4.35), .078, "heartwood")
    # Keep the low tool chest on the far side of the crate. Leave an
    # open strip of deck between its front and the brass locker.
    ship.box("Stowage", (-15.94, 2.34, 3.89), (.95, .91, .58), "plank")
    ship.box("Tool lid", (-15.94, 2.34, 4.22), (.985, .955, .08), "oak cap")
    ship.box("Tool handle", (-15.94, 2.34, 4.3), (.36, .18, .08), "drive gold")
    for dx in (-.38, .38):
        ship.box("Tool strap", (-15.94+dx, 1.878, 3.89), (.072, .061, .58), "bronze")
    ship.box("Spare case", (-16.9, 1.22, 3.88), (.9, .83, .56), "red")
    # The raised brass locker clears the low red case in front of it.
    ship.box("Locker", (-14.97, -.74, 4.105), (.94, 1.08, 1.01), "oak cap")
    ship.box("Locker lid", (-14.97, -.74, 4.67), (1.03, 1.14, .12), "drive gold")
    ship.box("Locker inset", (-14.97, -.74, 4.74), (.77, .88, .055), "gunmetal")
    ship.box("Handle plate", (-14.97, -.74, 4.79), (.48, .32, .08), "brass")
    ship.box("Locker knob", (-14.97, -.74, 4.89), (.235, .205, .147), "drive highlight")
    for dx in (-.35, .35):
        ship.box("Locker strap", (-14.97+dx, -1.29, 4.13), (.107, .06, .98), "drive gold")
    ship.box("Locker clasp", (-14.97, -1.347, 4.55), (.27, .12, .31), "gunmetal")
    ship.box("Locker stud", (-14.97, -1.42, 4.55), (.115, .053, .105), "gold")
    ship.box("Red case", (-15.02, -2.14, 3.93), (.84, .91, .66), "oxblood")
    ship.box("Case lip", (-15.02, -2.14, 4.297), (.87, .94, .074), "copper")
    for dx in (-.39, .39):
        ship.box("Case seam", (-15.02+dx, -2.605, 3.93), (.068, .053, .63), "rim copper")


def finish_saddle(mesh, mats, *, border=False):
    """Index the shared YZ extrusion once, keeping the axial cuts dark."""
    if len(mesh.materials) > 1:
        return
    mesh.materials.append(mats["cut gold"])
    if not border:
        for finish in ("tread gold", "fluted gold", "upper gold"):
            mesh.materials.append(mats[finish])
    for face in mesh.polygons:
        if abs(face.normal.x) > .99:
            face.material_index = 1
        elif not border and abs(face.normal.z) > .99:
            face.material_index = 2
        elif not border and abs(face.center.z) > .5:
            face.material_index = 4 if abs(face.center.z) > .75 else 3


def build_chase_battery(ship):
    """Keep the paired tubes under one stepped hood per station."""
    stations = ((7.16, 1, 4.29), (12.68, .87, 3.29), (18, .5, 3.12), (22.2, .31, 3.09))
    for station, (x, scale, base) in enumerate(stations):
        width = 3.8 if station == 0 else 2.85*scale
        length = 4.58 if station == 0 else 3.1*scale
        ship.box("Pedestal", (x, .5, (base+2.98)/2), (length, width, base-2.98), "plank")
        ship.box("Gun plinth", (x, .5, base+.12), (length+.18, width+.18, .26), "gunmetal")
        for end in (-1, 1):
            ship.box("Foot band", (x+end*(length/2-.19), .5, (base+3)/2),
                     (.14, width+.08, base-2.94), "bronze")
            if station == 0:
                ship.box("Pedestal runner", (x, .5+end*(width/2+.02), 3.83), (length, .14, .17), "spruce")
                ship.box("Pedestal latch", (x, .5+end*(width/2+.13), 3.65), (.38, .18, .33), "gold")
        mount = group("Chase turret", ship.root, (x, .5, base+.25))
        mount.scale = (scale,)*3
        ship.box("Deck gun", (0, 0, .52), (2.15, 1.86, 1.04), "iron", mount)
        ship.box("Sighting hood", (-.18, 0, 1.09), (1.77, 1.67, .15), "gunmetal", mount)
        facing = "gold" if station < 2 else "bearing steel"
        for dx in (.28, .88):
            ship.box("Gun strap", (dx, 0, .55), (.35, 1.99, 1.13), facing, mount,
                     Euler((0, -.15, 0)))
        if station == 0:
            for side in (-1, 1):
                ship.box("Pedestal corner", (x-length/2+.08, .5+side*width/2, 3.67),
                         (.19, .17, 1.27), "saddle")
                ship.box("Pedestal pin", (x-length/2-.05, .5+side*width/2, 3.91),
                         (.12, .13, .19), "gold")
            for z in (3.34, 3.88):
                ship.box("Pedestal step", (x-length/2-.04, .5, z), (.12, width-.19, .11), "spruce")
        cradle = group("Chase elevation", mount, (-.47, 0, .51))
        cradle.rotation_euler.y = -.18
        for side in (-1, 1):
            ship.box("Trunnion nut", (-.47, side*.96, .51), (.34, .19, .39), "brass", mount)
            ship.box("Breech catch", (-1.1, side*.38, .53), (.16, .28, .45), "bronze", mount)
            ship.box("Chase gun", (1.85, side*.185, 0), (.235, .235, 3.82),
                     "pewter" if station else "gunmetal", cradle,
                     Euler((0, math.pi/2, 0)))
    # The exposed foredeck catches a narrow stripe of sunlight between the mounts.
    for x in range(11, 24):
        width = sky_half_width(x)
        for side in (-1, 1):
            for lane in range(2):
                y = .5 + side*(width-.43-lane*.52)
                ship.box("Foredeck board", (x+.5, y, 3.024), (.992, .5, .064), "heartwood")
    for x in (10.15, 15.4, 20.25):
        ship.box("Magazine hatch", (x, .5, 3.09), (1.03, 1.31, .19), "plank")


def build_stern_controls(ship):
    # Fixed skeg ahead of the hinged leaf. The stepped knees belong to the hull.
    ship.box("Rudder stock", (-16.03, 0, -3.87), (.41, .61, 4.18), "rim iron")
    for i in range(4):
        height = 3.51-.62*i
        ship.box("Skeg", (-15.56+.47*i, 0, -2.38-height/2), (.48, .47, height), "skeg")
    for z in (-3.27, -4.59, -5.72):
        ship.box("Stock band", (-16.03, 0, z), (.45, .69, .16), "bearing steel")
    leaf = group("Steering leaf", ship.root, (-16.32, 0, -4.63))
    for i in range(5):
        ship.box("Rudder plank", (-.18-i*.354, 0, 0), (.348, .38, 3.08), "oak cap", leaf)
    for x in (-1.76, -.03):
        ship.box("Rudder stile", (x, 0, 0), (.067, .43, 3.12), "iron", leaf)
    for z in (-1.19, 0, 1.19):
        ship.box("Hinge", (-.78, 0, z), (2.02, .48, .126), "bronze", leaf)
        ship.box("Pintle", (0, 0, z), (.29, .56, .45), "gunmetal", leaf)
    ship.box("Steering link", (-17.11, 0, -2.52), (.41, .42, 1.55), "iron")
    # A single canted booster carries the dark throat under a ribbed barrel.
    mount = group("Ventral booster", ship.root, (-11.25, -1.27, -3.49))
    mount.rotation_euler.y = .56
    ship.box("Thrust saddle", (-11.25, -1.27, -3.02), (1.62, 1.72, 1.54), "bronze")
    for name, z, radius, length, finish in (
        ("Booster collar", -.42, .96, .41, "bronze"),
        ("Booster jacket", -1.36, .78, 1.58, "iron"),
        ("Booster band", -.98, .93, .15, "gunmetal"),
        ("Throat band", -2.09, .88, .15, "rim iron"),
        ("Throat", -2.45, .61, .62, "iron"),
        ("Exhaust lip", -2.71, .69, .15, "rim iron"),
        ("Exhaust recess", -2.8, .52, .04, "grate"),
    ):
        part = ship.axle(name, 0, 0, z, radius, length, finish, mount, outline=CHAMFERED)
        part.rotation_euler.y = math.pi/2
    for i in range(8):
        angle = i*math.pi/4
        ship.box("Thrust rib", (.798*math.cos(angle), .798*math.sin(angle), -1.34),
                 (.158, .25, 1.45), "pewter", mount, Euler((0, 0, angle)))


def build_skyship(ship):
    # Trim the bow down around the trunnion while keeping the weapon on target.
    pivot = Vector((MOUNT_X, 0, PIVOT_Z))
    ship.root.matrix_world = Matrix.Translation(pivot) @ Matrix.Rotation(.042, 4, "Y") @ Matrix.Translation(-pivot)
    ship.hull(False)
    engine_room(ship)
    quarterdeck(ship)
    # Leave five open bays between six bright stiles over a recessed dark back.
    ship.box("Intake", (-20.16, .5, 1.68), (.56, 2.86, .84), "iron")
    for z in (1.31, 2.05):
        ship.box("Vent lip", (-20.48, .5, z), (.20, 2.86, .15), "pewter")
    for i in range(6):
        ship.box("Vent stile", (-20.5, -.85+i*.54, 1.68), (.19, .16, .64), "pewter")
    for i in range(5):
        ship.box("Intake slot", (-20.47, -.58+i*.54, 1.68), (.08, .38, .62), "grate")
    for i in range(4):
        height = 1.26-.32*i
        ship.box("Stem keel", (22.5+i, .5, 2-height/2), (1, 3-.7*i, height), "iron")
    # A half-block shoulder under each rail narrows into the single-block stem.
    for side in (-1, 1):
        for i, width in enumerate((.82, .61, .41, .21)):
            ship.box("Stem cheek", (25.25+i*.5, .5+side*(.49+width/2), 2.75+i*.078),
                     (.51, width, .57), "iron")
        for z in (3.34, 3.78):
            ship.spar("Stem rail", (24.9, .5+side*1.27, z), (27.44, .5+side*.1, z), .095, "spruce")
    for i, width in enumerate((1.78, 1.42, 1.07, .74, .4)):
        ship.box("Stem course", (25.72+i*.43, .5, 3.14+i*.097), (.45, width, .31), "plank")
    ship.box("Stem cap", (27.42, .5, 3.72), (.27, .37, .19), "brass")
    # Low side brackets project past the cutback, independently of the end rail.
    for side in (-1, 1):
        y = .5 + side*1.62
        ship.box("Bow shoe", (19.4, y, -.74), (1.28, 1.33, 2.95), "iron")
        ship.spar("Bow knee", (19.4, y, -2.07), (20.08, y, -3.46), .48, "iron")
        ship.box("Bow bracket", (20.61, y, -3.46), (2.44, 1.18, .67), "iron")
        ship.box("Jaw plate", (21.83, y, -3.46), (1.32, 1.54, .36), "bronze")
        ship.box("Bow end", (21.83, y, -3.46), (1.1, 1.46, .84), "gold")
        ship.box("Jaw facing", (21.83, y+side*.74, -3.46), (.69, .12, .46), "bronze")
        ship.box("Jaw rivet", (21.83, y+side*.81, -3.46), (.24, .08, .24), "brass")
        ship.box("Bow port", (16.51, .5+side*4.54, 2.48), (.49, .14, .49), "gold")
        ship.box("Bow plug", (16.51, .5+side*4.63, 2.48), (.29, .085, .29), "iron")
        # Recess the service line behind the double red manifold.
        for x in (9.5, 12.5):
            y = .5 + side*5.03
            ship.box("Keel rib", (x, y-side*.22, -.5), (.3, .71, 1.4), "iron")
            ship.box("Pipe", (x, y, -.84), (3, .3, .28), "copper")
            ship.box("Pipe boss", (x, y, -.84), (.39, .44, .5), "brass")
    # The transverse arm projects over the far corner of the transom.
    ship.box("Post socket", (-19.65, 1.28, 3.16), (.57, .68, .32), "iron")
    ship.box("Stern post", (-19.65, 1.28, 3.69), (.37, .39, .89), "copper")
    ship.box("Post band", (-19.65, 1.28, 3.69), (.395, .41, .08), "red")
    ship.box("Cleat elbow", (-19.65, 1.62, 4.16), (.36, 1.11, .32), "copper")
    ship.box("Cleat", (-19.65, 2.91, 4.16), (.61, 1.57, .51), "belt")
    for y in (2.18, 3.64):
        ship.box("Cleat strap", (-19.65, y, 4.16), (.65, .107, .55), "bronze")
    for side in (-1, 1):
        ship.box("Bow horn", (25.37, .5+side*1.03, 3.43), (.25, .26, 1.23), "iron")
        ship.box("Horn band", (25.37, .5+side*1.03, 3.76), (.31, .32, .14), "bronze")
        ship.box("Horn cleat", (25.37, .5+side*1.03, 4.01), (.83, .36, .215), "brass")
        ship.box("Drum hanger", (-6.7, .5+side*2.1, -3.49), (.66, 1.54, 1.44), "bronze")
    build_stern_controls(ship)
    for side in (-1, 1):
        face = .5 + side * 5.26
        ship.box("Inspection rim", (-16.21, face-side*.31, 1.86), (.33, .14, .33), "brass")
        ship.box("Inspection plug", (-16.21, face-side*.23, 1.86), (.19, .05, .19), "grate")
        # Set the aft service bank into the second iron course below the three deck boards.
        for start, drop in ((-12.77, .91), (8.61, .51), (11.44, .51)):
            aft = start < 0
            span = 2 if aft else 1.35
            radius = sky_half_width(math.floor(start)) + .5
            face = .5 + side * (radius + .76)
            for dz in (-.105, .105):
                ship.box("Port return", (start+span/2, face, .91-drop+dz), (span+.24, .21, .145), "red")
            for dx in (.27, .45, span-.46, span-.28):
                ship.box("Return ferrule", (start+dx, face, .91-drop), (.09, .31, .39), "copper")
            for x in (start, start+span):
                ship.box("Drop", (x, face, 1.42-drop), (.24, .24, 1.14), "red")
                ship.box("Union", (x, face, .91-drop), (.38, .39, .38), "bronze")
                y = .5 + side * (radius + .2)
                if aft:
                    ship.box("Valve stem", (x, face-.14*side, 1.32), (.26, .33, .42), "brass")
                    ship.box("Valve shoe", (x, y, 1.78), (.84, .79, .83), "plank")
                    ship.box("Valve boss", (x, face, .95), (.52, .48, .54), "bronze")
                    ship.box("Valve collar", (x, face+side*.25, .95), (.43, .14, .42), "bearing steel")
                    for dx in (-.27, .27):
                        ship.box("Valve ear", (x+dx, face, .95), (.13, .52, .36), "brass")
                    ship.box("Port", (x, y+side*.42, 1.78), (.65, .19, .63), "bronze")
                    ship.box("Port inset", (x, y+side*.54, 1.78), (.45, .13, .45), "iron")
                    ship.box("Valve pin", (x, y+side*.63, 1.78), (.12, .11, .12), "brass")
                else:
                    ship.box("Port coupling", (x, face-side*.08, 2.08-drop),
                             (.39, .38, .47), "brass")
                    ship.box("Gallery", (x, y, 2.5-drop), (1.1, .73, .99), "dark oak")
                    ship.box("Port", (x, y + side * .42, 2.56-drop), (.88, .18, .78), "brass")
                    ship.box("Port inset", (x, y + side * .56, 2.56-drop), (.64, .18, .57), "gunmetal")
                    ship.box("Valve pin", (x, y + side * .69, 2.56-drop), (.17, .14, .17), "gold")
        # S20. Hang the auxiliary canister below the chine. Only the small
        # aft lens and telltale are lit. The pale blue insert stays passive.
        drum_y = .5 + side*2.1
        drum_z = -4.93
        ship.axle("Trim engine", -6.2, drum_y, drum_z, .82, 5.42, "iron", outline=BREECH)
        ship.axle("Trim end", -8.94, drum_y, drum_z, .7, .15, "gunmetal", outline=BREECH)
        ship.axle("Trim socket", -9.06, drum_y, drum_z, .41, .12, "iron")
        ship.axle("Trim plug", -9.15, drum_y, drum_z, .17, .09, "ember")
        for x in (-7.55, -5.62, -3.7):
            ship.box("Drum hanger", (x, drum_y, -3.71), (.36, .68, 1.43), "iron")
            ship.axle("Drum clamp", x, drum_y, drum_z, .94, .31, "brass", outline=BREECH)
            ship.box("Clamp shoe", (x, drum_y + side*.924, drum_z), (.34, .13, .74), "iron")
            ship.box("Clamp catch", (x, drum_y + side*1.02, drum_z-.09), (.22, .105, .36), "saddle")
        for x, width in ((-6.585, 1.62), (-4.66, 1.61)):
            ship.box("Trim insert", (x, drum_y + side*.795, drum_z - .22),
                     (width, .15, .44), "enamel")
            ship.box("Trim strip", (x, drum_y + side*.87, drum_z + .16),
                     (width, .16, .23), "saddle")
            for z in (-.48, .34):
                ship.box("Drum edging", (x, drum_y + side*.846, drum_z + z),
                         (width, .125, .107), "bronze")
        ship.box("Drum return", (-8.17, drum_y+side*.813, drum_z-.1), (.89, .107, .63), "bearing steel")
        ship.box("Trim telltale", (-8.01, drum_y + side*.44, drum_z - .8), (.17, .21, .19), "ember")
        # The short, pale return under the first bay is shaded by the iron casing.
        ship.box("Trim diffuser", (-6.585, drum_y + side*.49, drum_z-.8),
                 (1.59, .28, .233), "trim light")
        for x in (-7.08, -6.55, -6.02):
            ship.box("Diffuser rib", (x, drum_y + side*.49, drum_z-.82),
                     (.074, .309, .26), "brass")
        # Neighboring centers are the sum of pitch radii apart. Offset the idler
        # by half a tooth so it meets the gaps on both neighboring wheels.
        for x, teeth, phase in ((-3.85, 20, 0), (-.25, 16, math.pi / 16), (2.35, 10, 0)):
            ship.box("Wheel spindle", (x, .5+side*7.61, .6), (.29, .62, .29), "bearing steel")
            ship.wheel(x, .5 + side * 7.96, .6, teeth * .1, teeth, phase)
        # Tie the large wheel to the pod, with the brace outside the gear faces.
        y = .5 + side * 12.1
        # Carry the pod's weight under the 2.10-block gear tip radius.
        ship.box("Outrigger foot", (-3.85, .5 + side*7.35, -2.43), (.85, 3.38, .52), "iron")
        ship.box("Outrigger knee", (-3.85, .5 + side*8.88, -1.64), (.85, .61, 1.67), "iron")
        ship.box("Outrigger", (-3.85, .5 + side*9.71, -.22), (1.22, 3.06, 1.69), "iron")
        ship.box("Drive coupling", (-3.85, .5 + side*9.48, .6), (.48, 3.45, .48), "iron")
        ship.box("Outrigger cap", (-3.85, .5+side*9.63, .75), (1.07, 2.76, .43), "gunmetal")
        for dx in (-.36, 0, .36):
            ship.box("Outrigger rib", (-3.85+dx, .5+side*9.65, 1.024), (.245, 2.72, .109), "bearing steel")
        ship.box("Drive flange", (-3.85, .5+side*8.6, .12), (1.43, .29, 1.91), "rim iron")
        ship.box("Bevel gearbox", (-3.85, .5+side*10.59, -.19), (1.29, 1.29, 1.86), "gunmetal")
        for z in (.58, -.82):
            ship.box("Gearbox band", (-3.85, .5+side*10.59, z), (1.38, 1.39, .13), "bronze")
        ship.spar("Strut", (-3.85, .5 + side * 8.75, -.1), (-2.42, y, -.08), .5, "brass")
        # The drive shaft enters the top of the gearbox. Its output sits below the belt.
        pod = Ship("Drive pod", ship.mats)
        pod.root.parent = ship.root
        pod.root.location = (-4.14, 0, -.03)
        pod.root.rotation_euler.y = -.027
        # A continuous stepped shroud carries the inspection plug. Keep the
        # shoulders wide enough to see the two risers beside the top flat.
        pod.axle("Turbine", 0, y, 0, 1.62, 5.6, "pod copper", outline=BREECH)
        center = -.38
        saddle = pod.axle("Saddle", center, y, 0, 2.03, 2.32, "drive gold", outline=SADDLE)
        finish_saddle(saddle.data, ship.mats)
        # A four-piece bezel leaves the square key below the gold rim.
        pod.box("Engine plate", (center, y + side*2.08, .2), (1.16, .16, 1.24), "bronze")
        for sign in (-1, 1):
            pod.box("Service rail", (center + sign*.456, y + side*2.25, .2),
                    (.154, .20, 1.115), "drive gold")
            pod.box("Service lintel", (center, y + side*2.25, .2 + sign*.48),
                    (.76, .20, .155), "drive gold")
        pod.box("Plug", (center, y + side*2.19, .2), (.762, .08, .806), "iron")
        pod.box("Service stud", (center, y + side*2.25, .2), (.15, .06, .21), "bronze")
        for sign in (-1, 1):
            pod.box("Plate border", (center+sign*.582, y+side*2.152, .2), (.061, .064, 1.26), "brass")
            pod.box("Plate sill", (center, y+side*2.152, .2+sign*.615), (1.12, .064, .064), "brass")
        for lip in (-1.45, .69):
            border = pod.axle("Saddle edge", lip, y, 0, 2.055, .09, "drive highlight", outline=SADDLE)
            finish_saddle(border.data, ship.mats, border=True)
        # Broken dark tool marks along the crown of the folded strap.
        for step in range(4):
            pod.box("Saddle nick", (center - .17 + step*.08, y + .19 - step*.13, 2.034),
                    (.1, .12, .012), "bronze")
        for sign in (-1, 1):
            for rise, reach in ((2.03, .56), (1.5225, .8), (1.015, 1)):
                pod.box("Tread lip", (center, y + sign*(reach*2.03 - .045), rise),
                        (2.10, .09, .064), "drive highlight")
        for dx in (-2.2, 1.74):
            pod.box("Service hatch", (dx, y + side*1.66, 0), (1.05, .14, 1.29), "pod copper")
            pod.box("Hatch lock", (dx, y + side*1.77, 0), (.41, .14, .46), "bronze")
            pod.box("Lock bolt", (dx, y + side*1.87, 0), (.19, .12, .23), "saddle")
            for corner in (-1, 1):
                pod.box("Hatch rivet", (dx + .38*corner, y + side*1.47, .905),
                        (.109, .13, .127), "saddle")
            pod.box("Hatch vent", (dx, y, 1.63), (.75, .85, .07), "iron")
        for sign in (-1, 1):
            pod.axle("Case rim", sign*2.75, y, 0, 1.66, .14, "pod copper", outline=BREECH)
        # Steel shoulders step down to the two shafts, clear of both blade planes.
        for station, radius, length, finish in (
                (-3.45, 1.34, 1.36, "iron"), (-4.36, 1.04, .48, "rim iron"),
                (-5.1, .87, 1.04, "iron"), (-5.76, .55, .3, "bronze"),
                (3.14, 1.51, .72, "rim iron"), (3.74, 1.35, .52, "bearing steel"),
                (4.245, .76, .49, "bronze")):
            pod.axle("Bearing drum", station, y, 0, radius, length, finish, outline=BREECH)
        for dx, radius in ((-4, 1.4), (-3.52, 1.38), (-3.2, 1.39), (-5.49, .94), (3.4, 1.56), (3.88, 1.4)):
            pod.axle("Bearing lip", dx, y, 0, radius, .12, "bearing steel", outline=BREECH)
        # The four exposed forward tips cover roughly half a revolution.
        for rotor_x, count, phase in ((-6.39, 4, .772), (4.97, 6, 1.21)):
            rotor = group("Propeller", pod.root, (rotor_x, y, 0))
            pod.axle("Rotor boss", 0, 0, 0, .61, .96, "iron", rotor)
            pod.axle("Shaft key", math.copysign(.51, rotor_x), 0, 0, .24, .14, "bronze", rotor)
            for i in range(count):
                a = i * math.tau / count + phase
                for start, end, width in ((.44, .88, .4), (.88, 1.1, .68), (1.1, 1.34, .86),
                                          (1.34, 2.94, 1.04), (2.94, 3.22, .92),
                                          (3.22, 3.46, .73), (3.46, 3.61, .51)):
                    distance = (start + end) / 2
                    # Pale steel on the narrow axial return catches the rim light.
                    for x, depth, finish in ((-.04, .15, "paddle"), (.075, .08, "edge steel")):
                        pod.box("Blade", (x, distance * math.cos(a), distance * math.sin(a)),
                                (depth, end-start, width), finish, rotor, Euler((a, 0, 0)))
    build_chase_battery(ship)
    for x, length in ((0, 2.96), (2.74, 2.5)):
        ship.box("Deck fascia", (x, -7.08, 3.04), (length, .3, .32), "plank")
        ship.box("Deck beading", (x, -7.18, 3.23), (length, .15, .11), "brass")
    # S22. The two feed necks pass above the gears before dropping outboard of the teeth.
    for x in (-2.62, .7):
        ship.box("Header seat", (x, -6.12, 3.57), (.81, .64, .74), "iron")
        ship.box("Steam fitting", (x, -6.7, 3.68), (.46, 1.08, .46), "gold")
        ship.box("Steam elbow", (x, -7.2, 3.21), (.38, .39, 1.39), "red")
        ship.box("Pipe cuff", (x, -7.2, 2.87), (.52, .54, .5), "bronze")
        ship.box("Valve riser", (x, -7.2, 3.87), (.26, .27, .55), "gold")
        ship.box("Header valve", (x, -7.2, 4.09), (.54, .43, .4), "brass")
        ship.box("Valve handle", (x, -7.2, 4.36), (.68, .25, .14), "gold")
        ship.box("Union port", (x, -7.44, 4.09), (.23, .09, .23), "iron")
        ship.box("Valve collar", (x, -7.2, 3.59), (.47, .5, .16), "bronze")
        ship.box("Valve spindle", (x, -7.51, 4.09), (.13, .1, .13), "gold")
        ship.box("Bypass drop", (x, -7.33, 3.78), (.16, .17, .59), "gold")
    ship.box("Header bypass", (-.96, -7.33, 3.54), (3.36, .16, .17), "gold")
    for x in (-1.9, -.02):
        ship.box("Bypass saddle", (x, -7.31, 3.29), (.17, .19, .7), "bronze")
        ship.box("Saddle bolt", (x, -7.44, 3.52), (.13, .1, .13), "iron")
    ship.box("Steam header", (-.96, -7.2, 2.87), (3.32, .42, .42), "red")
    ship.box("Header highlight", (-.96, -7.39, 3.02), (3.2, .075, .085), "copper")
    for x in (-2.19, .27):
        ship.box("Union band", (x, -7.2, 2.87), (.14, .5, .5), "gold")
    build_mount_shoulders(ship)
    build_cradle(ship)
    return build_accelerator(ship)


def build_mount_shoulders(ship):
    """Fit the service platform directly to the fifteen-block waist."""
    for side in (-1, 1):
        edge = .5 + side*6.5
        # The toe board and iron shoes tie the outer rail to the deck.
        ship.box("Walkway board", (-6.94, edge+side*.85, 3.264), (.14, .15, 6.08),
                 "plank", rotation=Euler((0, math.pi/2, 0)))
        for x in (-9.93, -7.94, -5.94, -3.95):
            ship.box("Walkway shoe", (x, edge+side*.85, 3.29), (.23, .25, .2), "iron")
        # Small square inspection port on the exposed flank between valve and gear.
        for offset, width, finish in ((1.05, .49, "bearing steel"), (1.12, .32, "grate")):
            ship.box("Waist socket", (-8.57, edge+side*offset, 1.89), (width, .09, width), finish)
        ship.box("Catwalk", (-5.6, edge-side*.75, 3.085), (8.8, 3.5, .17), "dark oak")
        for i in range(9):
            ship.box("Catwalk tread", (-9.51+i*.977, edge-side*.75, 3.197), (.969, 3.44, .054), "plank")
        outside = edge+side*.85
        # Leave the pipes clear beyond the last stanchion.
        for z in (3.39, 3.85):
            ship.box("Walkway return", (-9.93, edge-side*.05, z), (.10, 1.80, .11), "gunmetal")
            ship.box("Walkway rail", (-6.94, outside, z), (5.98, .105, .095), "gunmetal")
        ship.box("Return post", (-9.93, edge-side*.95, 3.57), (.15, .15, 1.08), "brass")
        for x in (-9.93, -7.94, -5.94, -3.95):
            ship.box("Walkway brass", (x, outside, 3.64), (.105, .18, .99), "brass")
            ship.box("Walkway cap", (x, outside, 4.17), (.17, .215, .074), "brass")


def cheek_plate(ship, bed, sign):
    """Solid triangular gusset with a continuous sloping edge and a recessed panel."""
    # X and Z are local to the cradle. The bottom edge seats on the square foot.
    outline = ((.76, 2.59), (2.63, 2.59), (.76, 4.66))
    inset = ((.91, 2.74), (2.32, 2.74), (.91, 4.25))
    vertices = [(sign*x, y, z) for profile, y in (
        (outline, -2.62), (outline, -3.42), (inset, -3.42), (inset, -3.32)
    ) for x, z in profile]
    faces = [(2, 1, 0)]
    for start in (0, 3, 6):
        for i in range(3):
            a, b = start+i, start+(i+1) % 3
            faces.append((a, b, b+3, a+3))
    faces.append((9, 10, 11))
    if sign < 0:
        faces = [tuple(reversed(face)) for face in faces]
    mesh = bpy.data.meshes.new("Cheek plate")
    mesh.from_pydata(vertices, [], faces)
    for key in ("gunmetal", "iron", "pewter"):
        mesh.materials.append(ship.mats[key])
    uv = mesh.uv_layers.new().data
    for face in mesh.polygons:
        face.material_index = 2 if face.index == 10 else 1 if 7 <= face.index <= 9 else 0
        for loop, index in zip(face.loop_indices, face.vertices):
            x, y, z = vertices[index]
            u = (abs(x)-.76)/1.87
            v = (z-2.59)/2.33
            depth = (y+3.42)/.8
            if abs(face.normal.y) < .5:
                if abs(face.normal.x) > .99:
                    u = depth
                else:
                    v = depth
            uv[loop].uv = (u, v)
    obj = bpy.data.objects.new("Diagonal cheek", mesh)
    bpy.context.collection.objects.link(obj)
    obj.parent = bed


def build_cradle(ship):
    # Author the plinth relative to the deck datum. Keep the pivot coaxial with the gun.
    bed = group("Accelerator cradle", ship.root, (MOUNT_X, 0, 3))
    bed.scale.z = (PIVOT_Z - 3) / (8.45 - 3)

    def block(name, center, size, finish):
        x, y, z = center
        ship.box(name, (x+4, y, z-3), size, finish, bed)

    block("Bed bolster", (-4, 0, 4.29), (7.46, 6.22, .16), "iron")
    for i in range(8):
        x = -7.36 + .96*i
        for j in range(7):
            block("Bed paving", (x, (j-3)*.94, 4.48), (.955, .935, .24), "gunmetal")
        block("Bed skirt", (x, -3.23, 4.09), (.95, .32, .58), "oxblood")
        block("Plinth nosing", (-7.73, (i-3.5)*.82, 4.09), (.26, .81, .58),
              "oxblood" if i % 3 else "gunmetal")
    for x in (-7.39, -6.43, -5.47):
        for y in (-2.74, 2.74):
            block("Bed corner", (x, y, 4.82), (.94, .83, .46), "oxblood")
            block("Corner shoe", (x, y, 5.08), (.96, .86, .12), "gunmetal")
    # Stagger the iron seat above the projecting red blocks around the rear corners.
    for i, x in enumerate((-7.53, -6.62, -5.71)):
        y = -3.16-i*.39
        block("Plinth step", (x, y, 4.12), (.9, 1.14, .54), "red")
        block("Plinth cap", (x, y, 4.47), (.94, 1.19, .16), "pewter")
        block("Cap shadow", (x, y, 4.565), (.91, .98, .055), "iron")
        block("Skirt key", (x, y-.585, 4.12), (.075, .047, .47), "copper")
    for y in (-1.58, 1.58):
        block("Recoil runner", (-5.61, y, 4.86), (4.17, .54, .52), "gunmetal")
        block("Runner lip", (-5.61, y, 5.15), (4.21, .57, .09), "bronze")
    for x in (-4.64, -3.36):
        block("Feed", (x, -2.8, 5.5), (.25, .26, 3.66), "iron")
    for y in (-2.54, 2.54):
        for x in (-5.2, -2.8):
            ship.spar("Brace", (x+4, y, 1), (0, y, 4.91), .39, "andesite", bed)
        block("Pivot shaft", (-4, y*.79, 8.45), (.64, 1.65, .64), "iron")
        block("Bearing", (-4, y, 8.45), (1.4, .55, 1.4), "brass")
        block("Bearing cap", (-4, 1.12 * y, 8.45), (.91, .21, .91), "iron")
    block("Feed housing", (-4, -2.94, 5.86), (1.6, .33, 3.96), "iron")
    for dx in (-.69, .69):
        block("Feed runner", (-4 + dx, -3.15, 6.11), (.2, .18, 3.53), "bronze")
    # Two dark instrument wells share a narrow divider under the bearing.
    block("Gauge back", (-4, -3.2, 6.14), (1.26, .22, 3.42), "iron")
    block("Gauge divider", (-4, -3.41, 6.14), (.17, .25, 3.42), "bronze")
    block("Gauge lintel", (-4, -3.41, 7.75), (1.6, .26, .23), "bronze")
    for y in (-2.23, 2.23):
        for x in (-7, -6.03, -5.06):
            block("Slide keeper", (x, y, 5.05), (.92, .61, .88), "gunmetal")
    for x in (-4.33, -3.67):
        block("Pressure gauge", (x, -3.33, 6.09), (.17, .06, 2.78), "gunmetal")
        for i in range(10):
            block("Instrument tick", (x, -3.37, 4.89+i*.26),
                  (.19 if i % 3 else .26, .05, .11), "gauge")
    # Chunky base blocks terminate in a broad diagonal cut, with a second inset face.
    for sign in (-1, 1):
        x = -4 + sign*1.7
        block("Cheek foot", (x, -2.91, 5.07), (1.76, .74, 1.04), "gunmetal")
        block("Cheek inset", (x, -3.31, 5.05), (1.57, .18, .81), "bronze")
        block("Cheek enamel", (x, -3.41, 5.05), (1.33, .06, .52), "red")
        block("Cheek piping", (x, -3.46, 5.28), (1.29, .075, .09), "gold")
        cheek_plate(ship, bed, sign)
        block("Cheek end", (-4+sign*2.46, -3.09, 5.09), (.42, .76, 1), "gunmetal")
        block("Instrument border", (-4+sign*.84, -3.39, 6.14), (.24, .3, 3.41), "bronze")
    for i in range(5):
        block("Bed tie", (-7.56+i*1.76, -3.429, 4.14), (.16, .09, .52), "bronze")
    block("Bed shadow", (-4, -3.48, 3.79), (7.56, .21, .16), "iron")
    block("Bed flashing", (-4, -3.45, 4.42), (7.62, .42, .16), "pewter")
    for x in (-6.7, -4, -1.3):
        block("Bed foot", (x, -3.26, 3.48), (1.62, .57, .83), "oxblood")
        block("Foot key", (x, -3.58, 3.48), (1.32, .12, .49), "bronze")
    block("Bed trim", (-4, -3.16, 3.62), (7.19, .42, .66), "oxblood")
    block("Bearing block", (-4, -3.19, 8.45), (1.52, .38, 1.26), "iron")
    block("Bearing pin", (-4, -3.46, 8.45), (1.18, .25, 1.13), "bronze")
    block("Pin recess", (-4, -3.61, 8.45), (.88, .09, .87), "iron")
    block("Pin head", (-4, -3.69, 8.45), (.54, .12, .56), "gold")
    block("Key slot", (-4, -3.76, 8.45), (.12, .05, .31), "bronze")
    block("Foundation", (-4, 0, 3.64), (7.25, 6.2, 1.28), "iron")
    for y in (-1.86, 1.86):
        block("Recoil slide", (-4, y, 6), (2.54, 1, 4), "iron")
        for dx in (-.78, .78):
            block("Guide", (-4 + dx, y * 1.3, 6), (.23, .24, 4.2), "brass")


def build_crown(ship, receiver):
    """S45. Both bends and all four saddles share the receiver's longitudinal scale."""
    crown = group("Crown plumbing", receiver)
    stations = (-2.32, -1.27, -.26, .74)
    ship.box("Crown sill", (-.82, 0, 2.12), (3.86, 1.84, .32), "gunmetal", crown)
    for side in (-1, 1):
        y = side * .54
        ship.box("Crown return", (-1.18, y, 2.95), (4.72, .143, .143), "red", crown)
        for start, end in ((-3.52, -3.95), (1.16, 1.54)):
            ship.spar("Crown bend", (start, y, 2.95), (end, y, 2.48), .145, "red", crown)
            ship.box("Crown elbow", (end, y, 2.14), (.145, .145, .82), "red", crown)
        ship.box("Crown ledge", (-.82, side*.91, 2.24), (3.9, .14, .11), "pewter", crown)
        ship.box("Sight rail", (-.86, y, 2.795), (3.62, .26, .255), "bronze", crown)
        for i, (a, b) in enumerate(zip(stations, stations[1:])):
            ship.box("Sight inset", ((a+b)/2, side*.68, 2.856), (b-a-.32, .055, .094),
                     "sight amber" if i == 1 else "sight glass", crown)
        ship.box("Rail underlay", (-.8, y, 2.52), (3.35, .25, .17), "rim iron", crown)
        for x in stations:
            ship.box("Crown clamp", (x, side*.76, 2.69), (.238, .18, .86), "oxide", crown)
            ship.box("Crown ferrule", (x+.064, side*.86, 2.74), (.083, .07, .67), "brass", crown)
            ship.box("Clamp pin", (x-.043, side*.87, 2.42), (.091, .06, .091), "bronze", crown)
        # Narrow shelves above the shoulder filament fill the recess below the sill.
        for x, length in ((-3.37, 1.27), (-.11, 3.43)):
            ship.box("Shoulder plinth", (x, side*.87, 1.86), (length, .63, .31), "gunmetal", crown)
            ship.box("Shoulder facing", (x, side*1.17, 1.77), (length, .11, .34), "rim iron", crown)
            ship.box("Rail lip", (x, side*1.52, 1.18), (length, .14, .145), "gunmetal", crown)
    for x in stations:
        ship.box("Clamp bridge", (x, 0, 3.06), (.255, 1.68, .14), "oxide", crown)
        ship.box("Crown seat", (x, 0, 2.45), (.25, 1.36, .47), "gunmetal", crown)


def build_accelerator(ship):
    gun = group("Linear accelerator", ship.root, (MOUNT_X, 0, PIVOT_Z))
    receiver = group("Receiver", gun)
    receiver.scale.x = 1.15
    front = FIELD_START / receiver.scale.x
    build_crown(ship, receiver)
    barrel = group("Field bays", gun, (FIELD_START, 0, 0))
    span = FIELD_BAYS * FIELD_PITCH
    # The long guide ends under the third stepped ring, just ahead of the pivot.
    length = front + 4.5
    mid = (front - 4.5) / 2
    ship.axle("Breech", mid, 0, 0, 1.84, length, "iron", receiver, outline=CHAMFERED)
    ship.axle("Tube", span/2, 0, 0, 1.4, span, "iron", barrel, outline=CHAMFERED)
    for side in (-1, 1):
        ship.box("Breech rail", (mid, side*1.8, .24), (length, .34, .95), "gunmetal", receiver)
        for x, width in ((-3.385, 1.72), ((front-2.27)/2, front+1.76)):
            ship.box("Rail filament", (x, side*2.05, .40), (width, .08, .085), "guide", receiver)
            for z in (-.21, .74):
                ship.box("Receiver lip", (x, side*1.93, z), (width, .18, .1), "gunmetal", receiver)
        for x, width in ((-1.34, 1.24), (.54, 2.03)):
            ship.box("Channel plate", (x, side*1.84, .92), (width, .22, .4), "pewter", receiver)
        for x, finish in ((-3.87, "brass"), (-1.28, "red")):
            ship.box("Rail clamp", (x, side*2.08, .3), (.14, .18, .84), finish, receiver)
            ship.spar("Clamp return", (x, side*2.08, .7), (x, side*1.87, .94), .14, finish, receiver)
        for x in (-4.52, -2.27, front):
            ship.box("Breech band", (x, side*1.99, .2), (.52, .33, 1.07), "gunmetal", receiver)
    for x in (-4.5, -2.27, front):
        ship.axle("Field winding", x, 0, 0, 2.03, .67 if x == front else .81, "breech gold", receiver, outline=BREECH)
        ship.axle("Insulator", x+(.34 if x == front else .41), 0, 0, 1.95, .19, "copper", receiver, outline=BREECH)
        for i in range(4):
            a = i * math.pi / 2
            ship.box("Lug", (x, 2.03*math.cos(a), 2.03*math.sin(a)), (.45, .21, .34),
                     "breech gold", receiver, Euler((a, 0, 0)))
    for bay in range(FIELD_BAYS):
        x = (bay+.5) * FIELD_PITCH
        end = (bay+1) * FIELD_PITCH
        # The final bay closes against the dark muzzle.
        if bay < FIELD_BAYS-1:
            ring = ship.axle("Field winding", end, 0, 0, 2.025, .62, "gold", barrel, outline=CHAMFERED)
            # All nine rings share a mesh. Give the lower facets a darker ochre tile.
            if bay == 0:
                ring.data.materials.append(ship.mats["tarnish"])
                for face in ring.data.polygons:
                    if face.normal.z < -.5:
                        face.material_index = 1
            ship.axle("Collar backing", end-.35, 0, 0, 1.95, .105, "oxide", barrel, outline=CHAMFERED)
            ship.axle("Insulator", end+.36, 0, 0, 1.91, .13, "iron", barrel, outline=CHAMFERED)
        for dx in (-.32, 0, .32):
            ship.axle("Copper edge", x+dx-.05, 0, 0, 1.705, .067, "rim copper", barrel, outline=CHAMFERED)
            ship.axle("Copper winding", x+dx, 0, 0, 1.69, .155, "coil copper", barrel, outline=CHAMFERED)
        for side in (-1, 1):
            ship.box("Rail shoe", (x, side*1.645, 0), (1.35, .18, .65), "iron", barrel)
            for dx in (-.39, .39):
                ship.box("Shoe bolt", (x+dx, side*1.735, -.24), (.10, .055, .10), "bronze", barrel)
    for side in (-1, 1):
        ship.box("Conductor bed", (span/2, side*1.52, 0), (span, .35, .27), "iron", barrel)
        for parent, x, radius, width in ((receiver, mid, 1.84, length), (barrel, span/2, 1.753, span)):
            ship.box("Conductor", (x, side*radius, 0), (width, .112, .092), "guide", parent)
        for parent, x, radius, width in ((receiver, mid, 1.84, length), (barrel, span/2, 1.69, span)):
            offset = radius * .71
            rise = .192 if parent == receiver else .40
            tilt = Euler((-side * math.pi / 4, 0, 0))
            ship.box("Shoulder channel", (x, side*(offset-rise), offset+rise), (width, .37 if parent == receiver else .60, .16), "iron", parent, tilt)
            ship.box("Shoulder filament", (x, side*(offset+.06-rise), offset+.06+rise),
                     (width, .104 if parent == receiver else .062, .057), "guide", parent, tilt)
    # The outer closure follows the gold collar's stair profile.
    # Successive dark lips project aft, with a square lamp inset in the last boss.
    for x, radius, length, finish in ((-5.012, 1.78, .25, "iron"),
                                       (-5.235, 1.49, .23, "rim iron"),
                                       (-5.45, 1.21, .23, "iron")):
        ship.axle("Closure plate", x, 0, 0, radius, length, finish, receiver, outline=BREECH)
    ship.axle("End bell", -5.65, 0, 0, .944, .21, "iron", receiver)
    ship.axle("Pilot socket", -5.82, 0, 0, .566, .165, "gunmetal", receiver)
    ship.axle("Rear pilot", -5.94, 0, 0, .249, .092, "rear lamp", receiver)
    spill = art.add_point_light("Pilot spill", Vector((-7.32, 0, 0)), 69, (.074, .73, 1), .55)
    spill.parent = gun
    ship.axle("Terminal gasket", span-.15, 0, 0, 1.83, .22, "gauge", barrel, outline=CHAMFERED)
    ship.axle("Terminal lip", span+.42, 0, 0, 1.884, .53, "drive highlight", barrel, outline=CHAMFERED)
    ship.axle("Terminal", span+.22, 0, 0, 1.8, 1.05, "iron", barrel, outline=CHAMFERED)
    ship.axle("Terminal seal", span+.79, 0, 0, 1.54, .09, "coolant", barrel, outline=CHAMFERED)
    return gun


def sleeve(ship, bore, name, x, length, width, height, finish, chamfer=False):
    """Extrude a block profile along X around a continuous square opening."""
    # Split each diagonal in two so the inner loop retains true square corners.
    outline = SQUARE
    if chamfer:
        outline = ((-1,-.52),(-.76,-.76),(-.52,-1),(.52,-1),(.76,-.76),(1,-.52),
                   (1,.52),(.76,.76),(.52,1),(-.52,1),(-.76,.76),(-1,.52))
    sides = len(outline)
    mesh_key = f"Sleeve.{name}.{length}.{width}.{height}.{sides}"
    mesh = bpy.data.meshes.get(mesh_key)
    if mesh is None:
        verts, faces = [], []
        for end in (-length / 2, length / 2):
            verts.extend((end, width*u/2, height*v/2) for u, v in outline)
            # Radial projection splits the square inner walls at matching vertices.
            for u, v in outline:
                scale = .48 / max(abs(u), abs(v))
                verts.append((end, scale*u, scale*v))
        for i in range(sides):
            j = (i + 1) % sides
            # Connect outer wall, inner wall and both end rims with outward normals.
            for first, second in ((0, 2), (3, 1), (1, 0), (2, 3)):
                a, b = first * sides, second * sides
                faces.append((a + i, a + j, b + j, b + i))
        mesh = bpy.data.meshes.new(mesh_key)
        mesh.from_pydata(verts, [], faces)
        uv = mesh.uv_layers.new().data
        for face in mesh.polygons:
            for index, coord in zip(face.loop_indices, art.VoxelGrid._UVS):
                uv[index].uv = coord
        mesh.materials.append(ship.mats[finish])
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.parent = bore
    part.location.x = x


def battery_axes(turret):
    """Measure the three centerlines in the cradle frame, independent of camera or ship pose."""
    bpy.context.view_layer.update()
    bores = sorted((obj for obj in turret.children if obj.name.startswith("Bore")),
                   key=lambda obj: obj.location.y)
    if len(bores) != 3:
        raise ValueError("Leviathan requires three bores")
    pitch = bores[-1].location.y
    if pitch <= 2.5:
        raise ValueError("Leave room between the three coil jackets")
    mouths = []
    for bore, y in zip(bores, (-pitch, 0, pitch)):
        origin = Vector((0, y, 0))
        if (bore.matrix_local.translation - origin).length > .0001:
            raise ValueError(f"{bore.name} must sit on the common trunnion axis")
        sleeves = [part for part in bore.children if part.data and part.data.name.startswith("Sleeve.")]
        muzzle, = [part for part in sleeves if part.name.startswith("Muzzle frame")]
        for part in sleeves:
            pose = bore.matrix_local @ part.matrix_local
            offset = pose.translation - origin
            forward = pose.to_3x3().col[0]
            if math.hypot(offset.y, offset.z) > .0001 or (forward - Vector((1, 0, 0))).length > .0001:
                raise ValueError(f"{part.name} must remain coaxial with {bore.name}")
        lip = min(vertex.co.x for vertex in muzzle.data.vertices)
        mouths.append(muzzle.matrix_world @ Vector((lip, 0, 0)))
    across = turret.matrix_world.to_3x3() @ Vector((0, pitch, 0))
    if any((b - a - across).length > .0001 for a, b in zip(mouths, mouths[1:])):
        raise ValueError("All three muzzle faces must share the same station")
    return mouths, (turret.matrix_world.to_3x3() @ Vector((-1, 0, 0))).normalized()


def hoist(ship, y, half_length, links):
    """Two fall chains support a spreader. The sling bands sit directly below its ends."""
    trolley = group("Hoist", ship.root, (GANTRY_X, y, 5.03))
    ship.box("Trolley", (0, 0, 15.55), (1.6, 1.65, .72), "iron", trolley)
    ship.box("Hoist skirt", (0, 0, 15.19), (1.68, 1.72, .18), "bronze", trolley)
    ship.box("Hoist cover", (-.84, 0, 15.55), (.16, 1.36, .68), "bronze", trolley)
    ship.box("Inspection hatch", (-.95, 0, 15.55), (.08, .84, .34), "iron", trolley)
    ship.box("Hatch pull", (-1.011, 0, 15.56), (.07, .41, .062), "brass", trolley)
    for sign in (-1, 1):
        ship.box("Hatch stile", (-.947, sign*.514, 15.55), (.13, .087, .57), "brass", trolley)
    # The inner weight travels higher to clear the wheel in the firing view.
    # First link rises from the spreader. The final link meets the trolley floor.
    lift = 4.14 - links * .23
    band = half_length - .28
    ship.box("Spreader", (0, 0, 11.16+lift), (2*band+.32, .28, .19), "bronze", trolley)
    ship.axle("Load", 0, 0, 10.32+lift, .57, 2*half_length, "brass", trolley)
    for side in (-1, 1):
        # Rigid anti-sway links for the locked firing pose.
        ship.spar("Transit lock", (side*.69, 0, 15.24), (side*band, 0, 11.16+lift), .104, "andesite", trolley)
        dx = side * band
        ship.axle("Sling", dx, 0, 10.32+lift, .62, .16, "iron", trolley)
        ship.box("Sling eye", (dx, 0, 11+lift), (.16, .18, .39), "gold", trolley)
        ship.axle("End cap", side * half_length, 0, 10.32+lift, .39, .09, "bronze", trolley)
        for i in range(links):
            z = 11.29 + lift + i * .23
            turn = Euler((0, 0, i % 2 * math.pi / 2))
            for sign in (-1, 1):
                link = turn.to_matrix() @ Vector((sign * .082, 0, 0))
                ship.box("Chain link", (side * .6 + link.x, link.y, z), (.058, .058, .29), "iron", trolley)
                ship.box("Chain end", (side * .6, 0, z + sign * .132), (.22, .06, .06), "iron", trolley, turn)


def build_siege(ship):
    ship.hull(True)
    ship.bridge()
    for side in (-1, 1):
        # Stagger the gun decks so each roof and paired tube breaks the skyline.
        for x, height in ((58, 8.95), (63, 7.61), (67, 6.14)):
            y = .5 + side * (2.7 if x < 65 else 1.9)
            ship.box("Battery plinth", (x, y, (height+2)/2), (3.68, 3.26, height-4), "andesite")
            ship.box("Secondary turret", (x, y, height), (3.3, 2.52, 2.05), "iron")
            ship.box("Turret cap", (x, y, height+1.11), (2.55, 2.22, .25), "andesite")
            for z in (height-1, height-.68):
                ship.box("Battery band", (x, y, z), (3.55, 3.1, .23), "bronze")
            for dx in (-.52, .52):
                end = Vector((x+dx+2.3, y+side*4, height+1.24))
                start = Vector((x+dx, y, height+.13))
                ship.spar("Broadside", start, end, .39, "iron")
                ship.spar("Mantlet", start, start.lerp(end, .48), .74, "andesite")
                ship.spar("Muzzle band", end.lerp(start, .09), end, .5, "bronze")
        for x in range(-6, 49, 3):
            ship.box("Armor", (x, side * 5.95 + .5, -1.23), (2.74, 1.3, 1.66), "andesite")
            ship.box("Fender", (x, side * 6.62 + .5, -1.23), (.38, .28, 2.3), "iron")
            if x < 12:
                continue
            ship.box("Return pipe", (x, side * 6.9 + .5, -1.07), (3, .31, .31), "copper")
            ship.box("Coupling", (x, side * 6.9 + .5, -1.07), (.55, .5, .5), "brass")
        # Close the return into the last riser, then stair the iron blocks
        # inward under the catwalk instead of carrying the pipe into open air.
        ship.box("Aft return", (49.5, .5+side*6.32, -1.07), (.37, 1.8, .38), "copper")
        for x in range(51, 70, 2):
            beam = min(6, 1+(74-x)//2)
            lower = max(0, 6-(x-48)//4)
            edge = .5+side*(beam+.5)
            ship.box("Quarter knee", (x+.44, edge, 2.11), (.34, .32, 1.78), "iron")
            ship.box("Quarter stud", (x+.44, edge+side*.17, 2.55), (.21, .12, .21), "bronze")
            if lower < beam:
                ship.spar("Counter brace", (x+.44, edge-side*.11, 1.33),
                          (x+.44, .5+side*(lower+.4), .01), .34, "andesite")
    wind = random.Random(428)
    for i in range(43):
        # Successive eddies break up the outline as the plume clears the mast.
        radius = (1.46+i*.162)*wind.uniform(.55, 1.41)
        center = (48.6+i*.98, .5+wind.uniform(-.27, .27)*i, 12.3+i*1.07+wind.uniform(-1, 1))
        puff("Funnel smoke", center, (radius, radius, radius*.8), ship.mats["soot"])
        if i > 3:
            for sign in (-1, 1):
                drift = Vector((wind.uniform(-.65, .65), sign*.64, wind.uniform(-.9, .9)))
                puff("Coal eddy", Vector(center)+radius*drift, (radius*.56,)*3, ship.mats["soot"])
    # Cooler pair from the two aft funnels. Drift behind the high column
    # with smaller eddies, leaving a bright opening between the two plumes.
    coal = art.make_volumetric_smoke_material("Spent coal", (.16, .16, .19), .83, 3.9)
    for i in range(30):
        radius = .88 + i*.124
        center = Vector((54.6+i*1.68, .5+wind.uniform(-.95, .95), 12.4+i*1.03))
        puff("Aft exhaust", center, (radius, radius*.81, radius*.94), coal)
        if i > 7:
            offset = Vector((wind.uniform(-.41, .41), -.61, wind.uniform(-.7, .7)))
            puff("Aft eddy", center+offset*radius, (radius*.81, radius*.62, radius*.69), coal)
    # Low handling deck between the elevation gear and the raised ammunition shelves.
    for x in (7, 9, 11, 13):
        ship.box("Handling deck", (x, .5, 3.23), (1.99, 9.8, .46), "spruce")
        for side in (-1, 1):
            ship.box("Handling rail", (x, .5+side*4.7, 4.29), (2, .17, .17), "bronze")
            ship.box("Handling post", (x-.88, .5+side*4.7, 3.85), (.18, .18, .93), "iron")
    for x in (-2, 15, 25, 36, 48):
        y = -6.22
        ship.box("Pipe manifold", (x, y, 1.77), (.77, .73, 1.22), "copper")
        ship.box("Valve plate", (x, y - .4, 2.01), (.7, .14, .68), "brass")
        ship.box("Valve nut", (x, y - .52, 2.01), (.31, .2, .29), "iron")
    # Two independent runs, each with a return into the hull at both ends.
    for start, end, y in ((-18.5, -15.83, -4.44), (-9.15, -2, -6.55)):
        ship.box("Forecastle line", ((start+end)/2, y, .17), (end-start, .39, .4), "copper")
        for x in (start, end):
            ship.box("Valve", (x, y, .17), (.56, .59, .62), "bronze")
            ship.box("Valve center", (x, y-.31, .17), (.29, .11, .31), "iron")
            ship.spar("Line return", (x, y, .17), (x, -2, .17), .38, "copper")
        for dx in (-.22, .22):
            ship.box("Pipe ring", (end-.66+dx, y, .17), (.11, .48, .49), "brass")
    ship.box("Forward feed", (-2, -6.55, .97), (.36, .35, 1.59), "copper")
    # Separate hot vents under the receiver. Seat both boxes on the deck
    # inside the railing, ahead of the ladder and the diagonal bed support.
    for x, y in ((-5.42, -4.98), (-3.46, -5.55)):
        ship.box("Deck furnace", (x, y, 3.16), (1.27, .89, .36), "iron")
        for dx in (-.39, 0, .39):
            ship.box("Furnace grate", (x+dx, y, 3.36), (.24, .72, .09), "lantern")
        for dx, h in ((-.29, .55), (.05, .99), (.37, .62)):
            puff("Furnace flame", (x+dx, y, 3.37+h*.38), (.25, .19, h*.73), ship.mats["vent flame"])
        name = f"Furnace light {x}"
        art.add_point_light(name, Vector((x, y, 3.89)), 146, (1, .38, .043), .65)
        bpy.data.objects[name].parent = ship.root
    for side in (-1, 1):
        y = .5 + side*6.9
        for x in (15, 25, 36, 48):
            ship.box("Riser", (x, y, .31), (.36, .36, 2.82), "red")
            for z in (-1.07, 1.27):
                ship.box("Pipe union", (x, y, z), (.55, .55, .53), "bronze")
            ship.box("Inlet", (x, y-side*.54, 1.27), (.34, 1.34, .34), "red")
    for x in (-6, -5, -4):
        ship.box("Cabinet anchor", (x, -6.13, 2.31), (.85, .71, .77), "iron")
        ship.box("Service cupboard", (x, -6.57, 2.31), (.96, .65, .96), "spruce")
        ship.box("Recessed door", (x, -6.91, 2.31), (.8, .11, .76), "bronze")
        ship.box("Latch", (x + .23, -7, 2.31), (.12, .11, .27), "iron")
    for x in range(3, 11, 2):
        for side in (-1, 1):
            ship.box("Keel vent", (x, .5+side*2.54, -6.44), (1.75, .35, .86), "spruce")
            ship.box("Keel recess", (x, .5+side*2.74, -6.44), (1.45, .13, .57), "iron")
            for dx in (-.5, 0, .5):
                ship.box("Louvre", (x+dx, .5+side*2.83, -6.44), (.11, .1, .57), "bronze")
    for x in (-15, -14):
        # Carry the lamp recess into the stepped bow, including the return above it.
        ship.box("Lamp corbel", (x+.5, -3.14, -1.51), (.99, 4.27, 1.04), "bronze")
        ship.box("Lamp seat", (x+.5, -3.14, -2.52), (.99, 4.27, 1.04), "iron")
        ship.box("Bilge light", (x+.5, -5.3, -2.52), (.9, .2, .89), "lamp")
        for sign in (-1, 1):
            for dx in (-.46, .46):
                ship.spar("Diamond", (x+.5+dx, -5.45, -2.52), (x+.5, -5.45, -2.52+sign*.46), .09, "iron")
    for x in (-11, -10):
        ship.box("Inlaid lamp", (x+.5, -6.08, 2.48), (.94, .50, .94), "inset")
        for side in (-1, 1):
            ship.box("Lamp frame", (x+.5+side*.465, -6.18, 2.48), (.066, .39, .98), "iron")
            ship.box("Lamp frame", (x+.5, -6.18, 2.48+side*.465), (.92, .39, .066), "iron")
            for sign in (-1, 1):
                ship.spar("Grille", (x+.5+side*.46, -6.36, 2.48), (x+.5, -6.36, 2.48+sign*.46), .094, "iron")
    for x in (8, 25):
        y = -6.96
        z = -.48
        ship.box("Lantern bracket", (x, y + .67, z), (1.65, 1.68, 1.33), "iron")
        ship.box("Deck lantern", (x, y - .22, z), (1.34, .4, .89), "lamp")
        for dx in (-.34, .34):
            for sign in (-1, 1):
                ship.spar("Cage", (x + dx - .34, y - .46, z - sign * .45),
                          (x + dx + .34, y - .46, z + sign * .45), .085, "iron")
        light_name = f"Lantern pool {x}"
        art.add_point_light(light_name, Vector((x, y - .63, z)), 56, (1, .37, .06), .7)
        bpy.data.objects[light_name].parent = ship.root
    ship.box("Transom brace", (70, -3.6, 1.93), (2.43, 2.83, 1.54), "iron")
    ship.box("Stern rail", (74, .5, 2.76), (4.63, 1.63, .2), "bronze")
    ship.box("Stern ledge", (73.5, .5, 2.51), (5.4, 2, .32), "iron")
    ship.box("Stern port", (70, -5, 1.98), (1.65, .47, 1.24), "bronze")
    ship.box("Stern glass", (70, -5.27, 1.98), (1.02, .13, .82), "lantern")
    ship.box("Stern outrigger", (73.55, -4.52, 2.72), (9.42, .63, .43), "andesite")
    ship.spar("Ledge knee", (70, -4.5, 1.44), (73, -4.5, 2.71), .24, "bronze")
    ship.box("Stern lookout", (66.26, -4.01, 4.33), (2.61, .68, 2.68), "andesite")
    ship.box("Stern hatch", (66.26, -4.38, 4.33), (1.66, .19, 1.52), "bronze")
    ship.box("Hatch pane", (66.26, -4.5, 4.33), (.88, .13, .93), "lantern")
    ship.box("Stern catwalk", (69.3, -4.59, 4.94), (9.56, .47, .27), "iron")
    ship.spar("Stern knee", (70, -4.5, 2.72), (73, -4.5, 4.94), .19, "iron")
    # A continuous lower gallery and signal yard connect the two bridge wings.
    for side in (-1, 1):
        for x in range(28, 56):
            ship.box("Bridge skirting", (x, .5+side*5.62, 3.66), (.97, .45, 1.32), "gunmetal")
    # Carry the mast through the forward corner of the pilothouse roof.
    mast = (37.5, 2, 22)
    ship.box("Tower", (37.5, 2, 18.95), (.38, .38, 6.2), "iron")
    ship.box("Topmast", (37.5, 2, 23.42), (.18, .18, 2.96), "iron")
    ship.box("Upper yard", (37.5, 2, 23.13), (.15, 2.52, .12), "bronze")
    ship.box("Mast platform", (37.5, 2, 21.57), (1.92, 2.21, .21), "bronze")
    for side in (-1, 1):
        ship.spar("Yard guy", (37.5, 2+side*1.2, 23.13), (37.5, 2, 23.88), .058, "iron")
        for x in (36.68, 38.32):
            ship.box("Lookout post", (x, 2+side, 21.99), (.1, .12, .85), "iron")
        ship.box("Lookout rail", (37.5, 2+side, 22.4), (1.74, .12, .1), "bronze")
    ship.box("Pilot brow", (32.53, 1, 13.86), (.51, 7, .31), "bronze")
    for y in (-1.45, 3.45):
        ship.spar("Pilot knee", (35.08, y, 13), (32.53, y, 13.86), .162, "iron")
    # A stepped pilot shelter fills the gap between the top gallery and signal yard.
    ship.box("Chart house", (37.45, 1.14, 16.7), (3.98, 3.46, 1.31), "andesite")
    ship.box("Chart sill", (37.45, 1.14, 17.28), (4.23, 3.72, .18), "bronze")
    ship.box("Chart glazing", (37.45, 1.14, 17.69), (3.81, 3.31, .68), "glass")
    for i in range(5):
        ship.box("Chart mullion", (35.52, -.46+i*.8, 17.69), (.14, .13, .71), "iron")
        ship.box("Chart mullion", (35.6+i*.93, -.54, 17.69), (.13, .14, .71), "iron")
    ship.box("Chart eave", (37.45, 1.14, 18.12), (4.71, 4.26, .23), "iron")
    ship.box("Signal pedestal", (37.38, 1.68, 18.94), (2.66, 2.72, 1.43), "andesite")
    ship.box("Lookout cabin", (37.5, 2, 20.19), (2.84, 3.12, 1.13), "iron")
    for y in (1, 1.66, 2.32, 2.98):
        ship.box("Lookout light", (36.06, y, 20.29), (.1, .44, .36), "lantern")
    ship.box("Lookout roof", (37.5, 2, 20.88), (3.21, 3.63, .27), "andesite")
    for z in (19.32, 19.98):
        ship.box("Signal yard", (37.5, 2, z), (.21, 10.8, .17), "bronze")
    for i in range(18):
        ship.spar("Yard lattice", (37.5, -3.4+i*.6, 19.32+.66*(i%2)),
                  (37.5, -2.8+i*.6, 19.98-.66*(i%2)), .11, "iron")
    for z in (16.87, 17.57):
        ship.box("Rear boom", (37.5, -3.2, z), (.33, 10.4, .16), "andesite")
    for i in range(26):
        ship.spar("Boom web", (37.5, 2-i*.4, 16.87+.7*(i%2)),
                  (37.5, 1.6-i*.4, 17.57-.7*(i%2)), .085, "iron")
    ship.spar("Boom stay", (37.5, -8.4, 17.57), mast, .065, "iron")
    ship.spar("Boom knee", (37.5, -8.4, 16.87), (37.5, -3, 10), .082, "iron")
    # The receiver, pivots and supporting sponsons grow with the bore spacing.
    pitch = 5.15
    cheek = pitch + 1.25
    for side in (-1, 1):
        y = side * (cheek + .44)
        support = y + side * .73
        ship.box("Pivot sponson", (2, side * 6.7, 2.65), (8, 3.3, .7), "iron")
        for x in (-1, 5):
            ship.spar("Pivot knee", (x, side * 5.5, -.65), (x, support, 2.39), .64, "andesite")
        ship.wheel(2, y, 8.3, 3.82)
        for dx in (-3, 3):
            ship.spar("Carriage", (2 + dx, support, 3), (2, support, 8.3), .85, "iron")
        ship.box("Axle", (2, y + side * .38, 8.3), (1.9, 2.2, 1.9), "iron")
        ship.box("Axle boss", (2, y + side * 1.52, 8.3), (1.38, .22, 1.38), "andesite")
        for dx in (-.46, .46):
            for dz in (-.46, .46):
                ship.box("Axle bolt", (2 + dx, y + side * 1.69, 8.3 + dz), (.19, .15, .19), "brass")
        y = side * 6.65
        ship.box("Rack floor", (15.92, y-side*.53, 2.79), (4.21, 2.72, .48), "iron")
        ship.box("Rack platform", (15.92, y, 3.14), (4.22, 2.03, .33), "spruce")
        ship.box("Rack rail", (15.92, y+side*.97, 3.68), (3.82, .16, .16), "bronze")
        for x in (14.19, 17.64):
            ship.box("Rack post", (x, y+side*.97, 3.49), (.18, .18, .72), "bronze")
        for x in (14.31, 15.92, 17.53):
            seat = y + side*(x-15.92)*.19
            ship.box("Round", (x, seat, 4.19), (.78, .78, 1.8), "brass")
            ship.box("Case rim", (x, seat, 3.44), (.95, .95, .21), "gold")
            ship.box("Driving band", (x, seat, 4.78), (.86, .86, .27), "iron")
            ship.box("Case collar", (x, seat, 5.03), (.83, .83, .1), "bronze")
            for i in range(6):
                ship.box("Ogive", (x, seat, 5.16 + .145*i), (.75-i*.124, .75-i*.124, .15), "brass" if i < 4 else "gold")
    station = GANTRY_X
    # Leave room for the rotating gear teeth and both rows of shells.
    for y in (-8.5, 11.5):
        side = math.copysign(1, y)
        outer = y + side*.64
        inner = side*5.56
        ship.box("Crane sill", (station, (inner+outer)/2, 2.75), (3.7, abs(outer-inner), .53), "iron")
        # Cross the forward face and leave alternating diagonals on the outside.
        edge = y + side*.51
        for x in (station-.5, station+.5):
            ship.spar("Crane knee", (x, side*6, .36), (x, edge, 2.58), .36, "andesite")
            ship.box("Crane leg", (x, edge, 12.86), (.23, .23, 19.72), "bronze")
        ship.box("Lattice chord", (station-.5, y-side*.51, 12.86), (.21, .21, 19.72), "bronze")
        for i in range(18):
            z = 3+i
            ship.spar("Brace", (station-.5+i%2, edge, z), (station+.5-i%2, edge, z+1), .14, "brass")
            ship.box("Brace tie", (station, edge, z), (1.19, .18, .12), "iron")
            for dy in (-.51, .51):
                ship.spar("Lattice web", (station-.5, y-dy, z), (station-.5, y+dy, z+1), .11, "bronze")
            ship.box("Lattice tie", (station-.5, y, z), (.14, 1.19, .12), "bronze")
        if side < 0:
            ship.spar("Stay", (station+.5, edge, 21.72), mast, .055, "iron")
        else:
            for dx in (-.5, .5):
                ship.spar("Far davit stay", (station+dx, edge, 22.72), (station-.54, 13, 24.54), .11, "bronze")
        ship.spar("Gantry foot", (station-.5, edge, 7), (station+1.5, y, 3), .38, "copper")
        ship.box("Post shoe", (station, y, 3.55), (1.68, 1.36, 1.16), "andesite")
        ship.box("Travel stop", (station, y-side*.4, 20.83), (1.34, .26, .42), "iron")
    # The far fork sits on the overhang. Both trolleys still straddle the same wheel.
    low, high = 21.03, 22.72
    for z in (low, high):
        ship.box("Girder", (station-.61, 1.5, z), (.32, 25, .28), "brass")
        ship.box("Rear chord", (station+.61, 1.5, z), (.32, 25, .28), "bronze")
    for i in range(20):
        y = -11 + i*1.25
        for dx in (-.65, .65):
            x = station+dx
            ship.box("Truss upright", (x, y, 21.88), (.18, .14, 1.65), "bronze")
            for z, end in ((low, high), (high, low)):
                ship.spar("Truss", (x, y, z), (x, y+1.25, end), .137, "brass")
        for z in (low, high):
            ship.spar("Cross web", (station-.61, y, z), (station+.61, y+1.25, z), .115, "bronze")
            ship.spar("Cross web", (station+.61, y, z), (station-.61, y+1.25, z), .115, "bronze")
    # A chain stays above the open truss. The two end posts have different heights.
    for i in range(50):
        y = -8.5 + i * 21.5 / 49
        z = 22.98 + 1.53*i/49 - .19 * math.sin(math.pi * i / 49)
        if i % 2:
            ship.box("Upper chain", (station-.54, y, z), (.13, .54, .09), "iron")
        else:
            for sign in (-1, 1):
                ship.box("Upper link", (station-.54, y, z+sign*.09), (.09, .47, .066), "iron")
                ship.box("Upper end", (station-.54, y+sign*.21, z), (.09, .07, .24), "iron")
    for y, tip in ((-8.5, 23.07), (13, 24.61)):
        for sign in (-1, 1):
            ship.spar("Post fork", (station-.54, y+sign*.68, 22.82),
                      (station-.54, y+sign*.16, tip), .17, "bronze")
        ship.box("Post crown", (station-.54, y, tip), (.35, .62, .18), "brass")
        ship.box("Chain post", (station-.54, y, (tip+22.72)/2), (.23, .25, tip-22.72), "brass")
    hoist(ship, -4.35, 1.57, 24)
    hoist(ship, 3.06, .74, 3)
    for y in (-10.92, 13.92):
        ship.box("Gantry end", (station, y, 21.88), (1.54, .18, 2), "bronze")
    for side in (-1, 1):
        ship.box("Axle stub", (2, side * 9.01, 8.3), (1.06, 1.24, 1.06), "andesite")
        ship.box("Axle collar", (2, side * 9.55, 8.3), (1.19, .19, 1.19), "iron")
        ship.box("Race lip", (2, side * 7.81, 2.68), (8.21, 1.43, .18), "bronze")
        ship.spar("Bed diagonal", (-2.4, side*5.8, 3), (-.55, side*5.8, 5.75), .65, "andesite")
        ship.box("Cradle plate", (-.54, side*5.8, 5.43), (1.1, .99, .41), "bronze")
        for x in (-.4, 4.4):
            ship.spar("Bed knee", (x, side * 4.6, 3), (2, side * 4.6, 5.6), .68, "andesite")
    for i in range(8):
        ship.box("Access tread", (-2, -4.68, 3.16 + i * .35), (1.1, .28, .13), "brass")
    for x in (-2.6, -1.4):
        ship.box("Ladder", (x, -4.68, 4.5), (.13, .23, 3), "iron")
    ship.box("Turntable", (1, 0, 3.84), (9, 9, 1.68), "iron")
    turret = group("Siege battery", ship.root, (2, 0, 8.3))
    turret.rotation_euler.y = .085
    ship.box("Breech", (0, 0, 0), (5.5, 2 * cheek, 5.9), "iron", turret)
    for side in (-1, 1):
        ship.box("Receiver crown", (0, side*5, 2.99), (5.34, 2.39, .37), "andesite", turret)
        for dx in (-2.24, 2.24):
            ship.box("Receiver strap", (dx, side*5, 3.21), (.3, 2.55, .16), "bronze", turret)
    for side in (-1, 1):
        for dx in (-2.37, -1.84):
            ship.box("Chest rib", (dx, side*6.43, 1.44), (.23, .16, 2.69), "bronze", turret)
        for z in (.52, 2.48):
            ship.box("Chest lip", (-1.4, side*6.42, z), (2.6, .15, .17), "andesite", turret)
        ship.spar("Receiver knee", (-4.1, side*5.17, 7.63), (-1.8, side*5.17, 3), .79, "andesite")
        ship.box("Knee shoe", (-4.1, side*5.17, 7.78), (1.36, 1.42, .55), "bronze")
    # Side by side on one transverse trunnion. The low camera separates the muzzles.
    for y in (-pitch, 0, pitch):
        bore = group("Bore", turret, (0, y, 0))
        sleeve(ship, bore, "Receiver", -3.075, .65, 2.21, 2.5, "brass")
        for i in range(7):
            sleeve(ship, bore, "Honey hydraulic recoil cylinder", -3.9 - i, .999, 1.58, 1.58, "damper")
        for x in (-5.4, -7.4, -9.4):
            sleeve(ship, bore, "Sight glass joint", x, .105, 1.65, 1.65, "gold")
        for x in (-3.5, -9.96):
            sleeve(ship, bore, "Piston seal", x, .32, 1.87, 1.87, "iron")
            sleeve(ship, bore, "Gland", x - .15, .15, 1.98, 1.98, "brass")
        for side in (-1, 1):
            for z in (-.78, .78):
                ship.box("Cylinder rail", (-6.85, side * .78, z), (7, .19, .19), "gold", bore)
        sleeve(ship, bore, "Socket step", -3.36, .16, 2.11, 2.37, "gold")
        sleeve(ship, bore, "Outer rim", -2.91, .3, 2.45, 2.81, "bronze")
        sleeve(ship, bore, "Socket lip", -3.51, .18, 2.04, 2.23, "bronze")
        # Three chamfered bronze stops enclose two separate pairs of field rings.
        for x in (-15.69, -13.13, -10.57):
            sleeve(ship, bore, "Coil", x, .77, 2.32, 2.32, "brass", chamfer=True)
            for i in range(4):
                angle = i*math.pi/2
                ship.box("Coil clamp", (x, 1.16*math.cos(angle), 1.16*math.sin(angle)),
                         (.54, .09, .92), "bronze", bore, Euler((angle, 0, 0)))
        for x in (-14.41, -11.85):
            sleeve(ship, bore, "Jacket", x, 1.8, 2.08, 2.08, "iron", chamfer=True)
            for dx in (-.48, .48):
                sleeve(ship, bore, "Flux ring", x+dx, .12, 2.19, 2.19, "plasma", chamfer=True)
            for dx in (-.25, 0, .25):
                sleeve(ship, bore, "Coil rib", x+dx, .09, 2.13, 2.13, "andesite", chamfer=True)
        # One barrel module carries its own jacket seams, keys and fasteners.
        for side in (-1, 1):
            for z in (-.65, .65):
                ship.box("Longeron", (-22.95, side * .744, z), (14, .09, .1), "iron", bore)
            for i in range(14):
                ship.box("Lock pin", (-16.78 - i, side * .755, -.46), (.085, .0625, .085), "bronze", bore)
                ship.box("Top pin", (-16.78 - i, side * .755, .46), (.085, .0625, .085), "bronze", bore)
        for i in range(14):
            sleeve(ship, bore, "Barrel", -16.45 - i, .992, 1.48, 1.48, "iron")
        sleeve(ship, bore, "Muzzle frame", -30.15, .66, 1.68, 1.68, "iron")
    return battery_axes(turret)


def puff(name, location, size, mat):
    mesh = bpy.data.meshes.get(name)
    if mesh is None:
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
        bm.to_mesh(mesh)
        bm.free()
        mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.scale = size
    return obj


def siege_fire(mouths, axis, mats):
    rng = random.Random(63)
    fire = art.make_volumetric_fireball_material("Propellant", fire_intensity=8.5, smoke_density=.47, noise_scale=5.7)
    smoke = art.make_volumetric_smoke_material("Soot", density=1.18)
    flame_ramp = next(node for node in fire.node_tree.nodes if node.type == "VALTORGB")
    for stop, color in zip(flame_ramp.color_ramp.elements, ((.5, .034, .001), (1, .35, .003),
                                                             (1, .58, .014), (1, .78, .082))):
        stop.color = (*color, 1)
    # A broad turbulent corona surrounds an axial core that fades into the flight path.
    trail = art.make_volumetric_fireball_material("Ion wake", 3.2, .02, 3.6)
    colors = next(node for node in trail.node_tree.nodes if node.type == "VALTORGB")
    for stop, color in zip(colors.color_ramp.elements, ((.04, .23, .3), (.1, .67, .88),
                                                       (.28, .83, 1), (.71, .98, 1))):
        stop.color = (*color, 1)
    core = art.make_volumetric_fireball_material("Ignition", 58, .08, 3.4)
    for mouth in mouths:
        # Keep each hot core anchored to its own square lip.
        puff("Ignition core", mouth+axis*.41, (1.46, .95, .94), core)
        for i in range(28):
            center = mouth + axis*rng.uniform(.45, 4.1)
            center += Vector((0, rng.uniform(-1, 1), rng.uniform(-1, 1)))
            pitch = rng.uniform(.016, .075)
            art.add_box("Propellant fragment", center, Vector((pitch,)*3), mats["wick"])
        for i in range(13):
            center = mouth + axis*(2+i*.76) + Vector((0, rng.uniform(-.21, .21), rng.uniform(-.18, .18)))
            puff("Ion trail", center, (2.32, .56, .49), trail)
        for i in range(4):
            plume = mouth + axis * (1 + i * 1.65)
            puff("Vapor", plume, (2.21, .59, .62), mats["steam"])
        for i in range(13):
            center = mouth + axis * rng.uniform(.4, 3.28) + Vector((0, rng.uniform(-.97, .97), rng.uniform(-.97, .97)))
            direction = (center-mouth).normalized()
            tongue = puff("Flame", center, (1.86, .83, .88), fire)
            tongue.rotation_euler = direction.to_track_quat("X", "Z").to_euler()
        for i in range(96):
            direction = Vector((-1, rng.gauss(0, .45), rng.gauss(.05, .67))).normalized()
            start = mouth + direction * rng.uniform(0, 6)
            art.add_beam_cylinder("Sparks", start, start + direction * rng.uniform(.04, .28),
                                  .0027, mats["tracer"], vertices=4, taper_end=.0015)
        art.add_point_light("Flash", mouth + axis, 6500, (1, .53, .16), 1.12)
        art.add_point_light("Plate reflection", mouth - axis * 5 + Vector((0, -2, -1.5)),
                            3180, (1, .53, .24), 2.4)
    spray = random.Random(973)
    for mouth in mouths:
        for _ in range(11):
            direction = (axis + Vector((0, spray.uniform(-.83, .83), spray.uniform(-.87, 1.03)))).normalized()
            center = mouth + direction*spray.uniform(1.25, 3.14)
            burst = puff("Flare tongue", center, (1.79, .44, .39), fire)
            burst.rotation_euler = direction.to_track_quat("X", "Z").to_euler()
        for i in range(12):
            angle = i*math.pi/6
            offset = Vector((0, math.cos(angle), math.sin(angle)))
            center = mouth + axis*spray.uniform(.23, 1.18) + offset*spray.uniform(.47, .94)
            puff("Crown flare", center, (.86, .56, .62), fire)
    middle = sum(mouths, Vector()) / len(mouths)
    # Distinct wisps leave gaps between the bearing, furnace and rack.
    steam = art.make_volumetric_smoke_material("Exhaust steam", (.53, .51, .48), .52, 5.4)
    for x in (-9.14, -7.25, -4.51, 7.4, 10.1):
        for i in range(7):
            pos = (x+i*.23, -6.3+rng.uniform(-.76, .76), 3.17+i*.26+rng.uniform(-.24, .24))
            puff("Mist", pos, (1.23+i*.17, 1.11, .96), steam)
    for i in range(16):
        center = middle + Vector((rng.uniform(4, 16), rng.uniform(-1, 4), rng.uniform(0, 4)))
        puff("Smoke", center, (4, 3, 3), smoke)
        puff("Blowback mist", center - Vector((0, 1, 1)), (2.6, 1.7, 1.62), mats["steam"])
    for i in range(9):
        puff("Receiver vapor", (-12+i*.8, 1, 8.5+i*.79), (1.78, 1.49, 2.14), mats["steam"])
    for mouth in mouths:
        for i in range(48):
            start = mouth - axis * rng.uniform(.8, 10)
            start += Vector((0, rng.uniform(-1, 1), rng.gauss(.82, .46)))
            art.add_beam_cylinder("Blowback", start, start - axis * rng.uniform(.08, .36),
                                  .004, mats["tracer"], vertices=4, taper_end=.003)
    for mouth in mouths:
        for i in range(10):
            center = mouth - axis*rng.uniform(1.7, 8.3)
            center += Vector((0, rng.uniform(-.51, .2), rng.uniform(.95, 1.49)))
            puff("Blowback flame", center, (1.43, .64, .46), fire)
    for d, radius in ((-2.42, 5.82), (-1.73, 4.81), (.39, 4.43)):
        for layer in range(3):
            r = radius + .081*layer
            ring = art.add_mach_shock_ring("Compression", middle + axis*(d+.055*layer), axis,
                                           r-.86, r, mats["vapor"])
            for vertex in ring.data.vertices:
                theta = math.atan2(vertex.co.y, vertex.co.x)
                vertex.co.z += .04*math.sin(7*theta + layer)


def pixel_ring(name, center, axis, radius, pitch, mat, *, erosion=0):
    """Build a one-cell outline in the impact plane, then orient the whole grid."""
    orientation = axis.to_track_quat("Z", "Y")
    chips = random.Random(53) if erosion else None
    cells = round(radius / pitch)
    for x in range(-cells, cells+1):
        for y in range(-cells, cells+1):
            if abs(math.hypot(x, y)-cells) <= .52:
                if chips and chips.random() < erosion:
                    continue
                offset = orientation @ Vector((x*pitch, y*pitch, 0))
                art.add_box(name, center+offset, Vector((pitch*.98,)*3), mat, orientation.to_euler())


def stepped_field(center, radius, material):
    # Sample the shared sides of the geodesic cells once, then cull buried voxel faces.
    sphere = bmesh.new()
    bmesh.ops.create_icosphere(sphere, subdivisions=5, radius=1)
    # Orient the lattice before voxelizing so the cleat shows through an open cell.
    sphere.transform(Matrix.Rotation(.684566, 4, (-.442, -.393, .80633)))
    cells = art.VoxelGrid()
    pitch = .104
    for edge in sphere.edges:
        a, b = (face.calc_center_median().normalized() for face in edge.link_faces)
        steps = math.ceil((b-a).length * radius * 3 / pitch)
        for i in range(steps+1):
            point = a.lerp(b, i/steps).normalized() * (radius/pitch)
            cells.set(*(math.floor(c) for c in point), "grid")
    sphere.free()
    cells.build_object("Hex field", {"grid": material}, Matrix.Translation(center), pitch)


def wake_cluster(position, width, variant, mats):
    """Share six irregular voxel shells across the curling ash trails."""
    name = f"Ash cluster {variant}"
    mesh = bpy.data.meshes.get(name)
    if mesh is None:
        rng = random.Random(310 + variant)
        grid = art.VoxelGrid()
        for x in range(-3, 3):
            for y in range(-3, 3):
                for z in range(-3, 3):
                    radius = math.hypot(x+.5, y+.5, z+.5)
                    if radius < 2.48 + rng.uniform(-.48, .48):
                        grid.set(x, y, z, "wake" if z < 1 else "ash")
        obj = grid.build_object(name, mats, voxel_size=.2)
    else:
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
    obj.location = position
    obj.scale = (width, width, width)
    return obj


def lower_ash(flight, sample):
    """Select the cold ash finish from the launch turn toward the motor."""
    if flight == 9 and sample > 72:
        return "rose ash" if sample < 81 else "warm rose"
    if flight == 10 and sample > 77:
        return "gold ash"
    if flight == 13 and sample > 69:
        return "honey ash" if sample <= 74 else "gold ash"
    if flight == 11 and sample >= 75:
        return "warm rose"
    if flight == 12 and sample > 56:
        return "rose ash" if sample < 72 else "warm rose"
    if flight == 15:
        return "dispersed" if sample < 73 else "thin ash"
    if flight == 16:
        if sample < 44:
            return "thin ash"
        if sample < 70 or 82 <= sample < 92:
            return "pearl"
        return "silver" if sample < 92 else "gold ash"
    if flight == 14:
        if sample < 83:
            return "wake"
        return "pearl" if sample < 90 else "gold ash"
    return None


def color_lower_wake(cluster, mats, flight, sample, age, band):
    """Color shared ash by instance so crossing turns retain separate silhouettes."""
    launch = flight in (8, 11, 12, 14) and age < 15
    rose = (flight == 11 and 49 <= sample < 75) or (flight == 12 and 16 <= sample <= 47)
    amber = flight == 11 and 28 <= sample < 49
    pale = flight in (8, 10, 13) and sample < 44
    if not (launch or rose or amber or pale or band):
        return
    for slot in cluster.material_slots:
        sunny = slot.material == mats["ash"]
        if launch and age < 9:
            # Keep the incoming plume cool behind the flanking motors.
            finish = "thin ash"
        elif launch or rose or amber:
            if not sunny and sample % 5 == 0:
                continue
            finish = "honey ash" if amber or flight == 14 else "rose ash"
        elif band:
            finish = band
            if band == "wake" and not sunny and sample % 4:
                finish = "cinder"
            elif band in ("silver", "wake") and sunny:
                finish = "ash"
            elif band == "pearl" and not sunny:
                finish = "silver" if sample % 3 else "wake"
            elif band == "warm rose" and not sunny:
                finish = "rose ash" if sample % 3 else "rose"
            elif band == "gold ash" and not sunny:
                finish = "pearl" if sample % 3 else "honey ash"
        elif not sunny and sample % 4:
            finish = "silver"
        else:
            continue
        slot.link = "OBJECT"
        slot.material = mats[finish]


def salvo_round(position, tail, mats, in_flight, ember, *, low_amber=False, jacket="jacket"):
    """Anchor the exposed nose face at the path sample, with local +Z pointing aft."""
    root = group("Salvo round", location=position)
    root.rotation_euler = tail.to_track_quat("Z", "Y").to_euler()
    axis = Vector((0, 0, 1))
    cap = mats["nose rim"] if in_flight else ember
    art.add_beam_cylinder("Nose cap", axis*0, axis*.32, .265, cap, vertices=8, taper_end=.34).parent = root
    if in_flight:
        art.add_beam_cylinder("Seeker", -axis*.036, axis*.02, .177, mats["seeker"], vertices=8).parent = root
    art.add_box("Missile", axis*.78, Vector((.46, .46, 1.04)),
                mats[jacket] if in_flight else ember, parent=root)
    jet, length = ("white jet", 2.24) if low_amber else ("core", 1.93)
    art.add_beam_cylinder("Motor jet", axis*1.30, axis*length, .196, mats[jet],
                          vertices=8, taper_end=.088).parent = root
    art.add_box("Motor band", axis*.97, Vector((.51, .51, .13)), mats["brass"], parent=root)
    for k in range(4):
        angle = k * math.pi/2
        fin = Vector((.32*math.cos(angle), .32*math.sin(angle), 1.18))
        art.add_box("Fin", fin, Vector((.25, .13, .38)), mats["red"],
                    rotation=Euler((0, 0, angle)), parent=root)
    return root


def sky_shield(center, radius, muzzle, axis):
    field = art.make_translucent_energy_material("Dome", (.001, .76, 1), 3.45, .008, .292)
    # Restrict radiance to grazing angles so the deck stays legible through the field.
    tree = field.node_tree
    falloff = next(node for node in tree.nodes if node.type == "MAP_RANGE")
    falloff.inputs["From Min"].default_value = .43
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=radius, location=center)
    dome = bpy.context.active_object
    dome.name = "Containment"
    dome.data.materials.append(field)
    for polygon in dome.data.polygons:
        polygon.use_smooth = True
    grid = art.make_translucent_energy_material("Grid", (.015, .91, 1), 3.75, .002, .203)
    # Use the sphere normal on all six voxel faces.
    tree = grid.node_tree
    geometry = tree.nodes.new("ShaderNodeNewGeometry")
    radial = tree.nodes.new("ShaderNodeVectorMath")
    radial.operation = "SUBTRACT"
    tree.links.new(geometry.outputs["Position"], radial.inputs[0])
    radial.inputs[1].default_value = center
    normal = tree.nodes.new("ShaderNodeVectorMath")
    normal.operation = "NORMALIZE"
    tree.links.new(radial.outputs[0], normal.inputs[0])
    facing = tree.nodes.new("ShaderNodeVectorMath")
    facing.operation = "DOT_PRODUCT"
    tree.links.new(normal.outputs[0], facing.inputs[0])
    tree.links.new(geometry.outputs["Incoming"], facing.inputs[1])
    falloff = next(node for node in tree.nodes if node.type == "MAP_RANGE")
    falloff.inputs["From Min"].default_value = .619
    falloff.inputs["From Max"].default_value = .306
    incidence = tree.nodes.new("ShaderNodeMath")
    incidence.operation = "ABSOLUTE"
    tree.links.new(facing.outputs["Value"], incidence.inputs[0])
    tree.links.new(incidence.outputs[0], falloff.inputs["Value"])
    # The back of the dome contributes a faint secondary pattern at grazing angles.
    side = tree.nodes.new("ShaderNodeMapRange")
    side.inputs["From Min"].default_value = -.12
    side.inputs["From Max"].default_value = .08
    side.inputs["To Min"].default_value = .21
    tree.links.new(facing.outputs["Value"], side.inputs["Value"])
    # Glare hides both layers along sight lines passing near the beam exit.
    # A near-side cell can be many blocks in front of the flash on the far side.
    offset = muzzle - center
    along = offset.dot(axis)
    exit_point = muzzle + axis * (math.sqrt(along**2 + radius**2 - offset.length_squared) - along)
    delta = tree.nodes.new("ShaderNodeVectorMath")
    delta.operation = "SUBTRACT"
    delta.inputs[1].default_value = exit_point
    tree.links.new(geometry.outputs["Position"], delta.inputs[0])
    cross = tree.nodes.new("ShaderNodeVectorMath")
    cross.operation = "CROSS_PRODUCT"
    tree.links.new(delta.outputs[0], cross.inputs[0])
    tree.links.new(geometry.outputs["Incoming"], cross.inputs[1])
    distance = tree.nodes.new("ShaderNodeVectorMath")
    distance.operation = "LENGTH"
    tree.links.new(cross.outputs[0], distance.inputs[0])
    recovery = tree.nodes.new("ShaderNodeMapRange")
    recovery.interpolation_type = "SMOOTHSTEP"
    recovery.inputs["From Min"].default_value = 4.4
    recovery.inputs["From Max"].default_value = 10.8
    tree.links.new(distance.outputs["Value"], recovery.inputs["Value"])
    fade = tree.nodes.new("ShaderNodeMath")
    fade.operation = "MULTIPLY"
    tree.links.new(side.outputs[0], fade.inputs[0])
    tree.links.new(recovery.outputs[0], fade.inputs[1])
    strength = tree.nodes.new("ShaderNodeMath")
    strength.operation = "MULTIPLY"
    # Modulate the lattice in field space. A bright patch crosses several
    # adjoining steps without swimming as the camera moves.
    charge = tree.nodes.new("ShaderNodeTexNoise")
    charge.inputs["Scale"].default_value = .72
    charge.inputs["Detail"].default_value = 1
    tree.links.new(radial.outputs[0], charge.inputs["Vector"])
    gain = tree.nodes.new("ShaderNodeMapRange")
    gain.inputs["From Min"].default_value = .29
    gain.inputs["From Max"].default_value = .71
    gain.inputs["To Min"].default_value = .067
    gain.inputs["To Max"].default_value = .346
    tree.links.new(charge.outputs["Fac"], gain.inputs["Value"])
    tree.links.new(gain.outputs[0], strength.inputs[1])
    tree.links.new(fade.outputs[0], strength.inputs[0])
    tree.links.new(strength.outputs[0], falloff.inputs["To Max"])
    stepped_field(center, radius, grid)


BATTLESHIP_YAW = .119
BATTLESHIP_BOW = Vector((93, -4.7, 16.8))


def battleship(mats):
    """Full-size enemy capital ship. Local X runs from the strike face to the fan."""
    ship = Ship("Struck battleship", mats)
    root = ship.root
    root.location = BATTLESHIP_BOW
    root.rotation_euler.z = BATTLESHIP_YAW
    box = ship.box
    box("Strike plate", (.25, 0, 0), (.5, 3, 5), "iron")
    # Each station is solid through the belt. Narrow the stern before the drive
    # so the strongly foreshortened casemates still read against the sky.
    grid = art.VoxelGrid()

    def beam_at(x):
        return min(5, 1+x//3, 1+max(0, 52-x)//6)

    for x in range(60):
        half = beam_at(x)
        deck = 2 if x < 44 else 1
        bottom = -3 if 7 <= x < 39 else -2
        if x >= 48:
            bottom = -1
        for z in range(bottom, deck+1):
            width = max(1, half - (z == bottom) - (z < -2))
            for y in range(-width, width+1):
                finish = "iron" if z >= -1 else "gunmetal"
                if z == deck:
                    finish = "plank" if abs(y) < width else "bronze"
                elif z == 0:
                    finish = "belt"
                elif z == 1 and x%4 == 1:
                    finish = "bearing steel"
                grid.set(x, y, z, finish)
    hull = grid.build_object("Battleship armored hull", mats)
    hull.parent = root
    hull.location = (.5, -.5, -.5)
    for side in (-1, 1):
        for z in (-1.5, 0, 1.5):
            box("Impact cheek", (.87, side*1.62, z), (1.58, .35, 1.31), "bronze")
            box("Cheek key", (.78, side*1.84, z), (.77, .22, .55), "iron")
        for x in (3, 6, 9, 12):
            y = side*(beam_at(x)-.08)
            box("Raked bow trim", (x+.46, y, .64), (.35, .94, 3.44), "brass")
            box("Bow lamp", (x+.25, y, 1.76), (.25, .39, .34), "sight amber")
    box("Forward skeg", (9, 0, -4), (.68, .64, 2), "iron")
    box("Rudder foot", (9, 0, -4.93), (.77, .71, .21), "bronze")
    box("Armored spine", (26, 0, -3.85), (27, 2.5, .7), "gunmetal")
    for side in (-1, 1):
        for x in (14, 18, 22, 26):
            y = side*5.55
            box("Casemate", (x, y, 1.26), (3.3, .42, 1.42), "gunmetal")
            box("Casemate lip", (x, y, 1.98), (3.5, .67, .22), "brass")
            box("Vent plate", (x, side*5.79, 1.31), (2.4, .16, .8), "bronze")
            for u in (-.72, 0, .72):
                box("Casemate slit", (x+u, side*5.9, 1.3), (.48, .12, .4), "grate")
            box("Belt clamp", (x-1.83, y, -.32), (.42, .34, 2.4), "iron")
            box("Bilge flange", (x, side*3.53, -2.88), (3.6, .26, .48), "rim copper")
        for x in (6, 9, 30, 36, 42):
            y = side*(beam_at(x)+.54)
            box("Shoulder armor", (x+1, y, .25), (1.95, .27, 2.4), "bronze")
            box("Shoulder insert", (x+1, y*1.04, .2), (1.28, .28, 1.42), "iron")
        for x in (3, 6, 9):
            y = side*(beam_at(x)+.52)
            for z in (-1.32, 1.87):
                box("Forecastle seam", (x+2, y, z), (2.93, .2, .26), "brass")
        for x in range(13, 29):
            box("Bulwark pin", (x, side*5.27, 2.81), (.1, .14, .66), "iron")
        box("Bulwark rail", (20.5, side*5.27, 3.14), (15.2, .18, .15), "brass")
        for x in (22, 26):
            box("Side platform", (x, side*4, 2.74), (3.8, 2.61, .51), "gunmetal")
            for u in (-.8, .8):
                for v in (-.55, .55):
                    box("Launch hatch", (x+u, side*4+v, 3.1), (1.29, .86, .22), "bronze")

    # Two forward mounts fire over the bow. The after mount trains over the fan.
    for x, z, aft in ((10, 2.5, False), (18, 3.8, False), (46, 2.95, True)):
        if z > 2.5:
            base = 1.5 if aft else 2.5
            box("Barbette", (x, 0, (base+z)/2), (5, 4, z-base), "gunmetal")
        mount = group("Battleship turret", root, (x, 0, z))
        mount.rotation_euler.z = math.pi if aft else 0
        box("Gun turntable", (0, 0, .2), (4, 3.9, .4), "bronze", mount)
        box("Gunhouse", (0, 0, .87), (4.5, 3.55, 1.1), "iron", mount)
        box("Gun roof", (.18, 0, 1.55), (3.78, 3.18, .36), "bearing steel", mount)
        for y in (-.87, .87):
            ship.axle("Battleship barrel", -4.9, y, .92, .23, 5.6, "iron", mount)
            ship.axle("Mantlet", -2.76, y, .92, .44, 1.35, "bronze", mount)
            ship.axle("Muzzle band", -7.35, y, .92, .31, .45, "brass", mount)
            ship.axle("Bore shadow", -7.71, y, .92, .16, .03, "grate", mount)

        for side in (-1, 1):
            box("Turret cheek", (0, side*1.81, .9), (3.5, .21, .6), "bronze", mount)

    for i, (length, width) in enumerate(((9, 6), (7, 5), (5, 4), (3, 3))):
        x, z = 27+i*.35, 3+i
        box("Conning deck", (x, 0, z), (length, width, 1), "iron")
        box("Bridge eave", (x, 0, z+.49), (length+.82, width+.82, .19), "bronze")
        for side in (-1, 1):
            for k in range(1, length):
                box("Bridge slit", (x-length/2+k, side*(width/2+.04), z+.14),
                    (.58, .09, .29), "ember" if (k+i)%4 == 0 else "grate")
        for k in range(1, width):
            box("Pilot slit", (x-length/2-.04, k-width/2, z+.12), (.09, .52, .26), "sight amber")
    box("Watch mast", (28, 0, 7.66), (.32, .32, 2.82), "iron")
    box("Crow nest", (28, 0, 7.61), (1.33, 1.33, .89), "plank")
    for z, length in ((7.35, 4.5), (8.46, 2)):
        box("Signal yard", (28, 0, z), (.19, length, .19), "iron")
    box("Aft signal mast", (36, 0, 5.43), (.13, .13, 5.92), "iron")
    ship.spar("Signal cable", (28, 0, 8.48), (36, 0, 8.3), .063, "iron")
    for side in (-1, 1):
        ship.spar("Bridge stay", (28, 0, 7.32), (24, side*3.6, 2.56), .11, "iron")
        ship.spar("Aerial stay", (36, 0, 8.3), (32, side*3.5, 2.54), .094, "iron")
        box("Bridge wing", (26, side*3.4, 3.65), (4, 1.6, .38), "brass")
        box("Wing post", (26, side*3.6, 4.14), (.23, .23, 1.1), "iron")
        for x in (34, 38):
            box("Battle funnel", (x, side*1.55, 4), (1.6, 1.34, 3), "iron")
            box("Funnel band", (x, side*1.55, 5.14), (1.85, 1.55, .44), "brass")
            box("Funnel cap", (x, side*1.55, 5.59), (2, 1.7, .31), "gunmetal")
    for side in (-1, 1):
        y = side*3.55
        ship.spar("Drive strut", (44, side*1.7, -.85), (51, y, .66), 1.05, "iron")
        box("Drive yoke", (53, side*2.2, .75), (3, 3.7, 1.68), "gunmetal")
        ship.axle("Battleship engine", 55, y, .82, 1.24, 9, "pod copper")
        for x in (51, 55, 59):
            ship.axle("Cowl band", x, y, .82, 1.38, .85, "brass")
        ship.axle("Battleship shaft", 61.15, y, .82, .46, 4.9, "iron")
        fan = group("Battleship rotor", root, (61.7, y, .82))
        fan.rotation_euler.x = side*.065
        ship.axle("Fan boss", .575, 0, 0, 1.21, 1.6, "gunmetal", fan)
        ship.axle("Fan lock", 1.6, 0, 0, .86, .52, "bronze", fan)
        ship.axle("Shaft cap", 2.21, 0, 0, .61, .72, "bronze", fan)
        box("Fan spar", (0, 0, 0), (.7, .87, 6.2), "gunmetal", fan)
        for end in (-1, 1):
            box("Fan paddle", (0, 0, end*1.55), (1.2, 1.85, 1.54), "gunmetal", fan)
            box("Fan tip", (0, 0, end*2.76), (1.08, 1.18, .88), "iron", fan)
        for x in (32, 38):
            y = side*(beam_at(x)+.45)
            box("Stern duct", (x, y, .65), (4.4, .68, .9), "rim copper")
            for u in (-1.7, 0, 1.7):
                box("Duct bracket", (x+u, y, .65), (.33, .93, 1.3), "iron")
    art.add_point_light("Forecastle bounce", Vector((90, -10, 19)), 4350, (1, .59, .35), 2)
    art.add_point_light("Battleship rim", Vector((110, -12, 17)), 14600, (1, .68, .46), 4)
    return root


def sky_fleet(mats):
    """The capital ship takes the hit. The destroyer and pickets share a lighter hull."""
    flagship = battleship(mats)
    lead = Ship("Sunward destroyer", mats)
    lead.root.location = (171.08, -9.77, 12.78)
    lead.root.rotation_euler.z = -1.18
    lead.root.scale = (.52,)*3
    hull = lead.box
    for x, level, length, width in ((-2, 0, 24, 5), (-1, -1, 23, 5), (0, -2, 19, 4),
                                   (2, -3, 13, 4), (3, -4, 6, 3), (0, 1, 20, 5)):
        hull("Destroyer course", (x, 0, level), (length, width, 1), "iron")
    hull("Bowsprit", (-13, 0, .7), (5, 1, .55), "bronze")
    hull("Bow cupola", (-8, 0, 2), (3, 2, 1), "iron")
    hull("Fore keel", (-8, 0, -2.75), (4, 3, 1.4), "gunmetal")
    hull("Aft trunk", (9, 0, 1.5), (1, 2, 2), "bronze")
    for i in range(5):
        hull("Destroyer bridge", (3+i*.35, 0, 2+i), (10-1.75*i, 4-.45*i, 1), "gunmetal")
    hull("Destroyer mast", (4.4, 0, 7.6), (.55, .55, 5), "iron")
    for z in (7, 9):
        hull("Destroyer yard", (4.4, 0, z), (4, .4, .4), "iron")
    lead.axle("Destroyer drive", 11.5, 0, 0, 1.2, 3.5, "bronze")
    lead.axle("Destroyer shaft", 13.8, 0, 0, .42, 1.6, "iron")
    for angle in (.15, 1.72):
        hull("Destroyer fan", (14.3, 0, 0), (1.8, 1.1, 6), "iron", rotation=Euler((angle, 0, 0)))
    roots = [flagship.name, lead.root.name]
    for location, yaw, size, pitch in (
            ((131.94, 16.16, 27.57), -1.29, .27, .19),
            ((135.77, 5.75, 4.86), -1.19, .22, 0),
            ((212.14, -9.51, 5.66), -1.16, .137, 0),
            ((242.76, -5.93, -1.23), -1.12, .164, 0),
            ((241.28, -12.12, -.83), -1.19, .066, 0)):
        scout = group("Horizon picket", location=location)
        roots.append(scout.name)
        scout.rotation_euler = (0, pitch, yaw)
        scout.scale = (size,)*3
        for part in lead.root.children:
            copy = part.copy()
            copy.parent = scout
            bpy.context.collection.objects.link(copy)
    return roots


def flight_sample(start, first, second, end, t):
    """De Casteljau position and tangent pointing back toward the motor."""
    middle = first.lerp(second, t)
    a = start.lerp(first, t).lerp(middle, t)
    b = middle.lerp(second.lerp(end, t), t)
    return a.lerp(b, t), a - b


def distant_salvo(center, radius, mats, ember):
    """Three short arcs beneath the beam. The final control point is the nose, not a hit."""
    turns = (
        ((1.57, 5.50, -4.74), (-3.66, 4.61, -7.54), (-9.52, 4.95, -8.99), (-15.91, 6.98, -7.20)),
        ((2.30, 4.15, -6.09), (-7.30, 3.55, -9.78), (-16.39, 4.53, -11.67), (-29.19, 5.01, -9.13)),
        ((2.46, 2.53, -5.42), (-8.25, 1.31, -10.28), (-23.80, 1.88, -13.18), (-37.86, 2.32, -10.59)),
    )
    dust = random.Random(276)
    for index, turn in enumerate(turns):
        path = group(f"Wake {18+index}")
        controls = [BATTLESHIP_BOW + Vector(p) for p in turn]
        nose, tail = flight_sample(*controls, 1.)
        salvo_round(nose, tail.normalized(), mats, True, ember)
        steps = (38, 61, 71)[index]
        for j in range(1, steps):
            pos, _ = flight_sample(*controls, j/steps)
            if (pos-center).length < radius:
                raise ValueError("Distant salvo enters the field")
            distance = (pos-nose).length
            if distance < 1.8:
                continue
            offset = Vector([dust.uniform(-.15, .15) for _ in range(3)])
            width = dust.uniform(.21, .59)*min(1., .25+j*.1)
            cluster = wake_cluster(pos+offset, width, (index+j)%6, mats)
            cluster.parent = path
            tint = "warm rose" if index == 1 else "gold ash"
            finish = tint if distance < (5 if index == 1 else 3) else "thin ash"
            if distance < 2.75:
                finish = "pink" if index == 1 else "flare"
            for slot in cluster.material_slots:
                slot.link = "OBJECT"
                slot.material = mats[finish]


def return_fire(center, radius, mats, ember):
    """Two direct rounds below the beam and five turning back toward the bow."""
    aim = BATTLESHIP_BOW + Vector((0, .6, .3))
    rng = random.Random(4107)
    for index, (start, rise, nose) in enumerate((
        ((21.3, -1.15, 3.2), (41, -4.8, 6.1), (74.54, -5.13, 12.21)),
        ((21.3, 2.15, 3.2), (40, 3.9, 4.8), (72.79, -3.64, 10.0)),
    )):
        tip = Vector(nose)
        bend = tip - (aim-tip).normalized()*10
        curve = (Vector(start), Vector(rise), bend, tip)
        _, tail = flight_sample(*curve, 1.)
        rig = salvo_round(tip, tail.normalized(), mats, True, ember, jacket="red")
        rig.scale = (.63, .63, .8)
        rig.name = f"Outbound round {index+1}"
        path = group(f"Counterfire {index+1}")
        for j in range(1, 187):
            pos, _ = flight_sample(*curve, j/186)
            distance = (tip-pos).length
            if (pos-center).length < radius+.35 or distance < 1.9:
                continue
            if distance > 10 and rng.random() < .48:
                continue
            width = rng.uniform(.12, .22)
            jitter = Vector([rng.uniform(-.15, .15) for _ in range(3)])
            finish = "gold spark" if distance < 5 else "gold ash" if distance < 9 else "thin ash"
            art.add_box("Return wake", pos+jitter, Vector((width,)*3), mats[finish], parent=path)

    # Five returning tips below the struck ship. Only the terminal leg is
    # resolved here. Earlier flight and the launch rack are outside this study.
    for index, nose in enumerate(((84.63, -11, 12.87), (85.72, -12.12, 13.63),
                                  (87.33, -14.1, 13.74), (88.12, -14.89, 14.39),
                                  (86.02, -13.58, 10.25)), 3):
        tip = Vector(nose)
        aft = (tip-aim).normalized()
        rig = salvo_round(tip, aft, mats, True, ember, jacket="red")
        rig.name = f"Outbound round {index}"
        # Smaller flanking rockets leave a narrow dark point above a long white jet.
        rig.scale = (.48, .48, .57)
        glow = "flare" if index == 6 else "pink"
        art.add_beam_cylinder("Return core", tip+aft*1.1, tip+aft*2.32, .14,
                              mats["core"], vertices=8, taper_end=.108)
        art.add_beam_cylinder("Return jet", tip+aft*2.27, tip+aft*3.73, .126,
                              mats[glow], vertices=8, taper_end=.067)
        path = group(f"Counterfire {index}")
        for j in range(19):
            pos = tip + aft*(3.5+j*.21) + Vector((-.002*j*j, 0, -.0024*j*j))
            width = rng.uniform(.10, .26)
            offset = Vector([rng.uniform(-.14, .14) for _ in range(3)])
            finish = glow if j < 4 else "warm rose" if j < 12 else "thin ash"
            art.add_box("Return wake", pos+offset, Vector((width,)*3), mats[finish], parent=path)


def bow_impact(target, mats, rim, randomizer):
    """Stage one burst in front of the armor, in the local frame of the strike face."""
    spray = random.Random(31)
    bow = Matrix.Rotation(BATTLESHIP_YAW, 3, "Z")
    heat = art.solid_material("Hot armor", (.66, .11, .006, 1),
                              emission=(1, .32, .042), emission_strength=7)
    # The white core covers a stepped patch of ionized plate. Leave the belt visible.
    for j, width in enumerate((2, 4, 5, 5, 4, 3)):
        for k in range(width):
            offset = Vector((-.08, .32-.36*k, (j-2.5)*.36))
            edge = k == width-1 or j in (0, 5)
            finish = (heat if spray.random() < .4 else rim) if edge else mats["plasma"]
            art.add_box("Strike crust", target + bow @ offset, Vector((.18, .34, .34)), finish, bow)
    for _ in range(66):
        angle = spray.uniform(0, math.tau)
        radius = spray.uniform(.75, 3.2)
        offset = Vector((spray.uniform(-1.8, -.25), radius*math.cos(angle), radius*math.sin(angle)))
        art.add_box("Ion fragment", target + bow @ offset, Vector((spray.uniform(.075, .24),)*3), rim)
    # Dark chunks lead broken incandescent trails. Two tall fans escape above
    # the shock ring and a shorter shower clears the underside of the cheek.
    for i, (dx, dy, dz) in enumerate(((-3.4, -.74, 6.4), (-5.8, 1.1, 5.5), (-5.1, 2.7, 3.3),
                                      (-2, -3, -3.6), (-2.8, 1.5, -3.4), (-2.4, -4, 1.4))):
        reach = Vector((dx, dy, dz))
        for j in range(7):
            flight = reach * (1 if j == 0 else spray.uniform(.35, .94))
            flight += Vector([randomizer.uniform(-.54, .54) for _ in range(3)])
            end = target + bow @ flight
            along = (end-target).normalized()
            rotation = along.to_track_quat("X", "Z").to_matrix()
            size = spray.uniform(.13, .31)
            art.add_box("Impact debris", end, Vector((1.8*size, size, .82*size)), mats["iron"], rotation)
            for t in (.32, .71, 1.14):
                if spray.random() < .28:
                    continue
                art.add_box("Armor spall", end - along*t, Vector((.26, .09, .09)),
                            heat if i < 3 else rim, rotation)
            if j < 2:
                start = target.lerp(end, .65 if i < 3 else .22)
                art.add_beam_cylinder("Strike jet", start, end-along*.3, .042,
                                      heat if i < 3 else rim, vertices=5, taper_end=.006)


def sky_fire(gun, mats):
    # Keep the launch formation fixed when aiming off-center on the three-block plate.
    target = BATTLESHIP_BOW + Matrix.Rotation(BATTLESHIP_YAW, 3, "Z") @ Vector((0, 1, .7))
    bpy.context.view_layer.update()
    axis = (target - gun.matrix_world.translation).normalized()
    local_axis = gun.parent.matrix_world.to_3x3().inverted() @ axis
    gun.rotation_euler = local_axis.to_track_quat("X", "Z").to_euler()
    bpy.context.view_layer.update()
    seal, = (p for p in gun.children_recursive if p.name == "Terminal seal")
    muzzle = seal.matrix_world @ Vector((.5, 0, 0))
    art.add_beam_cylinder("Arc", muzzle, target, .39, mats["plasma_core"])
    corona = art.make_translucent_energy_material("Beam sheath", (.045, .81, 1), 10.3, .20, .58)
    art.add_beam_cylinder("Corona", muzzle, target, 1.04, corona, taper_end=.69)
    for i in (-1, 1):
        offset = Vector((0, .28*i, .69*i))
        art.add_beam_cylinder("Filament", muzzle+offset, target+offset, .047, mats["plasma"])
    pulse = art.solid_material("Shield pulse", (.01, .21, .34, 1),
                               emission=(.003, .57, 1), emission_strength=2.45)
    for dist, radius in ((13, 6.42), (31, 3.64)):
        point = muzzle + axis*dist
        art.add_mach_shock_ring("Wave", point, axis, radius - 1.3, radius, mats["shock"])
        pixel_ring("Wavelet", point, axis, radius, .275, pulse)
    center = Vector((3.076389, 5.799114, -9.407157))
    # Fit the full vessel after the accelerator is aimed, including the fittings.
    hull_radius = max(((part.matrix_world @ vertex.co) - center).length
                      for part in gun.parent.children_recursive if part.type == "MESH"
                      for vertex in part.data.vertices)
    radius = hull_radius + .25
    sky_shield(center, radius, muzzle, axis)
    randomizer = random.Random(199)
    for i in range(273):
        direction = Vector((randomizer.uniform(-1, 1), randomizer.uniform(-1, 1), randomizer.uniform(-1, 1))).normalized()
        pos = muzzle + direction * randomizer.uniform(.4, 6.13)
        size = randomizer.uniform(.065, .31)
        # Restrict downward spray beneath the muzzle to leave the bow cleats legible.
        if pos.z > muzzle.z - 4.3 and (pos-muzzle).dot(axis) > -.35:
            art.add_box("Flux scatter", pos, Vector((size,) * 3), mats["plasma"])
    puff("Muzzle flash", muzzle, (2.1, 1.56, 1.56), mats["plasma_core"])
    vapor = art.make_volumetric_smoke_material("Ion mist", (.21, .85, 1), .52, 3.8)
    puff("Arc haze", muzzle, (5.2, 3.9, 3.82), vapor)
    puff("Strike haze", target, (3.5, 2.6, 2.6), vapor)
    puff("Ion impact", target, (.86, .86, .86), mats["plasma"])
    rim = art.solid_material("Ion edge", (.01, .38, .4, 1),
                             emission=(.015, .89, 1), emission_strength=3.65)
    pixel_ring("Impact halo", target-axis*3.6, axis, 4.15, .26, rim, erosion=.13)
    bow_impact(target, mats, rim, randomizer)
    for x, count, scale in ((muzzle, 47, 1), (target, 17, .34)):
        for _ in range(count):
            end = x + scale * Vector((randomizer.gauss(0, 3), randomizer.gauss(0, 2.6), randomizer.gauss(0, 2.7)))
            if x == muzzle and (end-x).dot(axis) < 0:
                end -= 1.85 * axis * (end-x).dot(axis)
            art.add_beam_cylinder("Arc spark", x, end, .043, mats["plasma"], vertices=5, taper_end=.005)
    art.add_point_light("Strike corona", target-Vector((1, .3, 0)), 11700, (.001, .95, 1), 1.7)
    art.add_point_light("Bow ion spill", target+Vector((-.8, -4.2, 1)), 3200, (.018, .74, 1), 2.4)
    art.add_point_light("Plasma bounce", muzzle, 12900, (.12, .78, 1), 2)
    # Stagger the salvo. Only missiles that reach the dome produce a ripple.
    ripple = art.solid_material("Ripple blue", (.004, .12, .28, 1),
                                emission=(.002, .64, 1), emission_strength=1.16)
    ember = art.solid_material("Intercept amber", (.89, .29, .024, 1),
                               emission=(1, .32, .028), emission_strength=14)
    burst = random.Random(168)
    echo = Vector((0.005595, -0.912362, 0.409345)).normalized()
    echo_center = center + echo*radius
    for r in (1.04, 1.56):
        pixel_ring("Fading echo", echo_center, echo, r, .14, ripple)
    chips = random.Random(846)
    for _ in range(19):
        offset = Vector([chips.uniform(-.81, .81) for _ in range(3)])
        art.add_box("Cooling spark", echo_center + offset, Vector((.09,)*3), pulse)
    # Last sample, launch offset, shield normal, then cubic handles relative
    # to launch and contact. The lower trails bend independently at both ends.
    flights = (
        (97, (1.0, 6.02, 2.45), (-0.214851, -0.365479, 0.905684), (-42.997666, -1.594135, 10.162303), (17.848556, 9.036799, 11.910607)),
        (96, (2.2, 4.3, 3.18), (-0.049961, -0.391362, 0.91888), (-47.813562, 18.374159, 8.523381), (7.358081, -3.286708, 8.367261)),
        (106, (3.4, 2.58, 3.91), (0.452089, -0.186997, 0.872151), (-21.969454, 1.506852, -12.38089), (19.616351, -5.298068, 26.843902)),
        (93, (1.0, 0.86, 2.45), (-0.149695, -0.557505, 0.816565), (-44.335364, 9.967155, 0.875416), (9.52778, 3.765147, 12.893633)),
        (89, (2.2, -0.86, 3.18), (0.258326, -0.572779, 0.777941), (-26.673438, 20.059524, 2.169429), (-6.846014, -2.450565, 12.597854)),
        (82, (3.4, -2.58, 3.91), (0.446636, -0.708053, 0.546971), (-19.775386, 11.594792, -2.50409), (-28.255779, -3.705304, 27.216065)),
        (81, (1.0, -4.3, 2.45), (0.362661, -0.669122, 0.648655), (-18.213114, 24.892778, 2.68291), (25.681828, 19.229777, 13.801614)),
        (69, (2.2, -6.02, 3.18), (0.529178, -0.745935, 0.404415), (-27.249544, 12.01754, -0.868791), (28.422107, 22.085771, 23.198452)),
        (106, (9.5043, -1.4284, -4.5687), (0.228733, -0.830434, 0.507997), (-32.806613, -15.671375, -6.502881), (23.435694, 2.606483, 1.354785)),
        (96, (1.1833, 3.7379, -5.0407), (0.359461, -0.713723, 0.601154), (-79.227436, -20.218354, -0.069298), (23.530835, -8.359026, 2.932457)),
        (95, (6.5817, -2.7759, -4.185), (0.40428, -0.768472, 0.495992), (-29.622789, -7.757151, -5.689225), (69.272852, -6.869109, 0.932504)),
        (88, (7.6655, -3.9696, -3.5738), (-0.057361, -0.811253, 0.581875), (-38.401242, -15.492435, -4.498983), (47.385475, -11.40805, -6.611262)),
        (82, (5.1897, -5.8138, -3.099), (0.022971, -0.809814, 0.586236), (-39.146291, -19.223175, -7.73282), (33.751317, -18.710484, -2.503265)),
        (87, (5.8498, -6.6727, -3.0983), (0.111759, -0.906457, 0.407241), (-93.211092, -32.689662, -3.948526), (28.289825, -9.172704, 3.481392)),
        (106, (6.5654, -7.4867, -2.7405), (0.317745, -0.929594, 0.186798), (-21.067343, -22.828756, -7.831478), (17.04116, -9.18541, -0.476384)),
        (106, (6.3, -10.4, -1.77), (-0.244891, -0.91803, 0.311849), (-96.496699, -34.261025, -5.149614), (-6.68014, -19.824187, -0.038165)),
        (102, (5.12, -8.39, -2.95), (-0.057294, -0.970773, 0.233061), (-69.381558, -33.584434, -5.424018), (-1.226161, -13.625698, 1.958399)),
    )
    # Keep each wake independent. The first tuple marks visible ash after
    # dispersion near launch. The second counts hot samples behind each motor.
    onset = (9, 9, 40, 25, 25, 31, 39, 43, 2, 6, 12, 1, 1, 5, 2, 57, 6)
    burns = (12, 15, 7, 6, 19, 7, 19, 17, 10, 6, 6, 5, 5, 5, 7, 6, 5)
    for i, (flight, first_ash, burn) in enumerate(zip(flights, onset, burns, strict=True)):
        last, launch, radial, outbound, inbound = flight
        path = group(f"Wake {i+1:02}")
        direction = Vector(radial).normalized()
        contact = center + direction * radius
        start = BATTLESHIP_BOW + Vector(launch)
        first = start + Vector(outbound)
        second = contact + Vector(inbound)

        # Keep the wake clear of the casing even where the samples are dense.
        nose, tail = flight_sample(start, first, second, contact, last / 106)
        # The three foreshortened casings need longer jackets. Keep the
        # leading face, tangent and impact stations anchored on the cubic.
        length = {10: 1.64, 11: 1.68, 12: 1.35}.get(i, 1.)
        previous = start
        dust = random.Random(300 + i)
        # Vary the luminous fraction and density independently of the path.
        tint = "pink" if i in (0, 4, 6, 7, 9, 11, 12, 15) else "flare"
        low_amber = i == 13
        spark_finish = "gold spark" if low_amber else "wick"
        flash_tint = "gold spark" if low_amber else tint
        # The lowest strike approaches the camera. Keep its ash clear of the round above.
        wake_scale = 1.13 if i == 15 else (1.44 if i < 8 else 1.53)
        rng = random.Random(61 + i)
        flecks = random.Random(982 + i)
        spray = random.Random(402 + i)
        for j in range(last + 1):
            t = j / 106
            pos, _ = flight_sample(start, first, second, contact, t)
            if (pos - center).length < radius - .001:
                raise ValueError(f"Salvo {i} enters the field before contact")
            # Leave clear air where the thinnest launch smoke has dispersed.
            if j < first_ash:
                previous = pos
                continue
            age = j - first_ash
            # Drift only the cooled particles. The missile, plume and shield
            # contact retain the exact cubic pose and tangent.
            cold = j < last - burn
            if cold and i == 10:
                pos += Vector((1.3, -1.8, .35))*max(0., 1-abs(j-26)/23)
            elif cold and i == 11:
                pos.z += 1.92 * max(0., min((j-39)/28, (83-j)/10, 1.))
                pos += Vector((.6, -.72, .38))*max(0., 1-abs(j-23)/21)
            elif cold and i == 12:
                pos.z += .85 * max(0., 1-abs(j-53)/24)
            elif cold and i == 15:
                pos += Vector((.72, -.72, .03)) * max(0., 1-abs(j-63)/31)**2
            elif cold and i == 16:
                pos += Vector((-.77, .77, .08)) * max(0., 1-abs(j-42)/25)
            elif cold and i == 13:
                pos.z -= .56*max(0., 1-abs(j-51)/22)
            elif cold and i == 14:
                pos += Vector((.65, -.65, .1)) * max(0., 1-abs(j-64)/31)
            finish = lower_ash(i, j) if cold and i >= 8 else None
            ash = finish or "wake"
            exhaust = tint
            # The low amber pass resolves a white core followed by broken golden flecks.
            if low_amber:
                exhaust = "gold spark" if last-j > 2 else "flare"
            elif i < 8 and last-j > burn*.54:
                exhaust = "rose" if tint == "pink" else "apricot"
            density = min(1, .36 + age*.085) if i < 8 else min(1, .16 + age*.07)
            segment = pos - previous
            # Fill fast foreground runs with small, irregular voxel fragments.
            if age > 2 and j < last - (0 if i < 8 else 1):
                hot = j >= last - burn
                pitch = .09 if i < 8 else .15
                pieces = math.ceil(segment.length / (pitch if hot else .33))
                for k in range(1, pieces):
                    step = (k + dust.uniform(-.32, .32)) / pieces
                    offset = Vector([dust.uniform(-.11, .11) for _ in range(3)])
                    size = dust.uniform(.046, .136) if hot else dust.uniform(.15, .33)*density
                    if hot:
                        size *= 1.55 if i < 8 else (1.04 if low_amber else 1.4)
                    fleck = previous + segment*step + offset
                    if hot and (fleck - nose).length < 1.65*length:
                        continue
                    art.add_box("Trail fleck", fleck,
                                Vector((size,)*3), mats[exhaust if hot else ash])
            previous = pos
            if j == last:
                rig = salvo_round(pos, tail.normalized(), mats, last < 106, ember, low_amber=low_amber)
                rig.scale.z = length
                if i in (10, 12):
                    rig.scale.x = rig.scale.y = .82
                if 9 <= i <= 13:
                    # A short bright throat inside the cooler broken exhaust.
                    axis = tail.normalized()
                    art.add_beam_cylinder("Hot plume", pos+axis*(1.35*length),
                                          pos+axis*(1.35*length+1.33), .237,
                                          mats["core"], vertices=8, taper_end=.14)
            elif j < last - burn:
                spread = rng.uniform(.13, .55) * (.64 + .74*math.sin(t*math.pi))
                jitter = Vector([dust.uniform(-.21, .21) for _ in range(3)])
                if i < 8:
                    # The painted return catches light almost to the launcher.
                    spread = .11 + spread*.78
                elif i == 13 and j < 52:
                    spread *= .55
                elif i not in (9, 15):
                    spread = .06 + .9*spread
                if i in (9, 10, 11, 12, 13) and j > 50:
                    spread = .14 + .7*spread
                if i == 14 and 22 < j < 87:
                    spread = .196 + spread*.8
                if i == 16 and j > 42:
                    spread = .036 + spread*.84
                if i == 15:
                    spread *= 1.15
                if i in (8, 10, 11, 12, 13, 14):
                    # Wind shears apart the crossing turns while the denser,
                    # cooler ash breaks into alternating large and small clumps.
                    spread *= .66 if age < 17 else (1.37 if j % 3 == 0 else .93)
                if i in (10, 11, 12):
                    spread *= .84
                if i == 8 and 26 < j < 89:
                    spread *= 1.16 if j % 3 == 0 else .75
                spread *= density
                cluster = wake_cluster(pos + jitter, spread * wake_scale, (i+j) % 6, mats)
                cluster.parent = path
                if i < 8:
                    # Vary the lit side per instance and keep the six shared meshes.
                    fade = last - burn - j
                    for slot in cluster.material_slots:
                        sunny = slot.material == mats["ash"]
                        finish = "silver" if sunny else "cinder"
                        if age < 16 or i in (2, 5):
                            finish = "silver" if sunny or j % 3 else "wake"
                        if fade <= 5 and i not in (3, 5) and (sunny or j % 2):
                            finish = "rose" if tint == "pink" else "apricot"
                        slot.link = "OBJECT"
                        slot.material = mats[finish]
                else:
                    color_lower_wake(cluster, mats, i, j, age, finish)
                    if finish in ("pearl", "warm rose", "gold ash", "rose ash", "honey ash", "wake"):
                        glint = "silver" if finish == "pearl" else finish
                        for _ in range(6):
                            offset = Vector([spray.uniform(-.86, .86) for _ in range(3)])*spread
                            size = spray.uniform(.12, .39)*spread
                            flash = finish in ("warm rose", "gold ash") and spray.random() < .21
                            art.add_box("Lit speck", pos+jitter+offset, Vector((size,)*3),
                                        mats[flash_tint if flash else glint])
                if i < 8 and age < 6:
                    for _ in range(4):
                        offset = Vector([dust.uniform(-.27, .27) for _ in range(3)])
                        width = dust.uniform(.10, .25)*(1-age*.12)
                        art.add_box("Launch ember", pos+offset-segment*dust.random(), Vector((width,)*3),
                                    mats["flare" if age < 2 else "apricot"])
                # Cooling flecks persist in the first puffs behind the bright motor.
                if i >= 8 and last - burn - j < 4:
                    art.add_box("Cooling fleck", pos - jitter, Vector((spread*.53,)*3),
                                mats["honey ash" if low_amber else tint])
                offset = Vector((rng.uniform(-.28, .28), 0, rng.uniform(-.23, .23)))
                art.add_box("Cinder", pos + offset, Vector((spread * .65,) * 3), mats[ash])
            else:
                spread = rng.uniform(.115, .236)
                spread *= 1.26 if i < 8 else 1.23
                if (pos - nose).length < 1.74*length:
                    continue
                if low_amber:
                    spread *= .93 if j % 2 else 1.04
                if j < last-2:
                    art.add_box("Incandescent fleck", pos+Vector((0, .14*math.sin(j), .19*math.cos(j))),
                                Vector((.11,)*3), mats[spark_finish])
                jitter = Vector([flecks.uniform(-.115, .115) for _ in range(3)])
                art.add_box("Rocket exhaust", pos+jitter, Vector((spread*1.52, spread*1.22, spread*1.22)),
                            mats[exhaust])
                if j >= last-2:
                    art.add_box("Motor core", pos, Vector((spread*1.29,)*3), mats["core"])
                for _ in range(2):
                    offset = Vector([flecks.uniform(-.26, .26) for _ in range(3)])
                    art.add_box("Exhaust shard", pos+offset, Vector((spread*.54,)*3),
                                mats[spark_finish])
        if last < 106:
            continue
        # The lower pink contact is cooling. Keep the three fresh edge strikes bright.
        cooling = i == 15
        art.add_box("Hot contact", contact, Vector((.46 if cooling else .67,)*3), mats["tracer"])
        for r in (1.48, 2.39):
            pixel_ring("Ripple", contact, direction, r, .196, ripple if r > 2 else pulse)
        tangent = direction.to_track_quat("Z", "Y")
        for k in range(18):
            angle = k * math.tau/18 + chips.uniform(-.13, .13)
            if cooling:
                angle += .12
            ray = tangent @ Vector((math.cos(angle), math.sin(angle), 0))
            # Fading debris stays near the outer pulse at the lower strike.
            distance = chips.uniform(2.58, 2.73) if cooling else chips.uniform(2.64, 3.16)
            start = contact + ray * distance
            art.add_beam_cylinder("Pulse fragment", start, start + ray * chips.uniform(.14, .35),
                                  .047 if cooling else .066, pulse, vertices=4, taper_end=.036 if cooling else .047)
        for j in range(40):
            spark = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
            pos = contact + spark * rng.uniform(.2, 1.9)
            length = rng.uniform(.08, .47) if cooling else rng.uniform(.15, .9)
            art.add_beam_cylinder("Intercept", pos, pos + spark * length, .031 if cooling else .038,
                                  ember if cooling else mats["tracer"], vertices=4, taper_end=.004)
        for _ in range(74):
            ray = Vector([burst.gauss(0, 1) for _ in range(3)]).normalized()
            size = burst.uniform(.026, .084)
            art.add_box("Amber fleck", contact + ray * burst.uniform(.28, 1.42),
                        Vector((size,)*3), ember)
        art.add_point_light("Strike", contact, 920 if cooling else 1300, (1, .52, .14), .7)
    distant_salvo(center, radius, mats, ember)
    return_fire(center, radius, mats, ember)


def valley_materials(mats, sky):
    """Original 16px tiles. Cluster neighboring texels into strata, tufts and ripples."""
    rng = random.Random(814)
    water_tiles = (("stream", (.076, .135, .251), .31), ("run", (.113, .173, .277), .33),
                   ("shallows", (.151, .225, .305), .34), ("shoal", (.175, .269, .325), .36)) if sky else (
                       ("stream", (.075, .30, .44), .2), ("shoal", (.14, .43, .47), .27))
    scree = (("scree", (.236, .205, .227), .91),) if sky else ()
    for key, color, roughness in (
        ("turf", (.205, .32, .12), .84), ("bank", (.39, .26, .16), .88),
        ("shingle", (.56, .5, .39), .89), ("bark", (.22, .13, .08), .88),
        ("needles", (.086, .23, .14), .82), ("fir", (.16, .31, .13), .82),
        ("oak", (.23, .36, .115), .82), ("moss", (.17, .265, .1), .89),
        ("slate", (.35, .34, .37), .84), ("ice", (.82, .88, .96), .68),
        *water_tiles, *scree,
    ):
        water = key in ("stream", "run", "shallows", "shoal")
        if sky:
            color = {"shingle": (.4, .36, .29), "needles": (.049, .125, .076),
                     "oak": (.151, .213, .066), "bank": (.295, .198, .148)}.get(key, color)
        shades = [1.] * 256
        for _ in range(30 if water else 62):
            x, y = rng.randrange(16), rng.randrange(16)
            width = rng.randint(2, 7) if water or key == "slate" else rng.randint(1, 3)
            height = 1 if water else rng.randint(1, 3)
            if key == "bark":
                width, height = 1, rng.randint(3, 10)
            shade = rng.choice((.74, .9, 1.12, 1.45 if water else 1.23))
            for i in range(width):
                for j in range(height):
                    shades[(y+j)%16*16 + (x+i)%16] = shade
        pixels = [(*[min(1., c*shade) for c in color], 1.) for shade in shades]
        if key in ("needles", "oak", "fir"):
            # Small gaps break up opaque leaf silhouettes.
            for i in range(256):
                r, g, b, _ = pixels[i]
                pixels[i] = (r, g, b, 0. if rng.random() < .16 else 1.)
        if key == "ice":
            pixels = [(.83+.1*r, .86+.1*g, .9+.09*b, a) for r,g,b,a in pixels]
        if key == "turf":
            grass = pixels
        if key == "bank":
            fringe = [rng.randrange(10, 14) for _ in range(16)]
            edge = [grass[i] if i//16 >= fringe[i%16] else pixel for i, pixel in enumerate(pixels)]
            mats["sod"] = art.make_voxel_material("Grass fringe", art.make_pixel_image("alpine_sod", edge),
                                                  metallic=0, roughness=.86, bevel_radius=0)
        tile = art.make_pixel_image("alpine_" + key, pixels)
        mats[key] = art.make_voxel_material("Alpine " + key, tile, metallic=0,
                                            roughness=roughness, bevel_radius=0,
                                            bump_strength=.28 if water else .14)
        if key in ("needles", "oak", "fir"):
            tree = mats[key].node_tree
            tex = next(n for n in tree.nodes if n.type == "TEX_IMAGE")
            shader = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
            tree.links.new(tex.outputs["Alpha"], shader.inputs["Alpha"])
        if water:
            shader = next(n for n in mats[key].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            shader.inputs["IOR"].default_value = 1.333


def tree_crown(grid, rng, x, y, ground, conifer=True, *, tiered=False):
    """Layer needles in alternating skirts or build a wider, irregular oak crown."""
    if conifer:
        top = ground + rng.randint(7, 10)
        layers = (2, 2, 0, 2, 1, 0, 1) if tiered else (2, 1, 2, 1, 1, 0, 0)
        leaves = rng.choice(("fir", "needles"))
    else:
        top = ground + rng.randint(5, 7)
        layers = (2, 2, 1, 1)
        leaves = "oak"
    grid.fill(x, x, y, y, ground+1, top-1, "bark")
    for z, span in enumerate(layers, top-len(layers)+1):
        for i in range(-span, span+1):
            for j in range(-span, span+1):
                corner = span and abs(i) == abs(j) == span
                if corner and (conifer or rng.random() < .55):
                    continue
                grid.cells.setdefault((x+i, y+j, z), leaves)
    return top


def sky_islands(mats):
    """Broken rock ledges with a thin sod fringe and separate oak silhouettes."""
    rng = random.Random(371)
    # The three sunward fragments have no visible crowns. The high
    # fragment catches light along a shallow, wide lip.
    islands = (((78, 3, -17), 15, .428, True), ((147, 31, -30), 14, .55, True),
               ((102, 27, -23), 3, .58, True), ((177, 50, -29), 3, .28, True),
               ((123.29, -26.02, -5.39), 5, .29, False), ((126.17, -26.48, -10.89), 3, .31, False),
               ((133.3, -22.22, -10.55), 3, .21, False))
    for center, size, pitch, wooded in islands:
        island = art.VoxelGrid()
        ground = {}
        for x in range(-size, size+1):
            for y in range(-size, size+1):
                edge = size - math.hypot(x, 1.15*y) + .72*math.sin(x*.9) + rng.uniform(-.62, .62)
                if edge <= 0:
                    continue
                top = int(edge > 6 and x > 1) - int(edge < 1.6 and y < 0) + int(y > 2 and x < -6)
                ground[x, y] = top
                base = -round(min(8, 5+edge*.65) + .64*math.sin(x*.83+y*.4))
                if not wooded and size > 3:
                    base = max(base, -3)
                stone = "slate" if (x//3+y//2) % 4 == 0 else "mtn_stone"
                soil = rng.choice((0, 1, 1, 2))
                island.fill(x, x, y, y, base, top-soil-1, stone)
                island.fill(x, x, y, y, top-soil, top-1, "bank")
                island.set(x, y, top, "turf" if rng.random() < .64 else "moss")
        if not wooded:
            trees = ()
        elif size > 5:
            trees = ((-5, 11, 6), (-8, 4, 4), (-2, 1, 8), (-3, -6, 4), (7, -4, 5))
        else:
            trees = ((0, 0, 3),)
        for x, y, height in trees:
            top = ground[x, y] + height
            island.fill(x, x, y, y, ground[x, y]+1, top-1, "bark")
            # Shift the highest cluster by one cell to open the branching silhouette.
            lean = 1 if x % 2 else -1
            for z in range(max(ground[x, y]+2, top-3), top+1):
                span = 1 if z == top or height < 5 else 2
                for dx in range(-span, span+1):
                    for dy in range(-span, span+1):
                        if dx*dx+dy*dy <= span*span + rng.randrange(3):
                            island.cells.setdefault((x+dx, y+dy+(lean if z == top else 0), z), "oak")
        for (x, y), top in ground.items():
            if trees and (x, y, top+1) not in island.cells and rng.random() < .045:
                island.set(x, y, top+1, "oak")
        island.build_object("Sky island", mats, Matrix.Translation(Vector(center)), voxel_size=pitch,
                            side_materials={"turf": "sod", "moss": "sod"})


def pine_terrace(grid, snow, heights, scale):
    """A staggered line of spruce with gaps between the branch tiers."""
    stands = ((38, 31, 6), (41, 32, 7), (44, 33, 9), (47, 32, 8),
              (49.8, 32, 9), (54, 33, 7), (57, 32, 7), (51, 51, 9),
              (63.1, 57, 5), (70.1, 57, 5), (73.5, 57, 5))
    for u, v, height in stands:
        x, y = round(u*scale), round(v*scale)
        snow.cells.pop((x, y, 4*(heights[x, y]+1)), None)
        top = heights[x, y] + height
        grid.fill(x, x, y, y, heights[x, y]+1, top-1, "bark")
        foliage = random.Random(x*31+y)
        for dz, span in ((0, 1), (2, 1), (3, 2), (5, 2)):
            if height-dz < 2:
                continue
            for i in range(-span, span+1):
                for j in range(-span, span+1):
                    if abs(i)+abs(j) > span+(dz != 0) or top-dz <= heights[x+i, y+j]:
                        continue
                    if (x+i, y+j, 4*(top-dz)) in snow.cells:
                        continue
                    if height > 5 and max(abs(i), abs(j)) == 2 and foliage.random() < .19:
                        continue
                    grid.cells.setdefault((x+i, y+j, top-dz), "needles")


def mountains(mats, sky):
    # Work in the camera's horizontal basis. Continue the range past the fog line.
    rng = random.Random(103)
    grid = art.VoxelGrid()
    peaks = (((-48, 71, 20), (61, 52, 15), (66, 58, 18), (53, 49, 15),
              (51, 51, 19), (72, 81, 20), (82, 87, 20), (87, 83, 17),
              (48, 75, 16), (61, 75, 17), (65, 45, 17), (72, 68, 19), (25, 25, 23), (51, 26, 18), (44, 34, 14),
              (34, 70, 16), (45, 67, 18), (-21, 113, 21), (8, 183, 23)) if sky else
             ((-66, 79, 20), (-57, 93, 18), (53, 52, 19), (67, 78, 18), (-23, 109, 21), (8, 183, 18)))
    heights = {}
    banks = {}
    shelves = set()
    # Smaller voxels keep the relief at the same world scale while making room for copses.
    scale = 1.85 if sky else 2.02
    reach = 215 if sky else 196
    for y in range(14, 380 if sky else 350):
        for x in range(-reach, reach+1):
            u, v = x/scale, y/scale
            if sky:
                # Keep the river bend in view between the rudder and lower impact.
                channel = 13*math.sin((v-69)*.088) - 2.4 + 2.8*math.sin(v*.25)
                # Back-project the bend, pool and outlet onto the water plane.
                # Join the distant course upstream of the sunlit terrace.
                if 47 < v < 102:
                    blend = min(1, (v-47)/10, (102-v)/14)
                    bend = -12 + .58*(v-64) + .55*math.sin((v-64)*.43)
                    channel += blend*(bend-channel)
                river = abs(u - channel)
                pool = math.hypot(u+7, (v-75)*.94)
                river = min(river, max(0, pool-5.1))
            else:
                # The river runs across the valley, with two bends below the keel.
                river = abs(v - (143 + 12*math.sin(u*.094) + 6*math.sin(u*.19) + 1.3*math.cos(u*.48)))
            ridge = max(h - math.hypot(u - px, v - py) * .87 for px, py, h in peaks)
            rock = math.sin(u * .45) + math.cos(v * .35) + rng.uniform(-.45, .45)
            if sky:
                relief = max(ridge, min(9, river * .23)) + rock
                if 46 < u < 88 and 39 < v < 76:
                    shelves.add((x, y))
                    # Two snow shelves break sharply above the exposed rock face.
                    crest = min(math.hypot(u-63, v-57), math.hypot(u-73, v-57))
                    lip = 4.61 + .6*math.sin(u*1.7) + .33*math.sin(u*3.9)
                    ledge = 23.95 - .32*crest - 3.85*max(0, crest-lip)
                    relief = max(relief, ledge + .17*rock)
                # The small bare spur and pine bank frame the low incoming missile.
                if 16 < u < 72 and 18 < v < 49:
                    spur = math.hypot(u-30, v-33)
                    spur_height = 24.17 - .37*spur - 1.67*max(0, spur-2)
                    bank = min(math.hypot(u-42, v-32), math.hypot(u-54, v-33))
                    relief = max(relief, spur_height + .23*rock, 17.5 - bank*.58 + .46*rock)
                # The lower pine terrace dips away from the exposed summit.
                if 31 < u < 72 and v < 43:
                    edge = min(1., (u-31)/7, (72-u)/8, (43-v)/6)
                    slope = 13.7 - .4*abs(v-32) + .75*math.sin(u*.36) - .19*max(0, u-49) + .16*rock
                    relief -= edge*max(0, relief-slope)
                if -11 < u < 14 and 33 < v < 69:
                    # An oak rises from the lip of a gravel terrace. Broken
                    # slate steps drop away toward the camera.
                    terrace = math.hypot((u+1)*.73, (v-50)*.79) + .34*math.sin(1.3*v)
                    ledge = 6.4 - max(0, terrace-4.9)*1.05
                    spur = 8.59 - .72*math.hypot(u+.4, v-45.9)
                    # Offset adjoining scree ridges so they catch separate shadows.
                    spur += .69*math.sin(2.4*u + .67*v) + .34*math.cos(v*1.45)
                    relief = max(relief, ledge + .16*rock, spur + .46*rock)
                height = max(1, round(scale * relief))
            else:
                # Low foothills leave the switchback visible below the elevated bow.
                height = max(1, round(scale*(ridge+rock)), round(2+rock+max(0, v-148)*(.55+.26*math.sin(u*.17))))
            if sky and -10 < u < 5 and 39 < v < 59:
                height = min(height, max(1, round((river-3)*2.4)))
            elif sky and -14 < u < 6 and 71 < v < 89 and 3.5 <= river < 9:
                height = max(1, round((river-3)*1.34))
            elif river < (9 if sky else 19):
                height = min(height, max(1, round((river-(3 if sky else 11))*1.3)))
            heights[x, y] = 0 if river < (3.5 if sky else 11.5) else height
            if not heights[x, y]:
                banks[x, y] = river
    valley_materials(mats, sky)
    snow = art.VoxelGrid()
    for (x, y), h in heights.items():
        base = min(heights.get(k, h) for k in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)))
        if not h:
            edge = banks[x, y] - rng.uniform(-.35, .35)
            if sky:
                water = ("stream", "run", "shallows", "shoal")[sum(edge > t for t in (1.15, 2.1, 2.91))]
            else:
                water = "shoal" if edge > 9.8 else "stream"
            grid.set(x, y, 0, water)
            continue
        stone = "slate" if (h//3 + x//9) % 3 else "mtn_stone"
        snowline = 21 if sky else 17
        if sky and y < 70:
            # The lower spur under the shield is bare stone below the snowy range.
            snowline = 27
        if (x, y) in shelves:
            snowline = 22.96
        drift = rng.randint(-2, 2)
        if (x, y) in shelves:
            drift = .63*math.sin(.21*x + .39*y)
        if h > scale*snowline + drift:
            cap = "ice"
        elif h > (16 if sky else 12)*scale or h-base > 3:
            cap = stone
        else:
            cap = "shingle" if h <= 2 else "turf"
        if sky and -8 < x/scale < 6 and 38 < y/scale < 57 and h > 5.5*scale:
            if y/scale < 47.5 + math.sin(x*.7):
                cap = "scree" if (x + 2*y)//3 % 4 else "slate"
            elif math.hypot((x/scale+1)*.86, (y/scale-51)*.76) < 3.67 + .64*math.sin(y*.64):
                cap = "shingle"
        if sky and -12 < x/scale < 5 and 71 < y/scale < 87 and h <= 5:
            cap = "shingle"
        # Snow lingers on the broken upper ledges. Rock remains visible
        # between the drifts and continues into the ravine below the cliff.
        if (x, y) in shelves and h > scale*19.7 and h-base > 1 and (17*x + 31*y + h) % 11 < 3:
            cap = "ice"
        if (sky and 50 + .8*math.sin(y*.45) < x/scale < 74
                and 38 + 1.65*math.sin(x*.2) < y/scale < 54 and h < scale*16):
            cap = "slate" if (x//5 + y//3) % 3 else "bank"
        if (x, y) in shelves and cap == "ice":
            snow.set(x, y, 4*(h+1), "ice")
            cap = "slate"
        if (x, y) in shelves and h-base >= 3:
            for z in range(base+1, h):
                band = (x//2 + y//4 + z//9) % 5
                grid.set(x, y, z, "slate" if band < 2 else "mtn_stone")
        else:
            grid.fill(x, x, y, y, base+1, h-1, stone if h > 14*scale else "bank")
        grid.set(x, y, h, cap)
    # Plant after surfacing. Avoid burying branches in cliffs or growing through neighbors.
    occupied = set()
    if sky:
        # Reserve the bank oaks before scattering the rest of the forest.
        grove = random.Random(5)
        for u, v in ((-6.9, 50.3), (-16.8, 66.7), (-19, 62), (5, 54), (-21.5, 55), (-17, 71)):
            x, y = round(u*scale), round(v*scale)
            if not heights[x, y]:
                raise ValueError("Riverbank oak needs a dry footing")
            crown = tree_crown(grid, grove, x, y, heights[x, y], conifer=False)
            # Drop a few clumps below the squared skirt and fill out one shoulder.
            for i, j, dz in ((-1, -1, -4), (0, -1, -4), (2, 0, -2),
                             (2, -1, -2), (-2, 0, -1), (-2, 1, -1), (-1, -2, -1)):
                grid.cells.setdefault((x+i, y+j, crown+dz), "oak")
            occupied.update((x+i, y+j) for i in range(-4, 5) for j in range(-4, 5))
    for (x, y), h in heights.items():
        if (x, y) in shelves:
            continue
        if sky and ((-12 < x/scale < 6 and 31 < y/scale < 84) or (35 < x/scale < 65 and y/scale < 40)):
            continue
        summit = sky and grid.cells[x, y, h] == "ice" and x > 0 and rng.random() < .023
        if (not summit and grid.cells[x, y, h] != "turf") or y > (218 if sky else 310) or (x, y) in occupied:
            continue
        if sky and (h < 3 or (y < 105 and abs(x) < 34 and rng.random() < .54)):
            continue
        if not sky and (y < 200 or h < 3 or h > 22 or (-111 < x < 40 and y < 273)):
            continue
        forest = math.sin(x*.22) + math.cos(y*.17) + math.sin((x+y)*.12)
        density = (.076 if forest > 0 else .018) if sky else (.032 if forest > 0 else .006)
        if not summit and rng.random() > density:
            continue
        if any(abs(heights.get((x+i,y+j), 0)-h) > (2 if summit else 1) for i,j in ((0,1),(1,0),(-1,0),(0,-1))):
            continue
        tree_crown(grid, rng, x, y, h, h > 13 or rng.random() < .55, tiered=sky)
        space = 3 if sky else 2
        for i in range(-space, space+1):
            for j in range(-space, space+1):
                occupied.add((x+i,y+j))
                if grid.cells.get((x+i,y+j,h)) == "turf" and rng.random() < .6:
                    grid.set(x+i,y+j,h,"moss")
    if sky:
        for u, v in ((-3, 52), (-4, 51), (1, 55), (4, 50), (4, 52), (2, 56)):
            x, y = round(u*scale), round(v*scale)
            grid.set(x, y, heights[x, y]+1, "moss")
        pine_terrace(grid, snow, heights, scale)
    matrix = Matrix.Translation(Vector((0, 0, -76 if sky else -47))) @ Matrix.Rotation(-.8, 4, "Z")
    terrain = grid.build_object("Alpine river", mats, world_matrix=matrix, voxel_size=1.75/scale,
                                side_materials={"turf": "sod", "moss": "sod"})
    if sky:
        # Keep the turf and rock grid intact, then lay shallow snow on exposed tops.
        snow.build_object("Snow shelves", mats, world_matrix=matrix @ Matrix.Diagonal((1, 1, .25, 1)),
                          voxel_size=1.75/scale)
        # Whole-texel offsets break the tiled ripple pattern without changing texel size or direction.
        water = {mats[key] for key in ("stream", "run", "shallows", "shoal")}
        mesh = terrain.data
        indices = {i for i, mat in enumerate(mesh.materials) if mat in water}
        uv = mesh.uv_layers.active.data
        phases = random.Random(701)
        for face in mesh.polygons:
            if face.material_index in indices and face.normal.z > .99:
                offset = Vector((phases.randrange(16)/16, phases.randrange(16)/16))
                for loop in face.loop_indices:
                    uv[loop].uv += offset


def honey_glass(root):
    """Broad amber pools continue across the seven individual sight glass modules."""
    mat = art.solid_material("Amber sight glass", (.012, .003, .0001, 1), .06, .49,
                             emission=(1, .28, .008), emission_strength=1)
    tree = mat.node_tree
    surface = next(node for node in tree.nodes if node.type == "BSDF_PRINCIPLED")
    surface.inputs["Specular IOR Level"].default_value = .16
    surface.inputs["Transmission Weight"].default_value = .11
    coords = tree.nodes.new("ShaderNodeTexCoord")
    coords.object = root
    cloud = tree.nodes.new("ShaderNodeTexNoise")
    cloud.inputs["Scale"].default_value = 2.14
    cloud.inputs["Detail"].default_value = 2.1
    # Quantize the shared object-space field before sampling it to keep the amber pixels aligned.
    snap = tree.nodes.new("ShaderNodeVectorMath")
    snap.operation = "SNAP"
    snap.inputs[1].default_value = (.0625, .0625, .0625)
    tree.links.new(coords.outputs["Object"], snap.inputs[0])
    tree.links.new(snap.outputs["Vector"], cloud.inputs["Vector"])
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements.new(.43).color = (1.05, .31, .011, 1)
    ramp.color_ramp.elements.new(.57).color = (1.42, .51, .0001, 1)
    ramp.color_ramp.elements[0].position = .32
    ramp.color_ramp.elements[0].color = (.78, .173, .012, 1)
    ramp.color_ramp.elements[-1].position = .68
    ramp.color_ramp.elements[-1].color = (1.62, .65, .001, 1)
    ramp.color_ramp.elements.new(.52).color = (1.09, .35, .008, 1)
    tree.links.new(cloud.outputs["Fac"], ramp.inputs["Fac"])
    tree.links.new(ramp.outputs["Color"], surface.inputs["Emission Color"])
    # Share one shader. Use the transverse station to shade the sheltered row
    # without changing the texture scale or baking a camera-space gradient.
    split = tree.nodes.new("ShaderNodeSeparateXYZ")
    tree.links.new(coords.outputs["Object"], split.inputs[0])
    shade = tree.nodes.new("ShaderNodeMapRange")
    shade.clamp = True
    shade.inputs["From Min"].default_value = -5
    shade.inputs["From Max"].default_value = 5
    shade.inputs["To Min"].default_value = 1.1
    shade.inputs["To Max"].default_value = .66
    tree.links.new(split.outputs["Y"], shade.inputs["Value"])
    tree.links.new(shade.outputs["Result"], surface.inputs["Emission Strength"])
    return mat


def painted_plate(name, color, *, trim=False, rolled=0, diagonal=False, fluted=False, wear=0, grain=1, emission_strength=0):
    """Flat 16-pixel faces with a broken highlight and a few clustered wear marks."""
    rng = random.Random(name)
    shades = [[rng.choice((.86, .92, .96, 1, 1.05)) for _ in range(16)] for _ in range(16)]
    for _ in range(18):
        x, y = rng.randrange(1, 13), rng.randrange(1, 15)
        value = rng.choice((.77, .83, 1.07, 1.13))
        shades[y][x:x+3] = [value] * 3
    pixels = []
    for y, row in enumerate(shades):
        for x, shade in enumerate(row):
            shade = 1 + grain*(shade-1)
            if rolled:
                # The exposed hull UV runs aft. A wide rising band catches the key,
                # with a second quieter streak across the shadowed corner.
                stripe = (x+y) % 16
                shade *= 1 + rolled*(.18, .13, .065, 0, -.07, -.12, -.12, -.08,
                                     -.05, 0, .046, .072, .03, -.016, .04, .135)[stripe]
                if y == 0 or x == 15:
                    shade *= .59
                elif y == 15 or x == 0:
                    shade *= 1.36
            elif y == 0 or x == 15:
                shade *= .62
            elif y == 15 or x == 0:
                shade *= 1.19
            elif diagonal and y-x in (0, 1):
                shade *= 1.105 if trim else 1.29
            elif diagonal and y == x-1:
                shade *= .92 if trim else .72
            elif trim and y in (2, 13):
                shade *= .77 if y == 2 else 1.16
            elif not trim and x in (2, 13) and y in (2, 13):
                shade = .52
            if fluted:
                # Repeated narrow grooves cross both risers at the same shaft stations.
                shade *= (.835, .98, 1.07, 1.01)[x % 4]
            if wear:
                # Broken horizontal tooling marks across the steps and scattered pits.
                patina = rng.choice((.71, .85, .93, .97, 1.02, 1.12, 1.19))
                if y in (4, 8, 11) and x % 6 != 1:
                    patina *= 1.23
                shade *= 1 + wear*(patina-1)
            pixels.append((*[min(1, v*shade) for v in color], 1))
    return art.make_voxel_material(name, art.make_pixel_image(name, pixels), metallic=0,
                                   emission_strength=emission_strength, roughness=.86, bevel_radius=0, bump_strength=0)


def apply_block_finish(root):
    """Keep the ship's pixel art readable under the sunset key and local lights."""
    materials = {mat for obj in root.children_recursive if obj.type == "MESH"
                 for mat in obj.data.materials}
    for material in materials:
        nodes = material.node_tree.nodes
        shader = next(node for node in nodes if node.type == "BSDF_PRINCIPLED")
        shader.inputs["Metallic"].default_value = 0
        shader.inputs["Roughness"].default_value = .86
        shader.inputs["Specular IOR Level"].default_value = .14
        for node in list(nodes):
            if node.type in {"BEVEL", "BUMP"}:
                nodes.remove(node)


def sky_clouds(mats):
    """Stepped sunset shelves. Centers come from sightlines at several altitudes."""
    mats["cloud edge"] = art.solid_material("Peach rim", (.55, .37, .29, 1), roughness=.98,
                                            emission=(.62, .4, .28), emission_strength=.72)
    # All spans on a level share a grid, including the elbows. X and Y bounds
    # are inclusive. The far banks sit behind the uppermost crossing.
    for height, banks in (
        (24.5, (
            (-19, -9, -6, 0), (-13, 4, -4, -1), (-6, 2, 0, 5), (0, 8, 2, 4),
            (4, 12, -2, 1), (8, 13, -7, 0), (2, 10, -10, -8), (5, 12, -14, -11),
            (-2, 5, -18, -16), (1, 6, -16, -14), (11, 18, 3, 5), (16, 21, 5, 8),
            (-22, -15, 7, 12), (-14, -9, 9, 12), (-10, -6, 12, 15),
            (-4, 10, 36, 41), (7, 18, 33, 38), (15, 24, 36, 40), (18, 28, 41, 45),
            (1, 8, 49, 54), (4, 13, 54, 60), (11, 19, 52, 55),
            (25, 39, 86, 92), (28, 34, 93, 97), (60, 84, 200, 207),
            (38, 45, 61, 66), (43, 51, 65, 69), (52, 65, 58, 66), (61, 75, 61, 64),
            (0, 7, -33, -30), (6, 13, -31, -28), (6, 8, -27, -26),
            (24, 32, -39, -31), (29, 36, -34, -25), (34, 37, -30, -24),
            (68, 76, -34, -23), (74, 79, -25, -18), (73, 81, -16, -14),
            (112, 120, -29, -18), (115, 124, -22, -16), (144, 154, -31, -19),
        )),
        (32, (
            (90, 108, 18, 25), (104, 113, 9, 19), (107, 120, 10, 16),
            (117, 128, 14, 16), (117, 122, 7, 13), (135, 151, 25, 37),
            (98, 121, 94, 103), (114, 132, 90, 96), (254, 285, 157, 182),
        )),
    ):
        grid = art.VoxelGrid()
        for x0, x1, y0, y1 in banks:
            grid.fill(x0, x1, y0, y1, 0, 0, "cloud_low")
        obj = grid.build_object("Cloud shelf", mats, side_materials={"cloud_low": "cloud edge"})
        obj.location.z = height
        obj.scale.z = .64 if height == 24.5 else 1.28


def solar_rays(world, halo, sunset):
    """Add a compact bright center and angular variation to the world background."""
    # Sample along radial lines from the solar direction in world space.
    dot = next(n for n in world.nodes if n.bl_idname == "ShaderNodeVectorMath" and n.operation == "DOT_PRODUCT")
    tangent = world.nodes.new("ShaderNodeVectorMath")
    tangent.operation = "CROSS_PRODUCT"
    world.links.new(dot.inputs[0].links[0].from_socket, tangent.inputs[0])
    tangent.inputs[1].default_value = dot.inputs[1].default_value
    unit = world.nodes.new("ShaderNodeVectorMath")
    unit.operation = "NORMALIZE"
    world.links.new(tangent.outputs[0], unit.inputs[0])
    streak = world.nodes.new("ShaderNodeTexNoise")
    streak.inputs["Scale"].default_value = 14
    streak.inputs["Detail"].default_value = 1
    world.links.new(unit.outputs[0], streak.inputs["Vector"])
    light = world.nodes.new("ShaderNodeMapRange")
    light.inputs["From Min"].default_value = .31
    light.inputs["From Max"].default_value = .69
    light.inputs["To Min"].default_value = .58
    world.links.new(streak.outputs["Fac"], light.inputs["Value"])
    shafts = world.nodes.new("ShaderNodeMath")
    shafts.operation = "MULTIPLY"
    world.links.new(halo.outputs[0], shafts.inputs[0])
    world.links.new(light.outputs[0], shafts.inputs[1])
    world.links.new(shafts.outputs[0], sunset.inputs["Factor"])
    # A compact disc in the same world direction as the broad orange aureole.
    # Use the unclipped directional cosine to keep daylight off the dark fleet.
    cosine = dot.outputs["Value"]
    core = world.nodes.new("ShaderNodeMapRange")
    core.interpolation_type = "SMOOTHERSTEP"
    core.inputs["From Min"].default_value = .9987
    core.inputs["From Max"].default_value = .99999
    world.links.new(cosine, core.inputs["Value"])
    disc = world.nodes.new("ShaderNodeMix")
    disc.data_type = "RGBA"
    disc.blend_type = "ADD"
    disc.inputs["B"].default_value = (14, 10.4, .01, 1)
    world.links.new(core.outputs["Result"], disc.inputs["Factor"])
    world.links.new(sunset.outputs["Result"], disc.inputs["A"])
    return disc.outputs["Result"]


def render_ship(shot, args, output_dir):
    sky = shot == "skybattle"
    sun = (1, .089, -.005) if sky else (1, .53, .039)
    mats = art.prepare_cinematic_scene(args.samples, args.width, args.height, sun_direction=sun, sunset=True)
    scene = bpy.context.scene
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = -.8
    bpy.data.objects["StormSkyFill"].data.energy = 2.1
    if sky:
        # Rake across the quarter panels from the bright side of the sky.
        # The visible horizon stays low while the key clears the forward deck.
        key = bpy.data.objects["SunsetKeySun"]
        key.rotation_euler = Vector((-1, .58, -.46)).to_track_quat("-Z", "Y").to_euler()
        key.data.angle = math.radians(4)
        # Lift the visible faces of the engine and accelerator, keeping the keel dark.
        art.add_point_light("Copper bounce", Vector((-6, -16, -1)), 1280, (1, .74, .48), 5)
        art.add_point_light("Cleat bounce", Vector((-21.93, 1.31, 6.1)), 870, (1, .64, .37), 1.2)
        art.add_point_light("Bow skylight", Vector((18, -.7, 5.1)), 3130, (.33, .84, 1), 1.9)
        art.add_point_light("Deck reflection", Vector((14, -.8, 5.25)), 1730, (1, .73, .46), 2.2)
        art.add_point_light("Locker bounce", Vector((-17.75, -2.8, 6.1)), 720, (1, .71, .45), 1.8)
        art.add_point_light("Vent bounce", Vector((-24, -3, 3)), 550, (.86, .78, .76), 3)
        art.add_point_light("Engine glint", Vector((-6, -17, 5)), 1750, (1, .78, .56), 5)
        art.add_point_light("Deck lantern fill", Vector((-11, -5, 6.6)), 1110, (1, .71, .48), 2.8)
        art.add_point_light("Breech glint", Vector((-13, -6, 12)), 2580, (1, .9, .6), 2.5)
        art.add_point_light("Transom bounce", Vector((-16, -10, 5)), 1720, (1, .63, .35), 3)
        art.add_point_light("Chine bounce", Vector((-14, -8, -3.4)), 370, (1, .72, .51), 3.5)
        art.add_point_light("Valve glint", Vector((-5, -9, 6)), 1280, (1, .77, .52), 3)
        bpy.data.objects["SunsetKeySun"].data.energy = 7.2
        world = scene.world.node_tree
        # Keep the solar core compact so the distant fleet reads against amber sky.
        halo = next(n for n in world.nodes if n.type == "MATH" and n.operation == "POWER")
        halo.inputs[1].default_value = 3.6
        # Place the gold band behind the target fleet and cool the sky at frame left.
        for node in world.nodes:
            if node.type == "MAP_RANGE" and node.inputs["Value"].links[0].from_socket.name == "X":
                node.inputs["From Min"].default_value = .48
                node.inputs["From Max"].default_value = .99
        gradient = next(n for n in world.nodes if n.type == "MIX" and n.blend_type == "MIX"
                        and n.inputs["Factor"].is_linked)
        for slot, colors in (("A", ((.064, .073, .158), (.041, .06, .153), (.032, .044, .101))),
                             ("B", ((.72, .32, .009), (3.27, 1.54, .019), (.22, .155, .165)))):
            palette = gradient.inputs[slot].links[0].from_node.color_ramp
            for stop, color in zip(palette.elements, colors):
                stop.color = (*color, 1)
        gradient.outputs["Result"].links[0].to_node.inputs["Factor"].default_value = .46
        sunset = next(n for n in world.nodes if n.type == "MIX" and n.blend_type == "ADD")
        sunset.inputs["B"].default_value = (6.7, 3.62, .001, 1)
        mats["cloud_low"] = art.solid_material("Cloud shelf", (.32, .19, .14, 1), roughness=.95,
                                               emission=(.23, .115, .095), emission_strength=.43)
        # Cool the high sky above the amber horizon, including the gaps in the banks.
        altitude = world.nodes.new("ShaderNodeMapRange")
        altitude.inputs["From Min"].default_value = .015
        altitude.inputs["From Max"].default_value = .165
        altitude.inputs["To Max"].default_value = .96
        coords = next(node for node in world.nodes if node.bl_idname == "ShaderNodeSeparateXYZ")
        world.links.new(coords.outputs["Z"], altitude.inputs["Value"])
        upper = world.nodes.new("ShaderNodeMix")
        upper.data_type = "RGBA"
        upper.inputs["B"].default_value = (.083, .095, .16, 1)
        background = next(node for node in world.nodes if node.bl_idname == "ShaderNodeBackground")
        world.links.new(solar_rays(world, halo, sunset), upper.inputs["A"])
        world.links.new(altitude.outputs["Result"], upper.inputs["Factor"])
        world.links.new(upper.outputs["Result"], background.inputs["Color"])
        cloud = next(node for node in world.nodes if node.type == "TEX_NOISE")
        ramp = cloud.outputs["Fac"].links[0].to_node.color_ramp
        for stop, color in zip(ramp.elements, ((.026, .04, .103), (.066, .06, .113),
                                               (.2, .13, .085), (.36, .19, .055))):
            stop.color = (*color, 1)
    else:
        ring = next(node for node in mats["plasma"].node_tree.nodes if node.type == "BSDF_PRINCIPLED")
        ring.inputs["Emission Strength"].default_value = 3.1
        # Backlit storm layers sit above the low amber cloud deck.
        world = bpy.context.scene.world.node_tree
        cloud = next(node for node in world.nodes if node.type == "TEX_NOISE")
        sunset = next(n for n in world.nodes if n.type == "MIX" and n.blend_type == "ADD")
        sunset.inputs["B"].default_value = (3.7, 1.3, .18, 1)
        # Retain dark weather on the left through the low cloud layer.
        for node in world.nodes:
            if node.type == "MAP_RANGE" and node.inputs["From Min"].default_value < 0:
                if node.inputs["Value"].links[0].from_socket.name == "X":
                    node.inputs["From Min"].default_value = .15
                    node.inputs["From Max"].default_value = .97
        # Tint the low sky independently of the solar disc and the clouds above it.
        sky_mix = next(n for n in world.nodes if n.type == "MIX" and n.blend_type == "MIX"
                       and n.inputs["Factor"].is_linked and n.inputs["Factor"].links[0].from_node.type == "MAP_RANGE")
        for slot, colors in (("A", ((.24, .106, .092), (.125, .064, .079), (.027, .035, .079))),
                             ("B", ((.64, .265, .083), (1.4, .51, .085), (.21, .16, .22)))):
            palette = sky_mix.inputs[slot].links[0].from_node.color_ramp
            for stop, color in zip(palette.elements, colors):
                stop.color = (*color, 1)
        cloud.inputs["Scale"].default_value = 5.1
        cloud.inputs["Roughness"].default_value = .58
        cloud.inputs["Distortion"].default_value = .26
        cloud_mix = cloud.outputs["Fac"].links[0].to_node.outputs["Color"].links[0].to_node
        cloud_mix.inputs["Factor"].default_value = .97
        ramp = cloud.outputs["Fac"].links[0].to_node.color_ramp
        for element, position, color in zip(ramp.elements, (.39, .51, .603, .71),
                                            ((.004, .011, .032), (.033, .062, .135),
                                             (.175, .067, .06), (1.26, .355, .083))):
            element.position = position
            element.color = (*color, 1)
    mats["soot"] = art.make_volumetric_smoke_material("Coal", (.235, .208, .18) if sky else (.245, .26, .325),
                                                        .4 if sky else .43, 3.4 if sky else 5.6)
    mats["steam"] = art.make_volumetric_smoke_material(
        "Steam", (.86, .85, .84) if sky else (.53, .56, .61), .54 if sky else 1.08, 5.7 if sky else 5.9)
    mats["vapor"] = art.make_translucent_energy_material("Pressure", (1, .87, .73), 1.2, .012, .103 if sky else .148)
    mats["pink"] = art.solid_material("Strontium", (1, .02, .45, 1), emission=(1, .02, .47), emission_strength=8 if sky else 22)
    # Tame the brightest cyan and orange highlights after bloom.
    if hasattr(bpy.context.scene, "compositing_node_group"):
        tree = bpy.context.scene.compositing_node_group
        output = next(node for node in tree.nodes if node.type == "GROUP_OUTPUT")
        image = output.inputs["Image"].links[0].from_socket
        if sky:
            glare = next(node for node in tree.nodes if node.type == "GLARE")
            glare.inputs["Threshold"].default_value = .91
            glare.inputs["Strength"].default_value = .96
            glare.inputs["Size"].default_value = .78
        saturation = tree.nodes.new("CompositorNodeHueSat")
        if sky:
            # Warm the bright solar halo without pushing the gold breech into orange.
            channels = tree.nodes.new("CompositorNodeSeparateColor")
            tree.links.new(image, channels.inputs["Image"])
            warmth = tree.nodes.new("ShaderNodeMath")
            warmth.operation = "SUBTRACT"
            tree.links.new(channels.outputs["Red"], warmth.inputs[0])
            tree.links.new(channels.outputs["Blue"], warmth.inputs[1])
            grade = tree.nodes.new("ShaderNodeMapRange")
            grade.label = "Sunset saturation"
            grade.clamp = True
            grade.inputs["From Min"].default_value = 1.1
            grade.inputs["From Max"].default_value = 5
            grade.inputs["To Min"].default_value = .947
            grade.inputs["To Max"].default_value = 1.29
            tree.links.new(warmth.outputs[0], grade.inputs["Value"])
            tree.links.new(grade.outputs[0], saturation.inputs["Saturation"])
        else:
            saturation.inputs["Saturation"].default_value = .949
        tree.links.new(image, saturation.inputs["Image"])
        tree.links.new(saturation.outputs["Image"], output.inputs["Image"])
    mats["wire"] = art.solid_material("Winding wire", (.34, .071, .026, 1), .5, .38)
    mats["pilot"] = art.solid_material("Pilot light", (.02, .36, .48, 1),
                                       emission=(.085, .78, 1), emission_strength=4.5)
    mats["wick"] = art.solid_material("Ember", (.65, .077, .002, 1),
                                      emission=(1, .143, .003), emission_strength=4.8)
    ship = Ship(shot, mats)
    if sky:
        mats["stack vapor"] = art.make_volumetric_smoke_material("Boiler steam", (.82, .82, .85), 1.06, 6.9)
        mats["nose rim"] = art.solid_material("Weathered nose iron", (.125, .094, .075, 1), roughness=.91,
                                               emission=(.25, .17, .11), emission_strength=.088)
        mats["seeker"] = art.solid_material("Smoked seeker", (.018, .012, .009, 1), roughness=.89)
        mats["jacket"] = painted_plate("Ivory rocket jacket", (.78, .70, .605), trim=True,
                                       emission_strength=.24)
        mats["core"] = art.solid_material("Hot motor", (1, .65, .45, 1),
                                          emission=(1, .67, .48), emission_strength=14)
        mats["flare"] = art.solid_material("Amber exhaust", (1, .37, .02, 1),
                                           emission=(1, .34, .016), emission_strength=9)
        mats["wake"] = art.solid_material("Ash", (.368, .33, .31, .51), roughness=.97,
                                          emission=(.29, .233, .223), emission_strength=.32)
        mats["silver"] = art.solid_material("Silver ash", (.63, .57, .55, .49), roughness=.99,
                                             emission=(.36, .29, .32), emission_strength=.47)
        mats["warm rose"] = art.solid_material("Incandescent rose", (.72, .24, .39, .54), roughness=.94,
                                                emission=(1, .05, .36), emission_strength=1.02)
        mats["white jet"] = art.solid_material("White jet", (1, .58, .56, 1),
                                                emission=(1, .47, .54), emission_strength=17)
        mats["gold spark"] = art.solid_material("Motor spark", (1, .61, .11, 1),
                                                 emission=(1, .65, .116), emission_strength=4.7)
        mats["gold ash"] = art.solid_material("Gold ash", (.81, .55, .28, .51), roughness=.98,
                                               emission=(1, .42, .063), emission_strength=1.14)
        mats["pearl"] = art.solid_material("Pearl ash", (.83, .71, .58, .53), roughness=.98,
                                            emission=(.55, .37, .26), emission_strength=.43)
        mats["dispersed"] = art.solid_material("Dispersed ash", (.43, .34, .25, .095), roughness=.99,
                                                emission=(.34, .23, .16), emission_strength=.37)
        mats["thin ash"] = art.solid_material("Thin ash", (.42, .36, .28, .175), roughness=.99,
                                               emission=(.28, .22, .13), emission_strength=.24)
        mats["cinder"] = art.solid_material("Shadow ash", (.30, .26, .28, .49), roughness=.99)
        mats["rose"] = art.solid_material("Cooling rose", (.4, .12, .24, .53), roughness=.9,
                                           emission=(1, .06, .44), emission_strength=.43)
        mats["apricot"] = art.solid_material("Cooling orange", (.84, .37, .12, .68), roughness=.9,
                                              emission=(1, .3, .035), emission_strength=.88)
        mats["rose ash"] = art.solid_material("Rose ash", (.69, .27, .39, .47), roughness=.94,
                                               emission=(.93, .12, .39), emission_strength=.43)
        mats["honey ash"] = art.solid_material("Amber ash", (.66, .38, .24, .49), roughness=.94,
                                                emission=(.9, .36, .14), emission_strength=.32)
        mats["ash"] = art.solid_material("Sunlit ash", (.72, .64, .58, .42), roughness=.97)
        # The coolant block has copper corners. A continuous inset needs its own tile.
        guide = []
        for y in range(16):
            for x in range(16):
                value = (.76 if y in (0, 1, 14, 15) else .94) + .055*((x+2*y) % 3)
                guide.append((.41*value, .97*value, .96*value, 1))
        mats["guide"] = art.make_voxel_material("Cyan conductor", art.make_pixel_image("Guide crystal", guide),
                                               metallic=0, emission_strength=1.81, bevel_radius=0, bump_strength=0)
        mats["tarnish"] = painted_plate("Tarnished gold", (.391, .255, .032), trim=True)
        mats["oxide"] = painted_plate("Oxidized clamp iron", (.29, .17, .086))
        mats["sight glass"] = art.solid_material("Sea glass", (.17, .42, .32, 1),
                                                emission=(.31, .51, .28), emission_strength=.29)
        mats["sight amber"] = art.solid_material("Amber glass", (.65, .345, .045, 1),
                                                emission=(1, .57, .064), emission_strength=.41)
        # Faceted cyan window with a brighter vertical core, visible on the rear cap.
        window = []
        for y in range(16):
            for x in range(16):
                core = 7 <= x <= 9 and 1 <= y <= 14
                shade = .72 if min(x, y, 15-x, 15-y) < 2 else 1
                window.append((.03 if core else .012, shade*(1 if core else .72), shade*(1 if core else .8), 1))
        mats["rear lamp"] = art.make_voxel_material("Rear pilot light", art.make_pixel_image("Pilot window", window),
                                                    metallic=0, emission_strength=.43, bevel_radius=0, bump_strength=0)
        mats["rim iron"] = painted_plate("Raised closure lips", (.304, .296, .329), trim=True, grain=.33)
        mats["iron"] = painted_plate("Blackened hull iron", (.192, .18, .205), rolled=.39, grain=.38)
        mats["rim copper"] = painted_plate("Rolled copper", (.58, .271, .184), trim=True)
        mats["coil copper"] = painted_plate("Winding copper", (.296, .091, .047), trim=True)
        mats["drive highlight"] = painted_plate("Gilt seams", (.786, .642, .255), trim=True, grain=.33)
        mats["ember"] = painted_plate("Amber indicator", (.953, .485, .147), emission_strength=.68)
        mats["enamel"] = painted_plate("Blue grey enamel", (.403, .454, .44), trim=True)
        mats["drive gold"] = painted_plate("Drive gold", (.648, .458, .036), trim=True, wear=.22, grain=.33)
        mats["cut gold"] = painted_plate("Saddle cut edge", (.273, .183, .109), trim=True)
        mats["tread gold"] = painted_plate("Saddle tread", (.563, .392, .04), trim=True, wear=.29, grain=.33)
        mats["fluted gold"] = painted_plate("Fluted drive gold", (.935, .694, .165), fluted=True, grain=.33)
        mats["upper gold"] = painted_plate("Upper drive gold", (.675, .494, .044), fluted=True, grain=.33)
        mats["trim light"] = painted_plate("Trim diffuser", (.466, .53, .428), emission_strength=.97)
        mats["pod copper"] = painted_plate("Weathered drive copper", (.442, .263, .174), trim=True)
        mats["bearing steel"] = painted_plate("Bearing steel", (.423, .397, .383), trim=True, grain=.33)
        mats["edge steel"] = painted_plate("Polished steel", (.533, .493, .455), trim=True, grain=.33)
        mats["paddle"] = painted_plate("Paddle iron", (.322, .299, .337))
        mats["saddle"] = painted_plate("Turbine brass", (.70, .525, .205), trim=True)
        mats["copper"] = painted_plate("Hammered copper", (.50, .25, .16), trim=True)
        mats["breech gold"] = painted_plate("Breech gold", (.61, .421, .008), trim=True, wear=.26, grain=.33)
        mats["gold"] = painted_plate("Collar gold", (.644, .47, .012), trim=True, wear=.26, grain=.33)
        mats["bronze"] = painted_plate("Cast bronze", (.50, .34, .175))
        mats["red"] = painted_plate("Annealed copper", (.571, .248, .171), trim=True)
        mats["grate"] = art.solid_material("Vent shadow", (.003, .004, .007, 1))
        mats["stern steel"] = painted_plate("Transom steel", (.207, .165, .15), rolled=.48, grain=.41)
        mats["stern belt"] = painted_plate("Transom brass", (.46, .32, .104), rolled=1, grain=.28)
        mats["waist steel"] = painted_plate("Warm hull steel", (.244, .212, .198), rolled=.43, grain=.46)
        mats["stack iron"] = painted_plate("Flue iron", (.362, .344, .357), rolled=.29, grain=.3)
        mats["pewter"] = painted_plate("Stove plates", (.311, .272, .251), rolled=.46, grain=.33)
        mats["gunmetal"] = painted_plate("Cradle iron", (.245, .22, .205), grain=.33)
        mats["brass"] = painted_plate("Gear brass", (.52, .365, .194))
        mats["gauge"] = art.solid_material("Sight markings", (.01, .13, .15, 1),
                                           emission=(.026, .39, .43), emission_strength=.84)
        grain = []
        for i in range(256):
            shade = .46 if i//16 in (0, 15) else 1 + .13*math.sin(i//16*7+i*.14)
            grain.append((.247*shade, .138*shade, .074*shade, 1))
        mats["plank"] = art.make_voxel_material("Quarterdeck oak", art.make_pixel_image("Quarterdeck grain", grain),
                                                metallic=0, roughness=.84, bevel_radius=.012)
        mats["dark oak"] = painted_plate("Shaded oak", (.108, .048, .028), trim=True)
        mats["skeg"] = painted_plate("Keel oak", (.213, .113, .068), trim=True)
        mats["heartwood"] = painted_plate("Fresh oak", (.53, .35, .21), trim=True)
        mats["oxblood"] = painted_plate("Darkened copper", (.316, .151, .112), trim=True)
        mats["oak cap"] = painted_plate("Oak rail cap", (.365, .237, .132), trim=True)
        mats["belt"] = painted_plate("Belt brass", (.549, .41, .146), rolled=1, grain=.24)
        gun = build_skyship(ship)
        apply_block_finish(ship.root)
        sky_fire(gun, mats)
        # Reverse angle on the full-length target. Keep Sky Duel active for the banner.
        art.make_camera("Battleship Strike", BATTLESHIP_BOW + Vector((-17, -27.3, 5.2)),
                        BATTLESHIP_BOW + Vector((15, 2.7, .2)), 32)
        art.make_camera("Sky Duel", Vector((-36, -43, 18)), Vector((17.8, 0, 4.25)), 27.25)
    else:
        mats["iron"] = painted_plate("Citadel iron", (.221, .205, .225))
        mats["andesite"] = painted_plate("Bilge andesite", (.274, .263, .269))
        mats["gold"] = painted_plate("Recoil gold", (.652, .465, .012), trim=True, grain=.36)
        mats["bronze"] = painted_plate("Cast bronze", (.48, .357, .219), diagonal=True)
        mats["brass"] = painted_plate("Gantry brass", (.53, .386, .222))
        mats["red"] = painted_plate("Annealed copper", (.396, .146, .104), trim=True)
        mats["copper"] = painted_plate("Steam copper", (.435, .18, .121), trim=True)
        mats["gunmetal"] = painted_plate("Gallery tiles", (.26, .237, .21))
        mats["pilot light"] = art.solid_material("Pilot lamp", (.35, .19, .08, 1),
                                                  emission=(1, .39, .08), emission_strength=1.53)
        mats["glass"] = art.solid_material("Bridge glass", (.025, .054, .071, 1))
        # The iron cages supply the diamonds. A second cross on the bright face
        # split each lamp into four white panes at delivery size.
        pane = []
        for y in range(16):
            for x in range(16):
                rim = min(x, 15-x, y, 15-y)
                pane.append((.14, .071, .034, 1) if rim < 2 else
                            (1, .64 + .045*math.sin(x*7+y), .081, 1))
        mats["lamp"] = art.make_voxel_material("Amber pane", art.make_pixel_image("Hot glass", pane),
                                               metallic=0, roughness=.86, emission_strength=2.8)
        # The upper pair sits behind a smokier pane than the two bilge lamps.
        smoked = [(r*.72, g*.52, b*.42, a) for r, g, b, a in pane]
        mats["inset"] = art.make_voxel_material("Recessed amber pane", art.make_pixel_image("Smoked glass", smoked),
                                                metallic=0, roughness=.86, emission_strength=.09)
        light = next(node for node in mats["lantern"].node_tree.nodes if node.type == "BSDF_PRINCIPLED")
        light.inputs["Emission Strength"].default_value = 2.1
        mats["vent flame"] = art.make_volumetric_fireball_material("Furnace plume", 204, .15, 3.2)
        mats["damper"] = honey_glass(ship.root)
        mouths, axis = build_siege(ship)
        apply_block_finish(ship.root)
        siege_fire(mouths, axis, mats)
        art.make_camera("Siege", Vector((-37.66, -29.45, -1)), Vector((-9.83, 0, 8.23)), 24.23)
    ship.check_clearance(sky)
    if not sky:
        ship.check_hoists()
    # Long reflections pick out the ribs and the bevels of the dark iron.
    for name, position, aim, watts, size, color in (
        ("Copper rim", (3, 9, 16), (-3, 0, 4), 21400, (24, 3), (1, .48, .19)),
        ("Skylight", (-14, -20, 19), (-6, 0, 4), 6800, (25, 9), (.73, .71, .84)),
        ("Sunset bounce", (-9, -16, -5), (0, 0, 0), 3700, (18, 4), (1, .54, .31)),
        ("Deck rake", (-22, -6, 12), (2, 0, 6), 2550, (9, 3), (1, .72, .46)),
    ):
        data = bpy.data.lights.new(name, "AREA")
        data.shape = "RECTANGLE"
        data.size, data.size_y = size
        if sky:
            watts *= {"Copper rim": .56, "Skylight": .58, "Sunset bounce": .18, "Deck rake": .4}[name]
        data.energy, data.color = watts, color
        lamp = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(lamp)
        lamp.location = position
        lamp.rotation_euler = (Vector(aim) - lamp.location).to_track_quat("-Z", "Y").to_euler()
    if sky:
        art.add_point_light("Transom sky", Vector((-21, -8, 3.8)), 280, (1, .72, .52), 4)
        art.add_point_light("Valley reflection", Vector((-13.6, -6.8, -6.2)), 470, (1, .88, .76), 3.6)
        art.add_point_light("Walkway bounce", Vector((-11.6, -9, 3.45)), 1340, (1, .58, .33), 2.7)
        art.add_point_light("Wheel spill", Vector((.35, -9.96, 1.28)), 1160, (1, .57, .29), 2.3)
        art.add_point_light("Port bounce", Vector((10.1, -8, 2.35)), 3800, (1, .68, .44), 3.75)
        art.add_point_light("Propeller rim", Vector((-5, -9, 1.7)), 270, (1, .79, .61), 1.7)
        art.add_point_light("Collar reflection", Vector((8, -10, 11)), 2400, (1, .86, .6), 6)
        art.add_point_light("Stem glint", Vector((26, -4, 5.1)), 2450, (1, .84, .64), 3)
        art.add_point_light("Bow reflection", Vector((19, -9, 3)), 7300, (1, .84, .66), 5)
        art.add_point_light("Chase glint", Vector((9, -4, 6.5)), 1750, (1, .71, .37), 2.4)
        art.add_point_light("Foredeck rake", Vector((16, -2, 5.4)), 3200, (1, .79, .51), 2.8)
    else:
        # Staggered warm haze behind the gantry separates the tower and the distant ridge.
        haze = art.make_volumetric_smoke_material("Sunlit haze", (.73, .64, .59), .18, 3.8)
        for x, y, z in ((13, -5, 6), (33, 4, -3), (44, -6, -3)):
            puff("Drift", (x, y, z), (7, 4, 4), haze)
        art.add_point_light("Horizon amber", Vector((3, 73, 8)), 65000, (1, .31, .065), 14)
        art.add_point_light("Cloud break", Vector((26, 39, 24)), 447000, (1, .39, .12), 12)
        art.add_point_light("Stern rim", Vector((65, 1, 8)), 11000, (1, .62, .32), 8)
        puff("Stern wash", (53, -10, 1), (14, 4, 6), haze)
        art.add_point_light("Stern air", Vector((54, -11, 6)), 18200, (1, .66, .46), 11)
        art.add_point_light("Bridge air", Vector((33, -8, 9)), 6800, (1, .66, .46), 7)
        art.add_point_light("Keel fill", Vector((-7, -17, -6)), 5100, (.7, .78, 1), 9)
        art.add_point_light("Loading shelf", Vector((15, -10, 5)), 995, (1, .91, .63), 2)
        art.add_point_light("Breech edge", Vector((-1, -8, 12)), 890, (1, .74, .49), 2)
        art.add_point_light("Receiver rake", Vector((-7, -7, 6)), 740, (1, .62, .31), 3)
        art.add_point_light("Bow rake", Vector((-14, -11, 6)), 1900, (1, .71, .46), 4)
        mist = art.make_volumetric_smoke_material("Crane mist", (.55, .47, .41), .075, 4.6)
        for pos in ((26, -7, 7), (37, -6, 8), (24, -10, 6)):
            puff("Low bridge mist", pos, (7, 4, 4), mist)
        puff("Far fork smoke", (13.6, 10.2, 19.12), (5.6, 3.7, 3.81), mist)
        puff("Bridge veil", (24, -3.1, 11.8), (6.8, 6.7, 8.7), mist)
        puff("Mast veil", (33, 1.8, 22), (4, 3.2, 4.8), mist)
        puff("Top gallery mist", (30, -1.4, 17.4), (4, 4.8, 5.1), mist)
        art.add_point_light("Pilot fill", Vector((32, -3, 15)), 890, (1, .76, .57), 5.1)
        art.add_point_light("Sling glint", Vector((16, 1.3, 18)), 1810, (1, .84, .52), 2.4)
        art.add_point_light("Crosshead rake", Vector((12, -4, 21)), 1580, (1, .85, .67), 5)
        art.add_point_light("Far post rim", Vector((16, 12, 23)), 2360, (1, .73, .55), 4)
        art.add_point_light("Gantry glint", Vector((15, -15, 10)), 2430, (1, .73, .44), 4)
        art.add_point_light("Valley sun", Vector((71, 54, -5)), 370000, (1, .56, .24), 24)
    mountains(mats, sky)
    mist = bpy.data.materials.new("Mountain air")
    tree = art.ensure_nodes(mist)
    tree.nodes.clear()
    scatter = tree.nodes.new("ShaderNodeVolumeScatter")
    scatter.inputs["Density"].default_value = .00085 if sky else .00071
    scatter.inputs["Anisotropy"].default_value = .48 if sky else .32
    scatter.inputs["Color"].default_value = (.99, .675, .39, 1) if sky else (.76, .62, .59, 1)
    tree.links.new(scatter.outputs[0], tree.nodes.new("ShaderNodeOutputMaterial").inputs["Volume"])
    if sky:
        # Sunlit valley air starts behind the fighting deck.
        veil = bpy.data.materials.new("Amber distance")
        haze_nodes = art.ensure_nodes(veil)
        haze_nodes.nodes.clear()
        fog = haze_nodes.nodes.new("ShaderNodeVolumePrincipled")
        fog.inputs["Color"].default_value = (1, .684, .476, 1)
        fog.inputs["Anisotropy"].default_value = .42
        position = haze_nodes.nodes.new("ShaderNodeTexCoord")
        separate = haze_nodes.nodes.new("ShaderNodeSeparateXYZ")
        haze_nodes.links.new(position.outputs["Generated"], separate.inputs[0])
        # Thin the veil below the distant ridgeline to preserve the valley floor.
        # Leave clearer air above the valley inversion at fleet altitude.
        ceiling = haze_nodes.nodes.new("ShaderNodeMapRange")
        ceiling.inputs["From Min"].default_value = .76
        ceiling.inputs["From Max"].default_value = .87
        ceiling.inputs["To Max"].default_value = .36
        ceiling.inputs["To Min"].default_value = 1
        haze_nodes.links.new(separate.outputs["Z"], ceiling.inputs["Value"])
        # The deeper bank behind the fleet still catches the setting sun.
        bank = haze_nodes.nodes.new("ShaderNodeMapRange")
        bank.inputs["From Min"].default_value = .51
        bank.inputs["From Max"].default_value = .71
        haze_nodes.links.new(separate.outputs["Y"], bank.inputs["Value"])
        haze_nodes.links.new(ceiling.outputs[0], bank.inputs["To Min"])
        # Clear the first ridge below the inversion. Keep the sunward air
        # behind it so the summit trees silhouette against the next valley.
        falloff = haze_nodes.nodes.new("ShaderNodeVectorMath")
        falloff.operation = "DISTANCE"
        haze_nodes.links.new(position.outputs["Generated"], falloff.inputs[0])
        falloff.inputs[1].default_value = (.657, .075, .635)
        clearing = haze_nodes.nodes.new("ShaderNodeMapRange")
        clearing.interpolation_type = "SMOOTHERSTEP"
        clearing.inputs["From Min"].default_value = .065
        clearing.inputs["From Max"].default_value = .176
        clearing.inputs["To Min"].default_value = .37
        haze_nodes.links.new(falloff.outputs["Value"], clearing.inputs["Value"])
        veil_weight = haze_nodes.nodes.new("ShaderNodeMath")
        veil_weight.operation = "MULTIPLY"
        haze_nodes.links.new(bank.outputs[0], veil_weight.inputs[0])
        haze_nodes.links.new(clearing.outputs[0], veil_weight.inputs[1])
        for socket, minimum, maximum in (("Density", .00069, .0041), ("Emission Strength", .000065, .00097)):
            altitude = haze_nodes.nodes.new("ShaderNodeMapRange")
            altitude.inputs["From Min"].default_value = .39
            altitude.inputs["From Max"].default_value = .66
            altitude.inputs["To Min"].default_value = minimum
            altitude.inputs["To Max"].default_value = maximum
            haze_nodes.links.new(separate.outputs["Z"], altitude.inputs["Value"])
            layer = haze_nodes.nodes.new("ShaderNodeMath")
            layer.operation = "MULTIPLY"
            haze_nodes.links.new(altitude.outputs[0], layer.inputs[0])
            haze_nodes.links.new(veil_weight.outputs[0], layer.inputs[1])
            haze_nodes.links.new(layer.outputs[0], fog.inputs[socket])
        palette = haze_nodes.nodes.new("ShaderNodeValToRGB")
        dusk, dawn = palette.color_ramp.elements
        dusk.position, dusk.color = .42, (.3, .284, .36, 1)
        dawn.position, dawn.color = .61, (1, .53, .206, 1)
        haze_nodes.links.new(separate.outputs["X"], palette.inputs[0])
        haze_nodes.links.new(palette.outputs["Color"], fog.inputs["Emission Color"])
        haze_nodes.links.new(fog.outputs[0], haze_nodes.nodes.new("ShaderNodeOutputMaterial").inputs["Volume"])
        art.add_box("Valley atmosphere", Vector((149, 145, -46)), Vector((620, 309, 160)), veil,
                    Euler((0, 0, -.8)))
        art.add_point_light("Canyon rim", Vector((53, -3, -32)), 3100, (.76, .68, .58), 10)
        art.add_point_light("Bank light", Vector((86, 114, -57)), 5900, (1, .72, .41), 14)
        art.add_point_light("Gully bounce", Vector((106, -23, -47)), 3000, (1, .52, .39), 12)
        art.add_point_light("Pine fill", Vector((84, -21, -50)), 20800, (1, .69, .58), 12)
        art.add_point_light("Spruce rim", Vector((105, -22, -45)), 3400, (1, .75, .47), 5)
        art.add_point_light("Pine edge", Vector((100, 3, -38)), 14300, (1, .68, .38), 10)
        art.add_point_light("Pine bank sun", Vector((102, -9, -29)), 22000, (1, .79, .51), 13)
        art.add_point_light("Mountain rim", Vector((182, -14, -27)), 32000, (1, .61, .26), 15)
        art.add_point_light("Snow light", Vector((147, -16, -17)), 3400, (1, .78, .46), 12)
        art.add_point_light("Riverbank sun", Vector((69, 62, -58)), 1950, (1, .37, .35), 4)
        art.add_point_light("Pool glint", Vector((103, 93, -69)), 6150, (1, .57, .26), 2.5)
        art.add_point_light("Oak edge", Vector((58, 67, -57)), 2400, (1, .94, .38), 2)
        art.add_point_light("Gravel glint", Vector((55, 101, -68)), 2750, (1, .68, .38), 4)
        art.add_point_light("Evening shaft", Vector((105, 0, 5)), 81000, (1, .45, .086), 16)
        art.add_point_light("Horizon gold", Vector((134, -28, 10)), 12000, (1, .55, .065), 23)
        art.add_point_light("Island break", Vector((70, -4, -11)), 10300, (1, .58, .43), 8)
        art.add_point_light("Sun patch", Vector((55, 10, -37)), 67000, (1, .53, .19), 12)
        art.add_point_light("Canopy light", Vector((82, 3, -10)), 9700, (1, .58, .35), 4)
        sky_islands(mats)
        for x, y, size in ((12, 48, 8), (43, 36, 9), (96, 29, 9)):
            puff("Valley haze", (x, y, -19), (size, size, 4), mats["steam"])
        art.add_point_light("River break", Vector((80, 58, -19)), 35000, (1, .72, .32), 18)
    art.add_box("Air", Vector((207, 202, -50)), Vector((660, 520, 300)), mist,
                Euler((0, 0, -.8)))
    if sky:
        sky_clouds(mats)
    else:
        rng = random.Random(71)
        mats["cloud_low"] = art.solid_material("Shaded cloud", (.32, .33, .39, 1), roughness=.99)
        for _ in range(7):
            loc = Vector((rng.uniform(10, 100), rng.uniform(18, 87), rng.uniform(-11, -6)))
            art.add_stepped_minecraft_cloud("Cloud", loc, [(-3, 1, 0, 1), (0, 4, 1, 2)],
                                           rng.uniform(1.5, 1.68), mats["cloud_low"])
        for x, y, z in ((-12, 81, -5), (-17, 68, -7), (9, 92, -6), (36, 60, -10),
                        (-5, 123, -8), (0, 56, -4), (68, 1, -13), (93, 34, -7)):
            art.add_stepped_minecraft_cloud("Cirrus", Vector((x, y, z)),
                                           [(-4, 3, 0, 1), (-2, 4, 1, 2)], 1.25, mats["cloud_low"])
        for loc, size in (((-20, 42, -12), 2.4), ((7, 48, -12), 1.8), ((41, -6, -12), 2.39)):
            art.add_stepped_minecraft_cloud("Low shelf", Vector(loc), [(-3, 2, -1, 1), (-1, 3, 1, 3), (-2, 0, -3, -1)],
                                           size, mats["cloud_low"])
        thunder = art.make_volumetric_smoke_material("Thunderhead", (.129, .128, .192), .26, 4.5)
        for i in range(32):
            pos = Vector((rng.uniform(-18, 115), rng.uniform(45, 100), rng.uniform(24, 53)))
            puff("Storm", pos, (rng.uniform(12, 29), 18, rng.uniform(7, 16)), thunder)
    if sky:
        fleet = sky_fleet(mats)
        return art.render_set(shot, args.save_blend, ship.root, output_dir, fleet)
    for name, center, angle, scale in (
        ("EnemyEscort", (37, 125, -12), -.58, .15),
        ("EnemyFlagship", (5, 96, 11), -.4, .14),
        ("EnemyCruiser", (-1, 110, 6), -.9, .165),
    ):
        transform = Matrix.Translation(Vector(center)) @ Matrix.Rotation(angle, 4, "Z") @ Matrix.Scale(scale, 4)
        art.build_enemy_warship(name, mats, transform, .95)
    return art.render_set(shot, args.save_blend, ship.root, output_dir)
