"""Trailer sets for the sky duel and the triple-bore siege battery. One unit per block."""
import math
import random

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import render_blender as art
from generate_assets import PALETTE


ACCELERATOR_LENGTH = 24


def group(name, parent=None, location=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.parent = parent
    return obj


class Ship:
    def __init__(self, name, materials):
        self.root = group(name)
        self.mats = materials

    def box(self, name, center, size, finish, parent=None, rotation=None):
        return art.add_box(name, Vector(center), Vector(size), self.mats[finish], rotation, parent or self.root)

    def spar(self, name, start, end, width, finish, parent=None):
        delta = Vector(end) - Vector(start)
        return self.box(name, Vector(start) + delta / 2, (width, width, delta.length), finish,
                        parent, delta.to_track_quat("Z", "Y").to_euler())

    def axle(self, name, x, y, z, radius, length, finish, parent=None):
        obj = art.add_beam_cylinder(name, Vector((x - length / 2, y, z)), Vector((x + length / 2, y, z)),
                                    radius, self.mats[finish], vertices=16)
        obj.parent = parent or self.root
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
        # Both vessels are built on world axes before positioning the collection.
        midline = .5 if sky else 0
        inboard = ("Reduction gear",) if sky else ("Reduction gear", "Round", "Ogive")
        limit = max(abs((obj.matrix_world @ vertex.co).y - midline)
                    for obj in parts if obj.type == "MESH" and obj.name.startswith(inboard)
                    for vertex in obj.data.vertices)
        for obj in parts:
            if sky and obj.name.startswith("Blade"):
                # Sweep the entire disc about local X, including the blade corners.
                rotor = obj.parent
                radius = max(math.hypot(point.y, point.z) for point in
                             (obj.matrix_local @ vertex.co for vertex in obj.data.vertices))
                clearance = abs(rotor.location.y - midline) - radius
            elif not sky and obj.name.startswith(("Crane leg", "Gantry foot", "Brace")):
                clearance = min(abs((obj.matrix_world @ vertex.co).y) for vertex in obj.data.vertices)
            else:
                continue
            if clearance <= limit:
                raise ValueError(f"Move {obj.name} outboard past {limit:.3f} blocks from the centerline")

    def hull(self, siege):
        grid = art.VoxelGrid()
        end = 40 if siege else 31
        for x in range(-18, end + 1):
            # The siege vessel faces -X. Its forecastle overhangs a stepped, deep keel.
            width = min(6 if siege else 4, 1 + (x + 18) // (2 if siege else 1), 1 + (end - x) // 2)
            if siege:
                depth = min(13, 2 + (x + 18) // 2, 2 + (end - x) // 3)
            else:
                depth = min(8, x + 22, 2 + end - x)
            for layer in range(depth):
                beam = max(0, width - max(0, layer - 2) // 2)
                # Flare the armor belt beneath the deck. Preserve the mounting
                # planes of the machinery above it and taper back to a narrow keel.
                if 4 <= layer < (9 if siege else 6) and width == (6 if siege else 4):
                    beam += 1
                if siege and layer >= 4:
                    beam = max(0, min(beam, 13 - layer + (x // 2) % 2))
                    for side in (-1, 1):
                        if beam > 1 and (x + layer) % 3 == 0:
                            pos = (x + .5, .5 + side * (beam + .6), 2.5 - layer)
                            self.box("Bilge plate", pos, (.96, .38, .95), "andesite")
                for y in range(-beam, beam + 1):
                    finish = "iron" if (x + layer) % 5 else "andesite"
                    if layer == 0:
                        finish = "spruce" if abs(y) < beam else "brass" if siege else "iron"
                    if layer == 2 and not siege:
                        finish = "brass"
                    if layer == 4 and abs(y) == beam and siege and x in (-11, -10, 2, 3, 12, 13):
                        finish = "lantern"
                    grid.set(x, y, 2 - layer, finish)
            for side in (-1, 1):
                edge = .5 + side * (width + .5)
                if x % 3 == 0 and depth >= 4:
                    self.box("Knee", (x + .5, edge, 1.16), (.31, .31, 3.63), "iron")
                    for z in (.36, 2.46):
                        self.box("Rivet", (x + .5, edge + side * .18, z), (.22, .14, .22), "brass")
                if x % 2 == 0 or width < 6:
                    self.box("Bulwark", (x + .5, edge - side * .23, 3.41), (.15, .18, .88), "spruce")
                for z in (3.34, 3.78):
                    if width < (6 if siege else 4):
                        self.box("Rail return", (x + .5, edge - side * .66, z), (.14, 1, .14), "spruce")
                    self.box("Rail", (x + .5, edge - side * .23, z), (1, .14, .14), "spruce")
                if width >= 4:
                    self.box("Steam line", (x + .5, edge + side * .19, 1.22), (1, .24, .24), "copper")
                    if x % 4 == 0:
                        self.box("Flange", (x + .5, edge + side * .19, 1.22), (.25, .43, .43), "brass")
                if x % 5 == 0 and depth > 4:
                    self.box("Scuttle", (x + .5, edge, 1.88), (.92, .38, .73), "brass")
                    self.box("Glow", (x + .5, edge + side * .25, 1.88), (.59, .15, .42), "lantern")
        if not siege:
            # Step the transom around the cargo winch, flush with the hull voxels.
            for x, width in ((-19, 1), (-18, 2), (-17, 3)):
                grid.fill(x, x, -width, width, 2, 2, "iron")
                grid.fill(x, x, -width, width, 1, 1, "brass")
        grid.build_object("Citadel", self.mats, world_matrix=Matrix.Identity(4), voxel_size=1).parent = self.root

    def deckhouse(self, center, levels):
        for level in range(levels):
            z = 4 + level * 2.35
            width = 5.8 - .8 * level
            self.box("Pilot house", (center, .5, z), (width, width, 2.1), "andesite")
            self.box("Roof", (center, .5, z + 1.15), (width + .6, width + .6, .32), "iron")
            for i in range(4):
                offset = (i - 1.5) * width / 4
                self.box("Window", (center + offset, .46 - width / 2, z + .33), (.54, .12, .4), "lantern")
                self.box("Window", (center - width / 2 - .04, .5 + offset, z + .33), (.12, .54, .4), "lantern")
        for x in (center - 1, center + 1):
            self.box("Chimney", (x, .5, z + 2), (.75, .75, 2.2), "iron")
            self.box("Cowl", (x, .5, z + 3), (.95, .95, .28), "copper")


def build_skyship(ship):
    ship.hull(False)
    ship.deckhouse(-12, 1)
    for x in range(-15, 25, 3):
        for side in (-1, 1):
            y = .5 + side * 4.8
            ship.box("Keel rib", (x, y, -.5), (.3, .24, 1.4), "iron")
            ship.box("Pipe", (x, y, -.84), (2.84, .3, .28), "copper")
            ship.box("Pipe boss", (x, y, -.84), (.39, .44, .5), "brass")
    for i in range(6):
        puff("Steam", (-12 - i * .44, .5, 7.3 + i * .66), (1 + i * .25,) * 3, ship.mats["steam"])
    for i in range(6):
        ship.box("Cargo", (-16.45 + i // 3, -.9 + i % 3, 3.5), (.98, .98, 1), "crate")
    for i in range(3):
        ship.box("Hatch trim", (-16, -.9 + i, 4.04), (1.96, .12, .12), "copper")
    for step in range(3):
        ship.box("Stern step", (-18.5 + step, .5, 3.12), (1, 3 + step * 2, .26), "spruce")
    ship.box("Stern post", (-18.73, .5, 4.21), (.32, .31, 2.02), "copper")
    ship.box("Cleat", (-18.73, .5, 5.21), (1.15, .41, .38), "brass")
    for side in (-1, 1):
        for x in (-17, -15.9, -14.8):
            ship.box("Stowage", (x, .5 + side * 2.15, 3.48), (1, 1, .95), "crate")
        ship.box("Winch post", (-17.8, .5 + side * 1.18, 3.84), (.25, .3, 1.78), "copper")
        ship.box("Winch cap", (-17.8, .5 + side * 1.18, 4.72), (.4, .45, .32), "brass")
    ship.box("Winch drum", (-17.8, .5, 4.44), (.58, 2.16, .58), "spruce")
    for z in (-3.15, -5.44):
        ship.box("Hinge", (-15, 0, z), (2.96, .63, .21), "iron")
    ship.box("Rudder", (-15, 0, -4.25), (2.8, .48, 4.1), "spruce")
    for side in (-1, 1):
        for x in (-12, -9, 7, 10, 16, 19, 22):
            y = .5 + side * 4.7
            ship.box("Gallery", (x, y, 2.5), (1.36, .73, 1.16), "andesite")
            ship.box("Port", (x, y + side * .42, 2.56), (.9, .18, .76), "brass")
            ship.box("Port inset", (x, y + side * .56, 2.56), (.65, .18, .58), "iron")
        ship.axle("Trim engine", -6, .5 + side * 2.1, -5.15, .76, 6.5, "iron")
        for x in (-9, -6, -3):
            ship.axle("Band", x, .5 + side * 2.1, -5.15, .84, .4, "brass")
        # Neighboring centers are the sum of pitch radii apart. Offset the idler
        # by half a tooth so it meets the gaps on both neighboring wheels.
        for x, teeth, phase in ((-3.6, 20, 0), (0, 16, math.pi / 16), (2.6, 10, 0)):
            ship.wheel(x, .5 + side * 4.8, 1, teeth * .1, teeth, phase)
        # Keep the full swept disc outside the gearbox at every rotor angle.
        y = .5 + side * 9.35
        ship.box("Outrigger", (0, .5 + side * 6.5, -1.39), (1.4, 5.6, .77), "iron")
        ship.box("Drive coupling", (0, .5 + side * 6.5, 1), (.48, 3.45, .48), "iron")
        ship.spar("Strut", (4.6, .5 + side * 4.5, -.6), (1, y, 0), .5, "brass")
        for x, radius, length, finish in ((0, 1.48, 5, "copper"), (0, 1.62, 1.6, "brass"),
                                          (-2.55, 1.18, 1, "iron"), (-3.35, .58, 1.4, "brass")):
            ship.axle("Turbine", x, y, 0, radius, length, finish)
        for i in range(12):
            angle = i * math.tau / 12
            ship.box("Turbine rib", (0, y + 1.47 * math.cos(angle), 1.47 * math.sin(angle)),
                     (4.7, .14, .18), "brass", rotation=Euler((angle, 0, 0)))
        ship.box("Engine plate", (0, y + side * 1.6, 0), (1.36, .14, 1.2), "brass")
        ship.box("Service cap", (0, y + side * 1.73, 0), (.78, .19, .78), "iron")
        for x in (-2, -1, 1, 2):
            ship.axle("Rib", x, y, 0, 1.56, .18, "iron")
        for dx in (-.84, .84):
            ship.box("Turbine casing", (dx, y, 1.43), (1.56, 1.94, .54), "brass")
            ship.box("Casing strap", (dx, y, 1.74), (.18, 2, .14), "copper")
        ship.axle("Rotor boss", -3.85, y, 0, .73, .8, "iron")
        ship.axle("Shaft key", -4.31, y, 0, .34, .28, "brass")
        for dx in (-2.9, -2.54, -2.17):
            ship.axle("Inlet collar", dx, y, 0, 1.36 if dx < -2.5 else 1.65, .18, "andesite")
        for dx in (-1.56, 1.56):
            ship.box("Service hatch", (dx, y + side * 1.49, 0), (1.22, .35, 1.32), "copper")
            ship.box("Hatch lock", (dx, y + side * 1.71, 0), (.49, .21, .49), "brass")
        ship.axle("Forward shaft", 3.04, y, 0, .57, 1.16, "iron")
        ship.axle("Forward boss", 3.69, y, 0, .69, .73, "brass")
        for rotor_x, phase in ((-3.96, .52), (3.69, .22)):
            rotor = group("Propeller", ship.root, (rotor_x, y, 0))
            for i in range(4):
                a = i * math.pi / 2 + phase
                for distance, length, width in ((1.02, 1.46, .36), (2.33, 1.21, .65), (3.22, .64, .46)):
                    ship.box("Blade", (0, distance * math.cos(a), distance * math.sin(a)), (.29, length, width),
                             "andesite", rotor, Euler((a, 0, .09)))
        for x in (7, 13, 19, 25):
            for dx in (-.6, .6):
                ship.box("Gun strap", (x + dx, side * 1.7, 3.64), (.16, 1.49, 1.3), "brass")
            ship.box("Deck gun", (x, side * 1.7, 3.6), (1.7, 1.4, 1.2), "iron")
            ship.box("Gun plinth", (x, side * 1.7, 3.23), (2.29, 1.88, .44), "copper")
            ship.box("Sighting hood", (x - .28, side * 1.7, 4.36), (.94, .82, .36), "andesite")
            ship.axle("Chase gun", x + 1.6, side * 1.7, 3.88, .21, 2.4, "brass")
    for x in (-12, -10):
        ship.box("Vent", (x, -1.41, 5.55), (1.35, 1.26, .64), "andesite")
        for dx in (-.43, 0, .43):
            ship.box("Louver", (x + dx, -1.41, 5.9), (.17, 1.05, .11), "iron")
    for x in (8, 14, 20):
        ship.box("Magazine hatch", (x, .42, 3.25), (2.73, 1.11, .46), "crate")
    for x in range(-14, 24, 3):
        ship.box("Deck fascia", (x, -4.08, 3.04), (2.96, .3, .32), "spruce")
        ship.box("Deck beading", (x, -4.18, 3.23), (2.96, .15, .11), "brass")
    for x in (-7, 6, 16, 22):
        ship.box("Steam header", (x, -4.44, 2.86), (3.14, .26, .26), "copper")
        for dx in (-1.48, 1.48):
            ship.box("Steam elbow", (x + dx, -4.44, 2.44), (.27, .27, 1.06), "copper")
            ship.box("Steam fitting", (x + dx, -4.44, 2.06), (.42, .39, .23), "brass")
    for z in (4.23, 4.48):
        ship.box("Recoil bed", (-4, 0, z), (7.68, 6.58, .24), "copper" if z < 4.4 else "iron")
    for x in (-4.64, -3.36):
        ship.box("Feed", (x, -2.8, 5.5), (.25, .26, 3.66), "iron")
    for y in (-2.54, 2.54):
        for x in (-5.2, -2.8):
            ship.spar("Brace", (x, y, 4), (-4, y, 7.91), .39, "andesite")
        ship.box("Bearing", (-4, y, 7.6), (1.4, .55, 1.4), "brass")
        ship.box("Bearing cap", (-4, 1.12 * y, 7.6), (.91, .21, .91), "iron")
    ship.box("Feed housing", (-4, -2.94, 5.86), (1.6, .33, 3.96), "iron")
    for dx in (-.69, .69):
        ship.box("Feed runner", (-4 + dx, -3.15, 5.86), (.18, .18, 3.94), "brass")
    for i in range(8):
        ship.box("Feed link", (-4, -3.15, 4.37 + i * .32), (1, .14, .14), "copper")
    ship.box("Pressure gauge", (-4, -3.25, 5.45), (.2, .12, 2.58), "coolant")
    ship.box("Bearing block", (-4, -3.19, 7.44), (1.52, .38, 1.26), "brass")
    ship.box("Bearing pin", (-4, -3.46, 7.44), (.84, .25, .81), "iron")
    ship.box("Foundation", (-4, 0, 3.64), (7, 6, 1.28), "iron")
    for y in (-1.86, 1.86):
        ship.box("Recoil slide", (-4, y, 6), (2.54, 1, 4), "copper")
        for dx in (-.78, .78):
            ship.box("Guide", (-4 + dx, y * 1.3, 6), (.23, .24, 4.2), "brass")
    gun = group("Linear accelerator", ship.root, (-4, 0, 8.45))
    for side in (-1, 1):
        ship.box("Breech rail", (-2.32, side * 1.8, .24), (4.74, .34, .95), "andesite", gun)
        for x in (-4, -3, -2, -1):
            ship.box("Breech latch", (x, side * 2.01, .24), (.39, .18, .48), "brass", gun)
        ship.box("Bus bar", (-1.9, side * .59, 1.8), (4.72, .24, .24), "copper", gun)
    for i in range(4):
        x = -3.93 + i * 1.1
        ship.box("Junction", (x, 0, 1.99), (.64, .93, .54), "iron", gun)
        ship.box("Junction strap", (x, 0, 2.29), (.28, 1.04, .13), "brass", gun)
    for x in (-4.52, -2.52, .03):
        for side in (-1, 1):
            ship.box("Breech band", (x, side * 1.99, .2), (.52, .33, 1.07), "brass", gun)
    ship.axle("Breech", -2, 0, 0, 1.84, 5, "iron", gun)
    ship.axle("Tube", ACCELERATOR_LENGTH / 2 + .25, 0, 0, 1.4, ACCELERATOR_LENGTH + .5, "iron", gun)
    for x in (-4.5, -2.5, 0, *range(2, ACCELERATOR_LENGTH + 1, 2)):
        radius = 2.03 if x <= 0 else 1.87
        ship.axle("Field winding", x, 0, 0, radius, .72, "brass", gun)
        for i in range(12):
            a = i * math.tau / 12
            ship.box("Lug", (x, radius * math.cos(a), radius * math.sin(a)), (.45, .2, .24),
                     "brass", gun, Euler((a, 0, 0)))
        ship.axle("Insulator", x + .41, 0, 0, radius * .96, .19, "copper", gun)
    for x in range(1, ACCELERATOR_LENGTH, 2):
        for side in (-1, 1):
            ship.box("Rail shoe", (x, side * 1.39, 0), (1.18, .14, .62), "iron", gun)
            for dx in (-.39, .39):
                ship.box("Shoe bolt", (x + dx, side * 1.47, 0), (.125, .0625, .125), "brass", gun)
    for i in range(10):
        a = i * math.tau / 10
        for x, radius, length in ((-2, 1.84, 5), (ACCELERATOR_LENGTH / 2, 1.4, ACCELERATOR_LENGTH)):
            ship.box("Conductor", (x, radius * math.cos(a), radius * math.sin(a)), (length, .13, .13),
                     "coolant", gun, Euler((a, 0, 0)))
    for x, radius, finish in ((-4.9, 1.6, "iron"), (-5.1, 1.25, "andesite"), (-5.3, .84, "iron"), (-5.5, .29, "plasma")):
        ship.axle("End bell", x, 0, 0, radius, .33, finish, gun)
    return gun


def sleeve(ship, bore, name, x, length, width, height, finish, sides=4):
    """Open-ended square or faceted casing. X follows the bore, YZ is the cross-section."""
    mesh_key = f"Sleeve.{name}.{length}.{width}.{height}.{sides}"
    mesh = bpy.data.meshes.get(mesh_key)
    if mesh is None:
        # The inner opening is a 0.96-block square through all four-sided sections.
        # Faceted rings surround its corners so the clear path never narrows.
        verts, faces = [], []
        inner = .96 if sides == 4 else 1.4
        for end in (-length / 2, length / 2):
            for w, h in ((width, height), (inner, inner)):
                for i in range(sides):
                    a = (i + .5) * math.tau / sides
                    scale = .5 / math.cos(math.pi / sides)
                    verts.append((end, w * scale * math.cos(a), h * scale * math.sin(a)))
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


def build_siege(ship):
    ship.hull(True)
    ship.deckhouse(26, 5)
    ship.deckhouse(18, 2)
    for x in (23.6, 28.4):
        for y in (-2.61, 3.61):
            ship.box("Bridge pillar", (x, y, 10.31), (.36, .36, 11.6), "iron")
    for x in (15, 21, 30):
        ship.box("Funnel", (x, .5, 7.36), (1.37, 1.37, 8.8), "iron")
        for z in (10, 11.67):
            ship.box("Stack band", (x, .5, z), (1.61, 1.61, .31), "copper")
    for z in (10, 13, 16):
        ship.box("Bridge gallery", (26, .5, z), (5.34, 7.71, .36), "andesite")
        for y in (-3.24, 4.24):
            ship.box("Bridge rail", (26, y, z + .87), (5.27, .12, .12), "brass")
            for x in range(24, 29):
                ship.box("Stanchion", (x, y, z + .47), (.12, .12, .91), "iron")
    for side in (-1, 1):
        for x in (11, 17, 23, 29, 36):
            y = side * (5 if x < 32 else 2)
            ship.box("Secondary turret", (x, y, 4.6), (3.4, 2.9, 3.2), "iron")
            for z in (3.46, 5.77):
                ship.box("Battery band", (x, y, z), (3.55, 3.1, .23), "brass")
            for dx in (-.58, .58):
                ship.spar("Broadside", (x + dx, y, 5), (x + dx + 3, y + side * 4.8, 5.7), .55, "iron")
        for x in range(-6, 30, 3):
            ship.box("Armor", (x, side * 5.95 + .5, -1.23), (2.74, 1.3, 1.66), "andesite")
            ship.box("Fender", (x, side * 6.62 + .5, -1.23), (.38, .28, 2.3), "iron")
            ship.box("Return pipe", (x, side * 6.9 + .5, -1.07), (3, .31, .31), "copper")
            ship.box("Coupling", (x, side * 6.9 + .5, -1.07), (.55, .5, .5), "brass")
    for i in range(14):
        offset = Vector((i * 1.32, math.sin(i) * 1.4, i * .68 + math.sin(i * 1.5)))
        puff("Funnel smoke", Vector((26, 0, 16.6)) + offset, (1.9 + .39 * i,) * 3, ship.mats["soot"])
    for x in (-13, -6, 3, 15, 25):
        y = -3.21 if x == -13 else -6.22
        ship.box("Pipe manifold", (x, y, 1.77), (.77, .73, 1.22), "copper")
        ship.box("Valve plate", (x, y - .4, 2.01), (.7, .14, .68), "brass")
        ship.box("Valve nut", (x, y - .52, 2.01), (.31, .2, .29), "iron")
    for x in (-12, -8, -4):
        ship.box("Forecastle line", (x, -4.55, 1.27), (4, .38, .4), "copper")
        ship.box("Valve", (x, -4.55, 1.27), (.64, .64, .64), "brass")
    ship.spar("Bow riser", (-14, -4.55, 1.27), (-14, -2, 1.27), .38, "copper")
    for x in (-7, -5):
        ship.box("Deck furnace", (x, -4, 3.33), (1.47, 1.24, .67), "iron")
        for dx in (-.45, 0, .45):
            ship.box("Furnace grate", (x + dx, -4, 3.7), (.28, .87, .14), "lantern")
        name = f"Furnace light {x}"
        art.add_point_light(name, Vector((x, -4, 4)), 240, (1, .27, .04), .65)
        bpy.data.objects[name].parent = ship.root
    for x in (-10, 0, 9, 14, 22, 28):
        y = -5.24 if x == -10 else -6.96
        z = -.7 if x == -10 else -.48
        ship.box("Lantern bracket", (x, y + .67, z), (1.65, 1.68, 1.33), "iron")
        ship.box("Deck lantern", (x, y - .22, z), (1.34, .4, .89), "lantern")
        for dx in (-.34, .34):
            for sign in (-1, 1):
                ship.spar("Cage", (x + dx - .34, y - .46, z - sign * .45),
                          (x + dx + .34, y - .46, z + sign * .45), .085, "iron")
        light_name = f"Lantern pool {x}"
        art.add_point_light(light_name, Vector((x, y - .63, z)), 56, (1, .37, .06), .7)
        bpy.data.objects[light_name].parent = ship.root
    ship.box("Tower", (26, 0, 15), (.38, .38, 8), "iron")
    for z in (14, 16, 18):
        ship.box("Yard", (26, 0, z), (.24, 7, .24), "brass")
    # The receiver, pivots and supporting sponsons grow with the bore spacing.
    pitch = 5.15
    cheek = pitch + 1.25
    for side in (-1, 1):
        y = side * (cheek + .44)
        support = y + side * .73
        ship.box("Pivot sponson", (2, side * 6.7, 2.65), (8, 3.3, .7), "iron")
        for x in (-1, 5):
            ship.spar("Pivot knee", (x, side * 5.5, -.65), (x, support, 2.39), .64, "andesite")
        ship.wheel(2, y, 8.3, 4.35)
        for dx in (-3, 3):
            ship.spar("Carriage", (2 + dx, support, 3), (2, support, 8.3), .85, "iron")
        ship.box("Axle", (2, y + side * .38, 8.3), (1.9, 2.2, 1.9), "iron")
        ship.box("Axle boss", (2, y + side * 1.52, 8.3), (1.38, .22, 1.38), "andesite")
        for dx in (-.46, .46):
            for dz in (-.46, .46):
                ship.box("Axle bolt", (2 + dx, y + side * 1.69, 8.3 + dz), (.19, .15, .19), "brass")
        y = side * 5
        for x in (7.45, 8.6):
            ship.box("Round", (x, y, 4.35), (1, 1, 2.7), "brass")
            ship.box("Driving band", (x, y, 5.46), (1.05, 1, .24), "iron")
            for i in range(4):
                ship.box("Ogive", (x, y, 5.75 + .22 * i), (.9 - i * .19, .9 - i * .19, .23), "copper")
    # Leave room for the rotating gear teeth and both rows of shells.
    for y in (-8.5, 8.5):
        side = math.copysign(1, y)
        ship.box("Crane sill", (7, side * 7.31, 2.75), (3.7, 3.5, .53), "iron")
        for x in (6.5, 7.5):
            ship.spar("Crane knee", (x, side * 6, .36), (x, y, 2.58), .36, "andesite")
            ship.box("Crane leg", (x, y, 10), (.3, .35, 14), "brass")
        for i in range(14):
            ship.spar("Brace", (6.5 + i % 2, y, 3 + i), (7.5 - i % 2, y, 4 + i), .19, "brass")
            ship.box("Brace tie", (7, y, 3 + i), (1.23, .28, .12), "iron")
        ship.spar("Stay", (6.5, y, 16), (26, 0, 18), .07, "iron")
        ship.spar("Gantry foot", (6.5, y, 7), (8.5, y, 3), .38, "copper")
    for z in (16, 17):
        ship.box("Girder", (7, 0, z), (1.35, 20, .3), "brass")
    for i in range(20):
        ship.spar("Truss", (6.45, -10 + i, 16 + i % 2), (6.45, -9 + i, 17 - i % 2), .2, "brass")
    for i in range(40):
        ship.box("Upper chain", (6.46, -8.5 + i * 17 / 39, 18.1 - .54 * math.sin(math.pi * i / 39)),
                 (.13, .47, .18 if i % 2 else .09), "iron")
    for y in (-8.5, 8.5):
        ship.box("Chain post", (6.46, y, 17.55), (.23, .25, 1.32), "brass")
    for y in (-5.8, 3.75):
        ship.box("Trolley", (7, y, 15.55), (1.6, 1.65, .72), "iron")
        for dy in (-.46, .46):
            for i in range(12):
                ship.box("Chain", (7, y + dy, 12.64 + i * .25),
                         (.13, .09 if i % 2 else .2, .27), "iron")
        ship.axle("Load", 7, y, 12.6, .57, 2.45, "brass")
        for dx in (-.87, .87):
            ship.axle("Sling", 7 + dx, y, 12.6, .62, .16, "iron")
        ship.box("Hoist cover", (6.16, y, 15.55), (.16, 1.22, .59), "brass")
    for i in range(8):
        ship.box("Access tread", (-2, -4.68, 3.16 + i * .35), (1.1, .28, .13), "brass")
    for x in (-2.6, -1.4):
        ship.box("Ladder", (x, -4.68, 4.5), (.13, .23, 3), "iron")
    ship.box("Turntable", (1, 0, 4.1), (9, 9, 2.2), "iron")
    turret = group("Siege battery", ship.root, (2, 0, 8.3))
    turret.rotation_euler.y = .055
    ship.box("Breech", (0, 0, 0), (5.5, 2 * cheek, 5.9), "iron", turret)
    # Side by side on one transverse trunnion. The low camera separates the muzzles.
    for y in (-pitch, 0, pitch):
        bore = group("Bore", turret, (0, y, 0))
        sleeve(ship, bore, "Receiver", -3.075, .65, 2.21, 2.5, "brass")
        for i in range(7):
            sleeve(ship, bore, "Honey hydraulic recoil cylinder", -3.9 - i, .999, 1.58, 1.58, "damper")
        for x in (-5.4, -7.4, -9.4):
            sleeve(ship, bore, "Sight glass joint", x, .08, 1.62, 1.62, "brass")
        for x in (-3.5, -9.96):
            sleeve(ship, bore, "Piston seal", x, .32, 1.87, 1.87, "iron")
            sleeve(ship, bore, "Gland", x - .15, .15, 1.98, 1.98, "brass")
        for side in (-1, 1):
            for z in (-.78, .78):
                ship.box("Cylinder rail", (-6.85, side * .78, z), (7, .14, .14), "brass", bore)
        for x in (-11, -13, -15):
            sleeve(ship, bore, "Coil", x, 1.25, 2.28, 2.28, "brass", 16)
            sleeve(ship, bore, "Jacket", x, 1.95, 2.08, 2.08, "iron", 16)
            for dx in (-.72, .72):
                sleeve(ship, bore, "Flux ring", x + dx, .12, 2.22, 2.22, "plasma", 16)
            for i in range(8):
                angle = i * math.tau / 8
                ship.box("Coil clamp", (x, 1.14 * math.cos(angle), 1.14 * math.sin(angle)),
                         (.76, .13, .29), "andesite", bore, Euler((angle, 0, 0)))
        # One barrel module carries its own jacket seams, keys and fasteners.
        for side in (-1, 1):
            for z in (-.65, .65):
                ship.box("Longeron", (-21.45, side * .744, z), (11, .09, .1), "iron", bore)
            for i in range(11):
                ship.box("Lock pin", (-16.78 - i, side * .755, -.46), (.125, .0625, .125), "andesite", bore)
        for i in range(11):
            sleeve(ship, bore, "Barrel", -16.45 - i, .992, 1.48, 1.48, "iron")
        sleeve(ship, bore, "Muzzle frame", -27.15, .66, 1.68, 1.68, "brass")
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
    fire = art.make_volumetric_fireball_material("Propellant", fire_intensity=58, smoke_density=1.6)
    smoke = art.make_volumetric_smoke_material("Soot", density=1.18)
    flame_ramp = next(node for node in fire.node_tree.nodes if node.type == "VALTORGB")
    for stop, color in zip(flame_ramp.color_ramp.elements, ((.5, .09, .001), (1, .3, .009),
                                                             (1, .51, .04), (1, .8, .32))):
        stop.color = (*color, 1)
    for mouth in mouths:
        art.add_beam_cylinder("Discharge", mouth, mouth + axis * 20, .088, mats["shock"], taper_end=.03)
        for i in range(4):
            plume = mouth + axis * (1 + i * 1.65)
            puff("Vapor", plume, (2.21, .59, .62), mats["steam"])
        art.add_beam_cylinder("Plume", mouth, mouth + axis * 4, .45, mats["flash_flame"], taper_end=.08)
        for i in range(7):
            center = mouth + axis * rng.uniform(.2, 3) + Vector((0, rng.uniform(-.7, .7), rng.uniform(-.7, .7)))
            puff("Flame", center, (2.3, .93, .97), fire)
        for i in range(56):
            direction = Vector((-1, rng.gauss(0, .45), rng.gauss(.05, .67))).normalized()
            start = mouth + direction * rng.uniform(0, 6)
            art.add_beam_cylinder("Sparks", start, start + direction * rng.uniform(.12, .87),
                                  .012, mats["tracer"], vertices=4, taper_end=.002)
        art.add_point_light("Flash", mouth + axis, 1400, (1, .29, .04), 1.4)
    middle = sum(mouths, Vector()) / len(mouths)
    for i in range(22):
        pos = Vector((rng.uniform(-10, 17), rng.uniform(-7, -3), rng.uniform(3.3, 5.3)))
        puff("Mist", pos, (3.9, 1.8, 1.7), mats["steam"])
    for i in range(16):
        center = middle + Vector((rng.uniform(4, 16), rng.uniform(-1, 4), rng.uniform(0, 4)))
        puff("Smoke", center, (4, 3, 3), smoke)
    for mouth in mouths:
        for i in range(48):
            start = mouth - axis * rng.uniform(.8, 10)
            start += Vector((0, rng.uniform(-1, 1), rng.gauss(.82, .46)))
            art.add_beam_cylinder("Blowback", start, start - axis * rng.uniform(.08, .36),
                                  .012, mats["tracer"], vertices=4, taper_end=.003)
    for d, radius in ((-.6, 6.08), (1.35, 5.95)):
        art.add_mach_shock_ring("Compression", middle + axis * d, axis, radius - 1.6, radius, mats["vapor"])


def sky_fire(gun, mats):
    target = Vector((73, 0, 10))
    axis = (target - gun.location).normalized()
    gun.rotation_euler = axis.to_track_quat("X", "Z").to_euler()
    muzzle = gun.location + axis * (ACCELERATOR_LENGTH + .55)
    art.add_beam_cylinder("Arc", muzzle, target, .42, mats["plasma_core"])
    art.add_beam_cylinder("Corona", muzzle, target, .74, mats["shock"])
    for dist, radius in ((9, 4), (22, 2.8), (46, 2.2)):
        art.add_mach_shock_ring("Wave", muzzle + axis * dist, axis, radius - 1.3, radius, mats["plasma"])
    center = Vector((6.5, 0, -10.5))
    # Fit the full vessel after the accelerator is aimed, including the fittings.
    bpy.context.view_layer.update()
    hull_radius = max(((part.matrix_world @ vertex.co) - center).length
                      for part in gun.parent.children_recursive if part.type == "MESH"
                      for vertex in part.data.vertices)
    radius = hull_radius + .45
    field = art.make_translucent_energy_material("Dome", (.16, .78, 1), 2.5, .002, .56)
    # Restrict radiance to grazing angles so the deck stays legible through the field.
    tree = field.node_tree
    falloff = next(node for node in tree.nodes if node.type == "MAP_RANGE")
    falloff.inputs["From Min"].default_value = .66
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=radius, location=center)
    dome = bpy.context.active_object
    dome.name = "Containment"
    dome.data.materials.append(field)
    for polygon in dome.data.polygons:
        polygon.use_smooth = True
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=radius, location=center)
    wire = bpy.context.active_object
    wire.name = "Hex field"
    art.build_hex_mesh(wire, radius, .048)
    grid = art.make_translucent_energy_material("Grid", (.2, .9, 1), 5, .004, .78)
    # Use the sphere normal even on the bevels of the wire mesh.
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
    falloff.inputs["From Min"].default_value = .77
    falloff.inputs["From Max"].default_value = .05
    # Suppress the second lattice seen through the rear hemisphere.
    absolute = tree.nodes.new("ShaderNodeMath")
    absolute.operation = "ABSOLUTE"
    tree.links.new(facing.outputs["Value"], absolute.inputs[0])
    tree.links.new(absolute.outputs[0], falloff.inputs["Value"])
    wire.data.materials.append(grid)
    randomizer = random.Random(199)
    for i in range(118):
        direction = Vector((randomizer.uniform(-1, 1), randomizer.uniform(-1, 1), randomizer.uniform(-1, 1))).normalized()
        pos = muzzle + direction * randomizer.uniform(.4, 4.2)
        art.add_box("Flux scatter", pos, Vector((randomizer.uniform(.04, .19),) * 3), mats["plasma"])
    puff("Muzzle flash", muzzle, (1.9, 1.1, 1.1), mats["plasma_core"])
    puff("Ion impact", target, (1.7, 1.7, 1.7), mats["plasma"])
    for x in (muzzle, target):
        for i in range(34):
            end = x + Vector((randomizer.gauss(0, 2), randomizer.gauss(0, 2), randomizer.gauss(0, 2)))
            art.add_beam_cylinder("Arc spark", x, end, .043, mats["plasma"], vertices=5, taper_end=.005)
    art.add_point_light("Plasma bounce", muzzle, 4400, (.12, .78, 1), 2)
    rng = random.Random(61)
    # Stagger the salvo. Only missiles that reach the dome produce a ripple.
    for i, last in enumerate((89, 98, 75, 106, 85, 102, 106, 96, 106, 94, 88, 106)):
        high = i < 6
        if high:
            direction = Vector((-.4 + i * .17, -.19 + .17 * (i % 2), 1)).normalized()
        else:
            direction = Vector((1.32 - (i - 6) * .28, -1, 1.12 - (i - 6) * .15)).normalized()
        contact = center + direction * radius
        start = target + Vector((rng.uniform(0, 3), rng.uniform(-4, 4), rng.uniform(-2, 3)))
        arch = Vector((-19, 3, 5.1 + i * .24)) if high else Vector((-9, -10 - (i - 6) * 2.6, -3 - (i - 6) * 1.8))
        control = (start + contact) * .5 + arch
        # End outside the shell even for strikes that curl back toward the camera.
        control += direction * max(0, 5 - direction.dot(control - contact))
        for j in range(last + 1):
            t = j / 106
            pos = start * (1 - t)**2 + 2 * (1 - t) * t * control + t*t * contact
            if j == last:
                # Reverse tangent at the current head of the quadratic trail.
                tail = ((start - control) * (1 - t) + (control - contact) * t).normalized()
                art.add_beam_cylinder("Missile", pos, pos + tail * 1.2, .27, mats["iron"])
            elif j < last - 15:
                spread = rng.uniform(.28, .57)
                art.add_box("Wake", pos, Vector((spread,) * 3), mats["cloud_top"], Euler((t, j, i)))
                offset = Vector((rng.uniform(-.28, .28), 0, rng.uniform(-.23, .23)))
                art.add_box("Cinder", pos + offset, Vector((spread * .65,) * 3), mats["cloud_top"])
            else:
                spread = rng.uniform(.12, .23)
                art.add_box("Rocket exhaust", pos, Vector((spread,) * 3),
                            mats["pink" if i % 2 else "tracer"], Euler((t, j, i)))
        if last < 106:
            continue
        for j in range(20):
            spark = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
            pos = contact + spark * rng.uniform(.2, 1.9)
            art.add_beam_cylinder("Intercept", pos, pos + spark * rng.uniform(.15, .9), .038,
                                  mats["tracer"], vertices=4, taper_end=.004)
        for r in (1.3, 2.13):
            art.add_mach_shock_ring("Ripple", contact, direction, r - .52, r, mats["plasma"])
        art.add_point_light("Strike", contact, 1300, (1, .52, .14), .7)


def mountains(mats, sky):
    # Work in the camera's horizontal basis. Continue the range past the fog line.
    rng = random.Random(103)
    grid = art.VoxelGrid()
    peaks = ((-48, 71, 34), (53, 52, 37), (67, 78, 31), (-21, 113, 26), (8, 183, 35))
    heights = {}
    for y in range(10, 245):
        for x in range(-135, 136):
            river = abs(x - 14 * math.cos(y * .074))
            ridge = max(h - math.hypot(x - px, y - py) * .87 for px, py, h in peaks)
            rock = math.sin(x * .45) + math.cos(y * .35) + rng.uniform(-1, 1)
            height = max(1, round(max(ridge, min(9, river * .23)) + rock))
            heights[x, y] = 0 if river < 4 else height
    for (x, y), h in heights.items():
        base = min(heights.get(k, h) for k in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)))
        finish = "snow" if h > (30 if sky else 26) else "mtn_stone" if h > 14 else "pine" if h else "river"
        grid.fill(x, x, y, y, min(base + 1, h), h, finish)
        if sky and 2 < h < 20 and y < 145 and rng.random() < .065:
            grid.fill(x, x, y, y, h + 1, h + rng.randint(3, 4), "pine")
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                grid.set(x + dx, y + dy, h + 2, "pine")
        elif not sky and 2 < h < 14 and rng.random() < .052:
            grid.fill(x, x, y, y, h + 1, h + rng.randint(2, 5), "pine")
    matrix = Matrix.Translation(Vector((0, 0, -79 if sky else -74))) @ Matrix.Rotation(-.8, 4, "Z")
    grid.build_object("Alpine river", mats, world_matrix=matrix, voxel_size=1.75)


def render_ship(shot, args, output_dir):
    sky = shot == "skybattle"
    sun = (1, .24, .034) if sky else (.95, .16, .006)
    mats = art.prepare_cinematic_scene(args.samples, args.width, args.height, sun_direction=sun, sunset=True)
    scene = bpy.context.scene
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = -.8
    bpy.data.objects["StormSkyFill"].data.energy = 2.1
    if sky:
        # Soften the reflected sun stripe on the transom.
        brass = next(node for node in mats["brass"].node_tree.nodes if node.type == "BSDF_PRINCIPLED")
        brass.inputs["Roughness"].default_value = .48
        brass.inputs["Metallic"].default_value = .62
        # Lift the visible faces of the engine and accelerator, keeping the keel dark.
        art.add_point_light("Engine glint", Vector((-6, -17, 5)), 4700, (1, .78, .56), 5)
        art.add_point_light("Breech glint", Vector((-10, -7, 12)), 2700, (1, .84, .65), 4)
        bpy.data.objects["SunsetKeySun"].data.energy = 7.8
        world = scene.world.node_tree
        cloud = next(node for node in world.nodes if node.type == "TEX_NOISE")
        ramp = cloud.outputs["Fac"].links[0].to_node.color_ramp
        for stop, color in zip(ramp.elements, ((.026, .031, .073), (.093, .067, .093),
                                               (.48, .19, .091), (1.65, .67, .17))):
            stop.color = (*color, 1)
    else:
        ring = next(node for node in mats["plasma"].node_tree.nodes if node.type == "BSDF_PRINCIPLED")
        ring.inputs["Emission Strength"].default_value = 7
        # Backlit storm layers sit above the low amber cloud deck.
        world = bpy.context.scene.world.node_tree
        cloud = next(node for node in world.nodes if node.type == "TEX_NOISE")
        cloud.inputs["Scale"].default_value = 3.9
        cloud.inputs["Roughness"].default_value = .58
        cloud.inputs["Distortion"].default_value = .26
        cloud_mix = cloud.outputs["Fac"].links[0].to_node.outputs["Color"].links[0].to_node
        cloud_mix.inputs["Factor"].default_value = .97
        ramp = cloud.outputs["Fac"].links[0].to_node.color_ramp
        for element, position, color in zip(ramp.elements, (.42, .512, .567, .644),
                                            ((.012, .024, .064), (.04, .064, .17),
                                             (.37, .18, .15), (1.6, .67, .28))):
            element.position = position
            element.color = (*color, 1)
        # Honey glows through a continuous sight glass between the piston seals.
        rng = random.Random(410)
        pixels = []
        for row in range(16):
            for _ in range(16):
                shade = rng.choice(("deep", "mid", "mid", "mid", "glow"))
                if row in (1, 14):
                    shade = "glow"
                red, green, blue = PALETTE["honey_" + shade]
                pixels.append(((red / 255)**2.2, (green / 255)**1.7, (blue / 255)**2.2, 1))
        mats["damper"] = art.make_voxel_material("Honey glass", art.make_pixel_image("Amber", pixels),
                                                  metallic=.07, roughness=.48, emission_strength=1.49, bump_strength=0)
        glass = mats["damper"].node_tree
        piston = next(node for node in glass.nodes if node.type == "BSDF_PRINCIPLED")
        piston.inputs["Specular IOR Level"].default_value = .09
        # The amber fluid provides most of the color. Limit reflected sun on its casing.
        glass.links.remove(piston.inputs["Base Color"].links[0])
        piston.inputs["Base Color"].default_value = (.14, .067, .004, 1)
    mats["soot"] = art.make_volumetric_smoke_material("Coal", (.24, .20, .18), .24, 3.4)
    mats["steam"] = art.make_volumetric_smoke_material("Steam", (.79, .72, .64), .51, 3.8)
    mats["vapor"] = art.make_translucent_energy_material("Pressure", (1, .87, .73), 1.85, .035, .35)
    mats["pink"] = art.solid_material("Strontium", (1, .02, .45, 1), emission=(1, .02, .47), emission_strength=22)
    # Tame the brightest cyan and orange highlights after bloom.
    if hasattr(bpy.context.scene, "compositing_node_group"):
        tree = bpy.context.scene.compositing_node_group
        output = next(node for node in tree.nodes if node.type == "GROUP_OUTPUT")
        image = output.inputs["Image"].links[0].from_socket
        saturation = tree.nodes.new("CompositorNodeHueSat")
        saturation.inputs["Saturation"].default_value = .99 if sky else .92
        tree.links.new(image, saturation.inputs["Image"])
        tree.links.new(saturation.outputs["Image"], output.inputs["Image"])
    ship = Ship(shot, mats)
    if sky:
        sky_fire(build_skyship(ship), mats)
        art.make_camera("Sky Duel", Vector((-37, -48, 19)), Vector((14, 0, 3.38)), 32)
    else:
        siege_fire(*build_siege(ship), mats)
        art.make_camera("Siege", Vector((-41, -36, -5)), Vector((-8.25, 0, 5.23)), 30.55)
    ship.check_clearance(sky)
    # Long reflections pick out the ribs and the bevels of the dark iron.
    for name, position, aim, watts, size, color in (
        ("Copper rim", (3, 9, 16), (-3, 0, 4), 21400, (24, 3), (1, .48, .19)),
        ("Skylight", (-14, -20, 19), (-6, 0, 4), 6800, (25, 9), (.58, .68, 1)),
        ("Sunset bounce", (-9, -16, -5), (0, 0, 0), 3700, (18, 4), (1, .54, .31)),
        ("Deck rake", (-22, -6, 12), (2, 0, 6), 4400, (9, 3), (1, .72, .46)),
    ):
        data = bpy.data.lights.new(name, "AREA")
        data.shape = "RECTANGLE"
        data.size, data.size_y = size
        data.energy, data.color = watts, color
        lamp = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(lamp)
        lamp.location = position
        lamp.rotation_euler = (Vector(aim) - lamp.location).to_track_quat("-Z", "Y").to_euler()
    mountains(mats, sky)
    mist = bpy.data.materials.new("Mountain air")
    tree = art.ensure_nodes(mist)
    tree.nodes.clear()
    scatter = tree.nodes.new("ShaderNodeVolumeScatter")
    scatter.inputs["Density"].default_value = .0016 if sky else .00043
    scatter.inputs["Anisotropy"].default_value = .38
    tree.links.new(scatter.outputs[0], tree.nodes.new("ShaderNodeOutputMaterial").inputs["Volume"])
    if sky:
        # Mid-distance islands give the salvo a scale cue above the river.
        rng = random.Random(371)
        for center, size in (((68, 41, -20), 9), ((93, 62, -10), 4), ((102, 27, -24), 3)):
            island = art.VoxelGrid()
            for x in range(-size, size + 1):
                for y in range(-size, size + 1):
                    depth = round(size - math.hypot(x, y * 1.21) + rng.uniform(-.8, .8))
                    if depth > 0:
                        island.fill(x, x, y, y, -depth, -1, "mtn_stone")
                        island.set(x, y, 0, "pine")
            for x, y in ((-2, 1), (2, -1), (0, 0)):
                if (x, y, 0) in island.cells:
                    top = rng.randint(4, 6)
                    island.fill(x, x, y, y, 1, top - 1, "spruce")
                    island.fill(x - 1, x + 1, y - 1, y + 1, top - 2, top - 1, "pine")
                    island.set(x, y, top, "pine")
            island.build_object("Sky island", mats, Matrix.Translation(Vector(center)), voxel_size=.83)
        art.add_point_light("River break", Vector((80, 58, -19)), 260000, (1, .72, .32), 18)
    art.add_box("Air", Vector((207, 202, -50)), Vector((660, 520, 300)), mist,
                Euler((0, 0, -.8)))
    rng = random.Random(71)
    for i in range(34):
        loc = Vector((rng.uniform(10, 100), rng.uniform(18, 87), rng.uniform(19, 21.4) if sky else rng.uniform(-40, -14)))
        art.add_stepped_minecraft_cloud("Cloud", loc, [(-3, 1, 0, 1), (0, 4, 1, 2)],
                                       rng.uniform(1.5, 3.1), mats["cloud_low"])
    if sky:
        for x, y in ((-18, 5), (-4, 18), (6, 23), (18, 14), (39, 8), (59, 11)):
            art.add_stepped_minecraft_cloud("High cloud", Vector((x, y, 21.4)),
                                           [(-4, 0, 1, 3), (1, 4, 2, 3)], 1.12, mats["cloud_low"])
        for x, y, size in ((-9, 34, 1.5), (11, 53, 2.2), (53, 36, 2.15), (26, 11, 1.6)):
            art.add_stepped_minecraft_cloud("Cloud shelf", Vector((x, y, 19.25)),
                                           [(-5, -1, 0, 1), (-1, 3, 1, 2)], size, mats["cloud_low"])
    else:
        thunder = art.make_volumetric_smoke_material("Thunderhead", (.42, .46, .62), .058, 4)
        for i in range(9):
            pos = Vector((rng.uniform(-16, 108), rng.uniform(45, 100), rng.uniform(23, 41)))
            puff("Storm", pos, (rng.uniform(15, 34), 18, rng.uniform(6, 12)), thunder)
    for name, center, angle, scale in (
        ("EnemyEscort", (79, 0, 8) if sky else (128, 6, 7), -.58, .59 if sky else .33),
        ("EnemyFlagship", (161, -16, 6) if sky else (23, 135, 1), -.4, .44 if sky else .28),
        ("EnemyCruiser", (125, 22, 18) if sky else (1, 105, -7), -.9, .36 if sky else .23),
    ):
        transform = Matrix.Translation(Vector(center)) @ Matrix.Rotation(angle, 4, "Z") @ Matrix.Scale(scale, 4)
        art.build_enemy_warship(name, mats, transform, .95)
    return art.render_set(shot, args.save_blend, ship.root, output_dir)
