"""Trailer sets for the sky duel and the four-bore siege battery. One unit per block."""
import math
import random

import bmesh
import bpy
from mathutils import Euler, Matrix, Vector

import render_blender as art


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

    def wheel(self, x, y, z, radius):
        art.add_cogwheel("Reduction gear", Vector((x, y, z)), Vector((0, math.copysign(1, y), 0)),
                         radius, .55, 16, self.mats["brass"], self.mats["iron"], self.root)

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
        end = 28 if siege else 22
        for x in range(-18, end + 1):
            # The siege vessel faces -X. Its forecastle overhangs a stepped, deep keel.
            width = min(6 if siege else 4, 1 + (x + 18) // (2 if siege else 1), 1 + (end - x) // 2)
            if siege:
                depth = min(10, 1 + (x + 18) // 2, 2 + (end - x) // 3)
            else:
                depth = min(6, x + 21, 2 + end - x)
            for layer in range(depth):
                beam = max(0, width - max(0, layer - 2) // 2)
                if siege and layer >= 4:
                    beam = max(0, min(beam, 10 - layer + (x // 2) % 2))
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
    for x in range(-15, 16, 3):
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
    for z in (-3.15, -5.44):
        ship.box("Hinge", (-15, 0, z), (2.96, .63, .21), "iron")
    ship.box("Rudder", (-15, 0, -4.25), (2.8, .48, 4.1), "spruce")
    for side in (-1, 1):
        for x in (-12, -9, 7, 10):
            y = .5 + side * 4.7
            ship.box("Gallery", (x, y, 2.5), (1.36, .73, 1.16), "andesite")
            ship.box("Port", (x, y + side * .42, 2.56), (.9, .18, .76), "brass")
            ship.box("Port inset", (x, y + side * .56, 2.56), (.65, .18, .58), "iron")
        ship.axle("Trim engine", -6, side * 2.1, -3.25, .76, 6.5, "iron")
        for x in (-9, -6, -3):
            ship.axle("Band", x, side * 2.1, -3.25, .84, .4, "brass")
        for x, radius in ((-3, 2.2), (.9, 1.68), (3.8, 1.1)):
            ship.wheel(x, .5 + side * 4.8, 1, radius)
        # Keep the full swept disc outside the gearbox at every rotor angle.
        y = .5 + side * 9.35
        ship.box("Outrigger", (0, .5 + side * 6.5, .36), (1.4, 5.6, 1.52), "iron")
        ship.spar("Strut", (4, .5 + side * 4.5, 1), (1, y, 0), .5, "brass")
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
        rotor = group("Propeller", ship.root, (-3.96, y, 0))
        for i in range(4):
            a = i * math.pi / 2 + .52
            ship.box("Blade", (0, 1.93 * math.cos(a), 1.93 * math.sin(a)), (.23, 3.5, .53),
                     "iron", rotor, Euler((a, 0, .09)))
        for x in (6, 11, 15):
            for dx in (-.6, .6):
                ship.box("Gun strap", (x + dx, side * 1.7, 3.64), (.16, 1.49, 1.3), "brass")
            ship.box("Deck gun", (x, side * 1.7, 3.6), (1.7, 1.4, 1.2), "iron")
            ship.axle("Chase gun", x + 1.6, side * 1.7, 3.88, .21, 2.4, "brass")
    for x in (-4.64, -3.36):
        ship.box("Feed", (x, -2.8, 5.5), (.25, .26, 3.66), "iron")
    for y in (-2.54, 2.54):
        for x in (-5.2, -2.8):
            ship.spar("Brace", (x, y, 4), (-4, y, 7.91), .39, "andesite")
        ship.box("Bearing", (-4, y, 7.6), (1.4, .55, 1.4), "brass")
        ship.box("Bearing cap", (-4, 1.12 * y, 7.6), (.91, .21, .91), "iron")
    for i in range(12):
        ship.box("Feed link", (-4, -2.86, 4.12 + i * .28), (1.5, .35, .18), "brass")
    ship.box("Foundation", (-4, 0, 3.64), (7, 6, 1.28), "iron")
    for y in (-1.86, 1.86):
        ship.box("Recoil slide", (-4, y, 6), (2.54, 1, 4), "copper")
        for dx in (-.78, .78):
            ship.box("Guide", (-4 + dx, y * 1.3, 6), (.23, .24, 4.2), "brass")
    gun = group("Linear accelerator", ship.root, (-4, 0, 8))
    ship.axle("Breech", -2, 0, 0, 1.84, 5, "iron", gun)
    ship.axle("Tube", 9.25, 0, 0, 1.22, 18.5, "iron", gun)
    for x in (-4.5, -2.5, 0, *range(2, 19, 2)):
        radius = 1.94 if x <= 0 else 1.58
        ship.axle("Field winding", x, 0, 0, radius, .62, "brass", gun)
        for i in range(12):
            a = i * math.tau / 12
            ship.box("Lug", (x, radius * math.cos(a), radius * math.sin(a)), (.45, .2, .24),
                     "brass", gun, Euler((a, 0, 0)))
        ship.axle("Insulator", x + .41, 0, 0, radius * .96, .19, "copper", gun)
    for i in range(10):
        a = i * math.tau / 10
        for x, radius, length in ((-2, 1.84, 5), (9, 1.22, 18)):
            ship.box("Conductor", (x, radius * math.cos(a), radius * math.sin(a)), (length, .13, .13),
                     "coolant", gun, Euler((a, 0, 0)))
    for x, radius, finish in ((-4.9, 1.6, "iron"), (-5.1, 1.25, "andesite"), (-5.3, .84, "iron"), (-5.5, .39, "plasma")):
        ship.axle("End bell", x, 0, 0, radius, .33, finish, gun)
    return gun


def build_siege(ship):
    ship.hull(True)
    ship.deckhouse(18, 5)
    for side in (-1, 1):
        for x in (11, 17, 24):
            y = side * (5 if x < 20 else 2)
            ship.box("Secondary turret", (x, y, 4.6), (3.4, 2.9, 3.2), "iron")
            for z in (3.46, 5.77):
                ship.box("Battery band", (x, y, z), (3.55, 3.1, .23), "brass")
            for dx in (-.58, .58):
                ship.spar("Broadside", (x + dx, y, 5), (x + dx + 3, y + side * 4.8, 5.7), .55, "iron")
        for x in range(-6, 15, 3):
            ship.box("Armor", (x, side * 5.95 + .5, -1.23), (2.74, 1.3, 1.66), "andesite")
            ship.box("Fender", (x, side * 6.62 + .5, -1.23), (.38, .28, 2.3), "iron")
            ship.box("Return pipe", (x, side * 6.9 + .5, -1.07), (3, .31, .31), "copper")
            ship.box("Coupling", (x, side * 6.9 + .5, -1.07), (.55, .5, .5), "brass")
    for i in range(14):
        offset = Vector((i * 1.32, math.sin(i) * 1.4, i * .68 + math.sin(i * 1.5)))
        puff("Funnel smoke", Vector((18, 0, 16.6)) + offset, (1.9 + .39 * i,) * 3, ship.mats["soot"])
    for x in (-12, -8, -4):
        ship.box("Forecastle line", (x, -4.55, 1.27), (4, .38, .4), "copper")
        ship.box("Valve", (x, -4.55, 1.27), (.64, .64, .64), "brass")
    ship.spar("Bow riser", (-14, -4.55, 1.27), (-14, -2, 1.27), .38, "copper")
    for x in (-10, 0, 9, 14):
        y = -5.24 if x == -10 else -6.96
        z = -.7 if x == -10 else -.48
        ship.box("Lantern bracket", (x, y + .67, z), (1.65, 1.68, 1.33), "iron")
        ship.box("Deck lantern", (x, y - .22, z), (1.34, .4, .89), "lantern")
        for dx in (-.72, 0, .72):
            ship.box("Cage", (x + dx, y - .46, z), (.09, .1, 1.02), "copper")
        light_name = f"Lantern pool {x}"
        art.add_point_light(light_name, Vector((x, y - .63, z)), 56, (1, .37, .06), .7)
        bpy.data.objects[light_name].parent = ship.root
    ship.box("Tower", (18, 0, 15), (.38, .38, 8), "iron")
    for z in (14, 16, 18):
        ship.box("Yard", (18, 0, z), (.24, 7, .24), "brass")
    for side in (-1, 1):
        y = side * 5
        ship.wheel(2, y, 8.3, 4.35)
        for i in range(12):
            a = i * math.tau / 12
            ship.box("Wheel web", (2 + 2.3 * math.cos(a), y * 1.074, 8.3 + 2.3 * math.sin(a)),
                     (1.4, .3, .71), "iron", rotation=Euler((0, -a, 0)))
        for i in range(16):
            a = i * math.tau / 16
            ship.box("Gear stud", (2 + 3.08 * math.cos(a), y * 1.071, 8.3 + 3.08 * math.sin(a)),
                     (.28, .23, .28), "andesite")
        for dx in (-3, 3):
            ship.spar("Carriage", (2 + dx, y * 1.15, 3), (2, y * 1.15, 8.3), .85, "iron")
        ship.box("Axle", (2, y * 1.13, 8.3), (1.9, 2.6, 1.9), "copper")
        for x in (8.3, 9.4):
            ship.box("Round", (x, y, 4.35), (1, 1, 2.7), "brass")
            for i in range(4):
                ship.box("Ogive", (x, y, 5.75 + .22 * i), (.9 - i * .19, .9 - i * .19, .23), "copper")
    # Leave room for the rotating gear teeth and both rows of shells.
    for y in (-5.89, 5.89):
        for x in (6.5, 7.5):
            ship.box("Crane leg", (x, y, 10), (.3, .35, 14), "brass")
        for i in range(14):
            ship.spar("Brace", (6.5 + i % 2, y, 3 + i), (7.5 - i % 2, y, 4 + i), .15, "copper")
        ship.spar("Stay", (6.5, y, 16), (18, 0, 18), .07, "iron")
        ship.spar("Gantry foot", (6.5, y, 7), (8.5, y, 3), .38, "copper")
    for z in (16, 17):
        ship.box("Girder", (7, 0, z), (1.35, 14, .3), "brass")
    for i in range(14):
        ship.spar("Truss", (6.45, -7 + i, 16 + i % 2), (6.45, -6 + i, 17 - i % 2), .2, "brass")
    for y in (-3, 2):
        ship.box("Trolley", (7, y, 15.55), (1.6, 1.65, .72), "iron")
        for dy in (-.46, .46):
            for i in range(12):
                ship.box("Chain", (7, y + dy, 12.64 + i * .25),
                         (.13, .09 if i % 2 else .2, .27), "iron")
        ship.axle("Load", 7, y, 12.6, .57, 2.45, "brass")
    for i in range(8):
        ship.box("Access tread", (-2, -4.68, 3.16 + i * .35), (1.1, .28, .13), "brass")
    for x in (-2.6, -1.4):
        ship.box("Ladder", (x, -4.68, 4.5), (.13, .23, 3), "iron")
    ship.box("Turntable", (1, 0, 4.1), (9, 9, 2.2), "iron")
    turret = group("Siege battery", ship.root, (2, 0, 8.3))
    turret.rotation_euler.y = .032
    ship.box("Breech", (0, 0, 0), (5.5, 9, 5.9), "iron", turret)
    mouths = []
    for y in (-3.45, -1.15, 1.15, 3.45):
        ship.box("Receiver", (-2.8, y, .5), (1.2, 2.21, 2.5), "brass", turret)
        for i in range(9):
            ship.box("Capacitor", (-3.9 - i, y, .5), (.99, 1.58, 1.58), "honey", turret)
        for x in (-11, -13, -15):
            ship.axle("Coil", x, y, .5, 1.14, 1.25, "brass", turret)
            ship.axle("Jacket", x, y, .5, 1.04, 1.95, "iron", turret)
            for dx in (-.72, .72):
                ship.axle("Flux ring", x + dx, y, .5, 1.11, .16, "plasma", turret)
        for i in range(8):
            for side in (-1, 1):
                ship.box("Longeron", (-16.45 - i, y + side * .52, -.12), (.98, .16, .12), "andesite", turret)
            ship.box("Barrel", (-16.45 - i, y, .5), (.992, 1.22, 1.22), "iron", turret)
        ship.box("Cuff", (-23.8, y, .5), (.66, 1.42, 1.42), "copper", turret)
        mouths.append(Vector((-24.15, y, .5)))
    bpy.context.view_layer.update()
    return [turret.matrix_world @ p for p in mouths], turret.matrix_world.to_3x3() @ Vector((-1, 0, 0))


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
    fire = art.make_volumetric_fireball_material("Propellant", fire_intensity=82, smoke_density=1.6)
    smoke = art.make_volumetric_smoke_material("Soot", density=1.4)
    flame_ramp = next(node for node in fire.node_tree.nodes if node.type == "VALTORGB")
    for stop, color in zip(flame_ramp.color_ramp.elements, ((.5, .09, .001), (1, .3, .009),
                                                             (1, .51, .04), (1, .8, .32))):
        stop.color = (*color, 1)
    for mouth in mouths:
        art.add_beam_cylinder("Discharge", mouth, mouth + axis * 20, .088, mats["plasma"], taper_end=.03)
        for i in range(4):
            plume = mouth + axis * (1 + i * 1.65)
            puff("Vapor", plume, (2.21, .59, .62), mats["steam"])
        art.add_beam_cylinder("Plume", mouth, mouth + axis * 4, .45, mats["flash_flame"], taper_end=.08)
        for i in range(7):
            center = mouth + axis * rng.uniform(.2, 3) + Vector((0, rng.uniform(-.7, .7), rng.uniform(-.7, .7)))
            puff("Flame", center, (2.3, 1.1, 1.25), fire)
        for i in range(56):
            direction = Vector((-1, rng.gauss(0, .45), rng.gauss(.05, .67))).normalized()
            start = mouth + direction * rng.uniform(0, 4)
            art.add_beam_cylinder("Sparks", start, start + direction * rng.uniform(.18, 1.36),
                                  .016, mats["tracer"], vertices=4, taper_end=.002)
        art.add_point_light("Flash", mouth + axis, 1400, (1, .29, .04), 1.4)
    middle = sum(mouths, Vector()) / 4
    for i in range(12):
        pos = Vector((rng.uniform(-10, 17), rng.uniform(-7, -3), rng.uniform(3, 6)))
        puff("Mist", pos, (3.4, 1.8, 2.6), mats["steam"])
    for i in range(9):
        center = middle + Vector((rng.uniform(3, 13), rng.uniform(-3, 4), rng.uniform(0, 4)))
        puff("Smoke", center, (3, 2, 2), smoke)
    for d, radius in ((0, 4.8), (1.35, 4.4)):
        art.add_mach_shock_ring("Compression", middle + axis * d, axis, radius - 1.6, radius, mats["vapor"])


def sky_fire(gun, mats):
    target = Vector((73, 0, 10))
    axis = (target - gun.location).normalized()
    gun.rotation_euler = axis.to_track_quat("X", "Z").to_euler()
    muzzle = gun.location + axis * 18.55
    art.add_beam_cylinder("Arc", muzzle, target, .42, mats["plasma_core"])
    art.add_beam_cylinder("Corona", muzzle, target, .74, mats["shock"])
    for dist, radius in ((9, 4), (22, 2.8), (46, 2.2)):
        art.add_mach_shock_ring("Wave", muzzle + axis * dist, axis, radius - 1.3, radius, mats["plasma"])
    center = Vector((2, 0, -4))
    radius = 22.85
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
    grid = art.make_translucent_energy_material("Grid", (.2, .9, 1), 3.5, .006, .6)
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
    falloff.inputs["From Min"].default_value = .92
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
    for i in range(12):
        high = i < 6
        if high:
            direction = Vector((-.37 + i * .22, -.65 + .18 * (i % 2), 1)).normalized()
        else:
            direction = Vector((1.32 - (i - 6) * .31, -1, .85 - (i - 6) * .16)).normalized()
        contact = center + direction * radius
        start = target + Vector((rng.uniform(0, 3), rng.uniform(-4, 4), rng.uniform(-2, 3)))
        arch = Vector((0, 3, 5.4 + i * .3)) if high else Vector((0, -14 - (i - 6) * 3, -3 - (i - 6) * 1.8))
        control = (start + contact) * .5 + arch
        # End outside the shell even for strikes that curl back toward the camera.
        control += direction * max(0, 5 - direction.dot(control - contact))
        for j in range(106):
            t = j / 106
            pos = start * (1 - t)**2 + 2 * (1 - t) * t * control + t*t * contact
            if j < 94:
                spread = rng.uniform(.22, .51)
                art.add_box("Wake", pos, Vector((spread,) * 3), mats["cloud_top"], Euler((t, j, i)))
                offset = Vector((rng.uniform(-.28, .28), 0, rng.uniform(-.23, .23)))
                art.add_box("Cinder", pos + offset, Vector((spread * .65,) * 3), mats["cloud_top"])
            else:
                spread = rng.uniform(.08, .22)
                art.add_box("Rocket exhaust", pos, Vector((spread,) * 3),
                            mats["pink" if i % 2 else "tracer"], Euler((t, j, i)))
        art.add_beam_cylinder("Missile", contact, contact + (control - contact).normalized() * 1.2, .27, mats["iron"])
        for j in range(20):
            spark = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
            pos = contact + spark * rng.uniform(.2, 1.9)
            art.add_beam_cylinder("Intercept", pos, pos + spark * rng.uniform(.15, .9), .038,
                                  mats["tracer"], vertices=4, taper_end=.004)
        art.add_mach_shock_ring("Ripple", contact, direction, 1, 1.7, mats["plasma"])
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
        finish = "snow" if h > 26 else "mtn_stone" if h > 14 else "pine" if h else "river"
        grid.fill(x, x, y, y, min(base + 1, h), h, finish)
        if sky and 2 < h < 14 and y < 145 and rng.random() < .036:
            grid.fill(x, x, y, y, h + 1, h + rng.randint(3, 4), "pine")
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                grid.set(x + dx, y + dy, h + 2, "pine")
        elif not sky and 2 < h < 14 and rng.random() < .052:
            grid.fill(x, x, y, y, h + 1, h + rng.randint(2, 5), "pine")
    matrix = Matrix.Translation(Vector((0, 0, -79 if sky else -74))) @ Matrix.Rotation(-.8, 4, "Z")
    grid.build_object("Alpine river", mats, world_matrix=matrix, voxel_size=1.75)


def render_ship(shot, args):
    sky = shot == "skybattle"
    sun = (1, .19, .012) if sky else (.95, .31, .018)
    mats = art.prepare_cinematic_scene(args.samples, args.width, args.height, sun_direction=sun, sunset=True)
    if not sky:
        # Backlit storm layers sit above the low amber cloud deck.
        world = bpy.context.scene.world.node_tree
        cloud = next(node for node in world.nodes if node.type == "TEX_NOISE")
        cloud.inputs["Scale"].default_value = 4.7
        cloud.inputs["Roughness"].default_value = .58
        cloud.inputs["Distortion"].default_value = .26
        ramp = cloud.outputs["Fac"].links[0].to_node.color_ramp
        for element, position, color in zip(ramp.elements, (.4, .505, .56, .66),
                                            ((.012, .024, .064), (.07, .08, .16),
                                             (.41, .225, .22), (2.05, .88, .36))):
            element.position = position
            element.color = (*color, 1)
    mats["soot"] = art.make_volumetric_smoke_material("Coal", (.24, .20, .18), .24, 3.4)
    mats["steam"] = art.make_volumetric_smoke_material("Steam", (.79, .72, .64), .33, 3.8)
    mats["vapor"] = art.make_translucent_energy_material("Pressure", (1, .87, .73), 1.85, .035, .35)
    mats["pink"] = art.solid_material("Strontium", (1, .02, .45, 1), emission=(1, .02, .47), emission_strength=22)
    # Restore the warm metal and cool plasma separation after AgX highlight rolloff.
    if hasattr(bpy.context.scene, "compositing_node_group"):
        tree = bpy.context.scene.compositing_node_group
        output = next(node for node in tree.nodes if node.type == "GROUP_OUTPUT")
        image = output.inputs["Image"].links[0].from_socket
        saturation = tree.nodes.new("CompositorNodeHueSat")
        saturation.inputs["Saturation"].default_value = 1.23 if sky else 1.1
        tree.links.new(image, saturation.inputs["Image"])
        tree.links.new(saturation.outputs["Image"], output.inputs["Image"])
    ship = Ship(shot, mats)
    if sky:
        sky_fire(build_skyship(ship), mats)
        art.make_camera("Sky Duel", Vector((-36, -41, 17)), Vector((11, 0, 3.5)), 31)
    else:
        siege_fire(*build_siege(ship), mats)
        art.make_camera("Siege", Vector((-36, -31, 1.64)), Vector((-8, 0, 6)), 30)
    ship.check_clearance(sky)
    art.add_point_light("Turret edge", Vector((-7, -8, 12)), 5600, (1, .72, .47), 4)
    art.add_point_light("Bow key", Vector((-24, -9, 7)), 4600, (1, .58, .33), 5)
    art.add_point_light("Side key", Vector((1, -14, 4)), 4100, (.56, .72, 1), 4)
    art.add_point_light("Brass key", Vector((-12, -15, 12)), 15000, (1, .68, .42), 7)
    art.add_point_light("Cold fill", Vector((-20, -10, 0)), 3400, (.45, .66, 1), 5)
    art.add_point_light("Sun rim", Vector((6, 8, 14)), 24000, (1, .53, .16), 4)
    art.add_point_light("Keel edge", Vector((10, -11, -6)), 3100, (1, .48, .23), 4)
    art.add_point_light("Rim", Vector((-13, 3, 14)), 13000, (1, .61, .27), 5)
    art.add_point_light("Hull reflection", Vector((-7, -17, -2)), 9200, (.98, .68, .49), 6)
    art.add_point_light("Crane rim", Vector((3, -12, 15)), 8400, (1, .64, .32), 5)
    mountains(mats, sky)
    mist = bpy.data.materials.new("Mountain air")
    tree = art.ensure_nodes(mist)
    tree.nodes.clear()
    scatter = tree.nodes.new("ShaderNodeVolumeScatter")
    scatter.inputs["Density"].default_value = .0023 if sky else .00058
    scatter.inputs["Anisotropy"].default_value = .38
    tree.links.new(scatter.outputs[0], tree.nodes.new("ShaderNodeOutputMaterial").inputs["Volume"])
    if sky:
        art.add_point_light("River break", Vector((80, 58, -19)), 125000, (1, .72, .32), 18)
    art.add_box("Air", Vector((207, 202, -50)), Vector((660, 520, 300)), mist,
                Euler((0, 0, -.8)))
    rng = random.Random(71)
    for i in range(34):
        loc = Vector((rng.uniform(10, 140), rng.uniform(28, 130), rng.uniform(16.5, 22) if sky else rng.uniform(-40, -14)))
        art.add_stepped_minecraft_cloud("Cloud", loc, [(-3, 1, 0, 1), (0, 4, 1, 2)],
                                       rng.uniform(1.5, 3.1), mats["cloud_low"])
    if not sky:
        thunder = art.make_volumetric_smoke_material("Thunderhead", (.42, .46, .62), .058, 4)
        for i in range(9):
            pos = Vector((rng.uniform(-16, 108), rng.uniform(45, 100), rng.uniform(23, 41)))
            puff("Storm", pos, (rng.uniform(15, 34), 18, rng.uniform(6, 12)), thunder)
    for name, center, angle, scale in (
        ("EnemyEscort", (79, 0, 8) if sky else (128, 6, 7), -.58, .59),
        ("EnemyFlagship", (161, -16, 6) if sky else (23, 135, 1), -.4, .44),
        ("EnemyCruiser", (125, 22, 18) if sky else (1, 105, -7), -.9, .36),
    ):
        transform = Matrix.Translation(Vector(center)) @ Matrix.Rotation(angle, 4, "Z") @ Matrix.Scale(scale, 4)
        art.build_enemy_warship(name, mats, transform, .95)
    return art.render_set(shot, args.save_blend, ship.root)
