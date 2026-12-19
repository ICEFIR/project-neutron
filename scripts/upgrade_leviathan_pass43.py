"""
Pass 43 upgrade script for Leviathan Solis & Leviathan 120 scenes.

Intended to be applied to a Pass 42 (`d5fff31`) base `.blend` file:
  PATH=/usr/bin:/bin:$PATH blender --background --factory-startup \
    studio/studies/Leviathan-Solis.blend --python-exit-code 1 \
    --python scripts/upgrade_leviathan_pass43.py -- --out-dir .agent-tmp/lev43

Includes an idempotency guard so it will not compound multipliers or duplicate
ember clouds/lights if accidentally invoked on an already-upgraded Pass 43 blend.
"""
from pathlib import Path
import argparse
import random
import sys
import bpy
from mathutils import Vector, Matrix

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
import render_blender as art


def parse_args() -> argparse.Namespace:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(description="Apply Leviathan Pass 43 upgrades and render.")
    ap.add_argument(
        "--out-dir",
        type=Path,
        default=REPO_ROOT / ".agent-tmp" / "lev43",
        help="Directory to write upgraded <label>.blend and <label>.png outputs.",
    )
    ap.add_argument("--samples", type=int, default=20, help="Cycles render samples.")
    ap.add_argument("--width", type=int, default=1920, help="Render width.")
    ap.add_argument("--height", type=int, default=1080, help="Render height.")
    ap.add_argument("--no-render", action="store_true", help="Save upgraded .blend without rendering.")
    ap.add_argument(
        "--force",
        action="store_true",
        help="Bypass idempotency guard (only for controlled experimentation).",
    )
    return ap.parse_args(argv)


def new_node_material(name: str) -> bpy.types.Material:
    m = bpy.data.materials.new(name)
    if m.node_tree is None:
        m.use_nodes = True
    return m


def main() -> None:
    args = parse_args()
    s = bpy.context.scene
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    label = Path(bpy.data.filepath).stem.split("-")[-1]

    if not args.force and (
        s.get("neutron_leviathan_pass43_applied")
        or bpy.data.materials.get("Top seam ember smoke") is not None
    ):
        raise RuntimeError(
            "Pass 43 is already baked into this .blend file; run against the Pass 42 "
            "(d5fff31) base blend or pass --force to override."
        )

    rng = random.Random(434)
    u = rng.uniform

    # -----------------------------------------------------------------------
    # 1. Pass 5 Satin-Metallic Concept-Art PBR Direction (Ship Metals & Masonry)
    # -----------------------------------------------------------------------
    def upgrade_bsdf_material(name, metallic, roughness, spec=0.38, bump_strength=0.035, bump_dist=0.015):
        m = bpy.data.materials.get(name)
        if not m or not m.node_tree:
            return
        nt = m.node_tree
        bsdf = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled"), None)
        if not bsdf:
            return
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = spec
        if bump_strength > 0.0 and not bsdf.inputs["Normal"].is_linked:
            tex = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeTexImage" and n.image), None)
            if tex:
                bump = nt.nodes.new("ShaderNodeBump")
                bump.location = (bsdf.location.x - 240, bsdf.location.y - 260)
                bump.inputs["Strength"].default_value = bump_strength
                bump.inputs["Distance"].default_value = bump_dist
                nt.links.new(tex.outputs["Color"], bump.inputs["Height"])
                nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    for mat_name, params in [
        ("Blued jacket plate",     (0.24, 0.56, 0.36, 0.038, 0.015)),
        ("Blackened gun steel",    (0.22, 0.58, 0.36, 0.035, 0.015)),
        ("Barrel underside",       (0.20, 0.62, 0.34, 0.034, 0.015)),
        ("Muzzle frame underside", (0.22, 0.58, 0.36, 0.034, 0.015)),
        ("Field yoke",             (0.22, 0.56, 0.38, 0.032, 0.015)),
        ("Citadel iron",           (0.22, 0.56, 0.38, 0.036, 0.015)),
        ("Peened iron",            (0.22, 0.55, 0.38, 0.036, 0.015)),
        ("Bilge andesite",         (0.04, 0.72, 0.35, 0.042, 0.016)),
        ("Gallery tiles",          (0.04, 0.68, 0.38, 0.035, 0.014)),
        ("m_spruce",               (0.00, 0.74, 0.35, 0.034, 0.014)),
        ("Gantry brass",           (0.36, 0.44, 0.46, 0.032, 0.014)),
        ("Recoil gold",            (0.36, 0.44, 0.46, 0.032, 0.014)),
        ("Cast bronze",            (0.32, 0.48, 0.44, 0.035, 0.015)),
        ("Patinated bronze",       (0.30, 0.50, 0.42, 0.035, 0.015)),
        ("Stamped sleeve",         (0.32, 0.48, 0.44, 0.032, 0.014)),
        ("Steam copper",           (0.34, 0.46, 0.44, 0.032, 0.014)),
        ("Bridge glass",           (0.12, 0.18, 0.65, 0.000, 0.010)),
    ]:
        upgrade_bsdf_material(mat_name, *params)

    # -----------------------------------------------------------------------
    # 2. Item 2 — Core Muzzle Fireball Volume Breakup (Ignition + Propellant)
    # -----------------------------------------------------------------------
    for name, power, strength, cut, n_scale, n_dist, lo, hi, top_col in [
        ("Ignition",   2.10, 108.0, 0.25, 6.0, 0.55, 0.34, 0.62, (1.0, 0.94, 0.74, 1.0)),
        ("Propellant", 2.80,  19.0, 0.27, 6.5, 0.65, 0.38, 0.62, (1.0, 0.80, 0.32, 1.0)),
    ]:
        mat = bpy.data.materials.get(name)
        if not mat or not mat.node_tree:
            continue
        nt = mat.node_tree
        nt.nodes["Math.003"].inputs[1].default_value = strength
        nt.nodes["Math.002"].inputs[1].default_value = power
        nt.nodes["Map Range.001"].inputs["From Min"].default_value = cut
        nt.nodes["Color Ramp"].color_ramp.elements[-1].color = top_col
        if "Noise Texture" in nt.nodes:
            nt.nodes["Noise Texture"].inputs["Distortion"].default_value = 0.50

        vec_mul = nt.nodes.new("ShaderNodeVectorMath")
        vec_mul.operation = "MULTIPLY"
        vec_mul.location = (-1450, -780)
        vec_mul.inputs[1].default_value = (0.62, 1.05, 1.05)

        nn = nt.nodes.new("ShaderNodeTexNoise")
        nn.location = (-1200, -780)
        nn.inputs["Scale"].default_value = n_scale
        nn.inputs["Detail"].default_value = 8.0
        nn.inputs["Roughness"].default_value = 0.70
        nn.inputs["Distortion"].default_value = n_dist

        thresh_em = nt.nodes.new("ShaderNodeMapRange")
        thresh_em.location = (-900, -780)
        for k, val in enumerate((lo, hi, 0.0, 1.85), 1):
            thresh_em.inputs[k].default_value = val

        thresh_den = nt.nodes.new("ShaderNodeMapRange")
        thresh_den.location = (-900, -1040)
        for k, val in enumerate((lo - 0.06, hi + 0.05, 0.0, 1.15), 1):
            thresh_den.inputs[k].default_value = val

        mul_em = nt.nodes.new("ShaderNodeMath")
        mul_em.operation = "MULTIPLY"
        mul_em.location = (-620, -780)

        mul_den = nt.nodes.new("ShaderNodeMath")
        mul_den.operation = "MULTIPLY"
        mul_den.location = (-620, -1040)

        nt.links.new(nt.nodes["Texture Coordinate"].outputs["Object"], vec_mul.inputs[0])
        nt.links.new(vec_mul.outputs[0], nn.inputs["Vector"])
        nt.links.new(nn.outputs["Fac"], thresh_em.inputs["Value"])
        nt.links.new(nn.outputs["Fac"], thresh_den.inputs["Value"])

        nt.links.new(nt.nodes["Math.003"].outputs[0], mul_em.inputs[0])
        nt.links.new(thresh_em.outputs["Result"], mul_em.inputs[1])
        nt.links.new(mul_em.outputs[0], nt.nodes["Principled Volume"].inputs["Emission Strength"])

        nt.links.new(nt.nodes["Math.001"].outputs[0], mul_den.inputs[0])
        nt.links.new(thresh_den.outputs["Result"], mul_den.inputs[1])
        nt.links.new(mul_den.outputs[0], nt.nodes["Principled Volume"].inputs["Density"])

    def make_backlit_ember_smoke(name, emit_strength, density_mul, deep_col, hot_col):
        m = new_node_material(name)
        nt = m.node_tree
        nt.nodes.clear()

        out = nt.nodes.new("ShaderNodeOutputMaterial")
        out.location = (600, 0)
        vol = nt.nodes.new("ShaderNodeVolumePrincipled")
        vol.location = (300, 0)
        vol.inputs["Color"].default_value = (0.48, 0.38, 0.33, 1.0)
        vol.inputs["Anisotropy"].default_value = 0.56

        tc = nt.nodes.new("ShaderNodeTexCoord")
        tc.location = (-900, 0)

        vlen = nt.nodes.new("ShaderNodeVectorMath")
        vlen.operation = "LENGTH"
        vlen.location = (-650, 160)

        radial = nt.nodes.new("ShaderNodeMapRange")
        radial.location = (-420, 160)
        for k, val in enumerate((0.08, 0.92, 1.0, 0.0), 1):
            radial.inputs[k].default_value = val

        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.location = (-650, -140)
        noise.inputs["Scale"].default_value = 4.2
        noise.inputs["Detail"].default_value = 5.0
        noise.inputs["Roughness"].default_value = 0.62
        noise.inputs["Distortion"].default_value = 0.16

        n_map = nt.nodes.new("ShaderNodeMapRange")
        n_map.location = (-420, -140)
        for k, val in enumerate((0.35, 0.82, 0.0, 0.72), 1):
            n_map.inputs[k].default_value = val

        sub = nt.nodes.new("ShaderNodeMath")
        sub.operation = "SUBTRACT"
        sub.use_clamp = True
        sub.location = (-180, 60)

        den_mul = nt.nodes.new("ShaderNodeMath")
        den_mul.operation = "MULTIPLY"
        den_mul.location = (60, 140)
        den_mul.inputs[1].default_value = density_mul

        em_map = nt.nodes.new("ShaderNodeMapRange")
        em_map.location = (-180, -160)
        for k, val in enumerate((0.28, 0.80, 0.0, 1.0), 1):
            em_map.inputs[k].default_value = val

        em_pow = nt.nodes.new("ShaderNodeMath")
        em_pow.operation = "POWER"
        em_pow.location = (20, -160)
        em_pow.inputs[1].default_value = 2.8

        em_mul = nt.nodes.new("ShaderNodeMath")
        em_mul.operation = "MULTIPLY"
        em_mul.location = (160, -160)
        em_mul.inputs[1].default_value = emit_strength

        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.location = (20, -380)
        ramp.color_ramp.elements[0].position = 0.0
        ramp.color_ramp.elements[0].color = deep_col
        ramp.color_ramp.elements[1].position = 0.92
        ramp.color_ramp.elements[1].color = hot_col

        nt.links.new(tc.outputs["Object"], vlen.inputs[0])
        nt.links.new(vlen.outputs["Value"], radial.inputs["Value"])
        nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
        nt.links.new(noise.outputs["Fac"], n_map.inputs["Value"])
        nt.links.new(radial.outputs["Result"], sub.inputs[0])
        nt.links.new(n_map.outputs["Result"], sub.inputs[1])
        nt.links.new(sub.outputs["Value"], den_mul.inputs[0])
        nt.links.new(den_mul.outputs["Value"], vol.inputs["Density"])
        nt.links.new(sub.outputs["Value"], em_map.inputs["Value"])
        nt.links.new(em_map.outputs["Result"], em_pow.inputs[0])
        nt.links.new(em_pow.outputs["Value"], em_mul.inputs[0])
        nt.links.new(em_mul.outputs["Value"], vol.inputs["Emission Strength"])
        nt.links.new(em_map.outputs["Result"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], vol.inputs["Emission Color"])
        nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
        return m

    top_seam_smoke_mat = make_backlit_ember_smoke(
        "Top seam ember smoke",
        emit_strength=1.55,
        density_mul=0.58,
        deep_col=(0.45, 0.08, 0.01, 1.0),
        hot_col=(1.0, 0.44, 0.09, 1.0),
    )
    vent_ember_smoke_mat = make_backlit_ember_smoke(
        "Vent ember smoke",
        emit_strength=2.8,
        density_mul=0.48,
        deep_col=(0.55, 0.10, 0.01, 1.0),
        hot_col=(1.0, 0.50, 0.10, 1.0),
    )

    # -----------------------------------------------------------------------
    # 3. Crisp Luminous Mach Shockwave Pressure Rings + Smoke/Steam/Coal + Tracers
    # -----------------------------------------------------------------------
    pressure = bpy.data.materials.get("Pressure")
    if pressure and pressure.node_tree:
        pnt = pressure.node_tree
        pnt.nodes["Emission"].inputs["Color"].default_value = (0.94, 0.96, 1.0, 1.0)
        pnt.nodes["Emission"].inputs["Strength"].default_value = 1.55
        pnt.nodes["Map Range"].inputs["To Min"].default_value = 0.045
        pnt.nodes["Map Range"].inputs["To Max"].default_value = 0.34

    pfringe = bpy.data.materials.get("Pressure fringe")
    if pfringe and pfringe.node_tree:
        pnt = pfringe.node_tree
        pnt.nodes["Emission"].inputs["Color"].default_value = (0.92, 0.95, 1.0, 1.0)
        pnt.nodes["Emission"].inputs["Strength"].default_value = 1.15
        pnt.nodes["Map Range"].inputs["To Min"].default_value = 0.014
        pnt.nodes["Map Range"].inputs["To Max"].default_value = 0.085

    tracer = bpy.data.materials.get("vfx_tracer")
    if tracer and tracer.node_tree:
        tb = next((n for n in tracer.node_tree.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled"), None)
        if tb:
            tb.inputs["Base Color"].default_value = (1.0, 0.65, 0.22, 1.0)
            tb.inputs["Emission Color"].default_value = (1.0, 0.58, 0.16, 1.0)
            tb.inputs["Emission Strength"].default_value = 34.0

    steam = bpy.data.materials.get("Steam")
    if steam and steam.node_tree:
        snt = steam.node_tree
        snt.nodes["Principled Volume"].inputs["Color"].default_value = (0.74, 0.70, 0.67, 1.0)
        snt.nodes["Principled Volume"].inputs["Anisotropy"].default_value = 0.60
        snt.nodes["Noise Texture"].inputs["Scale"].default_value = 7.4
        snt.nodes["Noise Texture"].inputs["Distortion"].default_value = 0.45
        snt.nodes["Math.002"].inputs[1].default_value = 0.46

    soot = bpy.data.materials.get("Soot")
    if soot and soot.node_tree:
        snt = soot.node_tree
        pv = next((n for n in snt.nodes if n.bl_idname == "ShaderNodeVolumePrincipled"), None)
        if pv:
            pv.inputs["Color"].default_value = (0.42, 0.37, 0.35, 1.0)
            pv.inputs["Anisotropy"].default_value = 0.50
        if "Math.002" in snt.nodes:
            snt.nodes["Math.002"].inputs[1].default_value *= 0.75

    coal = bpy.data.materials.get("Coal")
    if coal and coal.node_tree:
        cnt = coal.node_tree
        cnt.nodes["Principled Volume"].inputs["Color"].default_value = (0.35, 0.32, 0.31, 1.0)
        cnt.nodes["Principled Volume"].inputs["Anisotropy"].default_value = 0.46
        cnt.nodes["Noise Texture"].inputs["Scale"].default_value = 6.2
        cnt.nodes["Noise Texture"].inputs["Distortion"].default_value = 0.42
        cnt.nodes["Math.002"].inputs[1].default_value = 0.30

    # -----------------------------------------------------------------------
    # 4. Surgical Discharge Object Cleanup
    # -----------------------------------------------------------------------
    bore_ys = (-6.44, 0.0, 6.44)
    bore_z = 13.72

    def pull_toward_bore(o, factor_y, factor_z):
        by = min(bore_ys, key=lambda y: abs(o.location.y - y))
        o.location.y = by + (o.location.y - by) * factor_y
        o.location.z = bore_z + (o.location.z - bore_z) * factor_z

    for o in list(s.objects):
        n = o.name.split(".")[0]
        if n in ("Backlit gas", "Blowback flame"):
            if o.location.z > 14.10:
                o.location.z -= 0.55
            o.scale.x *= 1.15
            o.scale.y *= 0.68
            o.scale.z *= 0.50
            for slot in o.material_slots:
                slot.material = top_seam_smoke_mat
        elif n in ("Sheared gas", "Vented flame"):
            o.scale.x *= 1.10
            o.scale.y *= 0.65
            o.scale.z *= 0.52
            for slot in o.material_slots:
                slot.material = vent_ember_smoke_mat
        elif n == "Blowback":
            o.scale *= 0.30
        elif n == "Hot fleck":
            o.scale.x *= 0.55
            o.scale.y *= 0.55
            o.scale.z *= 0.35
        elif n == "Lower spray":
            o.scale *= 0.45
        elif n == "Flare tongue":
            pull_toward_bore(o, 0.55, 0.55)
            o.rotation_euler.y *= 0.42
            o.scale.x *= 0.50
            o.scale.y *= 0.85
            o.scale.z *= 0.85
        elif n == "Crown flare":
            pull_toward_bore(o, 0.68, 0.68)
            o.scale.x *= 0.82
            o.scale.y *= 0.72
            o.scale.z *= 0.72
        elif n == "Flame":
            pull_toward_bore(o, 0.72, 0.72)
            o.rotation_euler.y *= 0.65
            o.scale.x *= 0.86
            o.scale.y *= 0.78
            o.scale.z *= 0.78
        elif n == "Afterburn":
            pull_toward_bore(o, 0.74, 0.74)
            o.rotation_euler.y *= 0.60
            o.scale.x *= 0.88
            o.scale.y *= 0.76
            o.scale.z *= 0.76
        elif n == "Ignition core":
            o.scale.x *= 1.06
            o.scale.y *= 0.86
            o.scale.z *= 0.86
        elif n == "Expanding vapor":
            o.scale *= 1.18
        elif n == "Smoke":
            o.scale *= 0.68
        elif n == "Blowback mist":
            o.location.z += 0.45
            o.scale *= 0.70
        elif n == "Ion trail":
            o.scale.z *= 1.24

    # -----------------------------------------------------------------------
    # 5. Lighting & Atmosphere (Item 3)
    # -----------------------------------------------------------------------
    for o in list(s.objects):
        if o.type != "LIGHT":
            continue
        base = o.name.split(".")[0]
        if base == "Flash":
            o.data.color = (1.0, 0.56, 0.30)
            o.data.energy *= 0.96
        elif base == "Plate reflection":
            o.data.energy *= 1.10
        elif base == "Indirect flash from vented charge":
            o.data.color = (1.0, 0.50, 0.22)
            o.data.energy *= 1.08
        elif o.name == "SunsetKeySun":
            o.data.energy = 13.4
            o.data.color = (1.0, 0.73, 0.44)
        elif o.name == "Late sunlight":
            o.data.energy = 4400.0
        elif o.name == "Late cloud":
            o.data.energy = 3600.0
        elif o.name == "Horizon amber":
            o.data.energy = 138000.0
        elif o.name == "Reflected light from the aft clouds":
            o.data.energy = 20500.0
        elif o.name == "Keel fill":
            o.data.energy = 12600.0
        elif o.name == "Underbelly sky":
            o.data.energy = 7200.0

    # -----------------------------------------------------------------------
    # 6. Delicate Pinpoint Sparks & Recessed Inter-Barrel Warm Glow
    # -----------------------------------------------------------------------
    hot_grit_mat = new_node_material("Hot grit")
    sh = hot_grit_mat.node_tree.nodes["Principled BSDF"]
    sh.inputs["Emission Color"].default_value = (1.0, 0.44, 0.11, 1.0)
    sh.inputs["Emission Strength"].default_value = 22.0

    white_spark_mat = new_node_material("White spark")
    sh2 = white_spark_mat.node_tree.nodes["Principled BSDF"]
    sh2.inputs["Emission Color"].default_value = (1.0, 0.84, 0.48, 1.0)
    sh2.inputs["Emission Strength"].default_value = 34.0

    def add_ember_cloud(name, mat, matrix_world, specs):
        verts = []
        faces = []
        for p, axis, radius in specs:
            a = len(verts)
            verts.extend(
                matrix_world @ v
                for v in (
                    p - axis,
                    p + axis,
                    p + Vector((0, radius, 0)),
                    p + Vector((0, 0, radius)),
                    p - Vector((0, radius, 0)),
                    p - Vector((0, 0, radius)),
                )
            )
            for k in range(4):
                q = a + 2 + k
                h = a + 2 + (k + 1) % 4
                faces.extend([(a, h, q), (a + 1, q, h)])
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        o = bpy.data.objects.new(name, mesh)
        s.collection.objects.link(o)
        o.visible_shadow = False
        mesh.materials.append(mat)
        return o

    for i, (y, z) in enumerate([(0.0, 1.18), (-1.23, 0.52), (-0.62, -1.22)]):
        b = s.objects[["Bore", "Bore.001", "Bore.002"][i]]
        orange_specs = []
        white_specs = []
        for j in range(420):
            t = rng.gauss(5.4, 2.2)
            spread = 0.08 if j < 220 else 0.52
            p = Vector(
                (-30.48 + t, y + rng.gauss(0, spread), z + rng.gauss(0, spread) + 0.028 * (t - 5.5) ** 2)
            )
            radius = u(0.0025, 0.0095)
            length = u(0.022, 0.13)
            if j >= 220:
                length *= 1.25
                p.z += u(-0.28, 0.36)
            axis = Vector((length, u(-0.035, 0.035), u(-0.055, 0.055) + 0.016 * (t - 5.5)))
            if j % 5 == 0 and t < 6.4:
                white_specs.append((p, axis * 0.8, radius * 0.85))
            else:
                orange_specs.append((p, axis, radius))
        add_ember_cloud(f"Entrained embers {i}", hot_grit_mat, b.matrix_world, orange_specs)
        add_ember_cloud(f"Core sparks {i}", white_spark_mat, b.matrix_world, white_specs)

        light = bpy.data.lights.new(f"Vented charge {i}", "POINT")
        light.color = (1.0, 0.42, 0.12)
        light.energy = 2300.0
        light.shadow_soft_size = 1.6
        lo_obj = bpy.data.objects.new(f"Vented charge {i}", light)
        s.collection.objects.link(lo_obj)
        lo_obj.location = b.matrix_world @ Vector((-23.8, y * 1.32, z * 1.40))
        lo_obj.visible_glossy = False

    gap_orange = []
    gap_white = []
    for gy, energy in ((-3.22, 2600.0), (3.22, 1800.0)):
        gl = bpy.data.lights.new(f"Interbarrel firelight {gy:+.1f}", "POINT")
        gl.color = (1.0, 0.36, 0.07)
        gl.energy = energy
        gl.shadow_soft_size = 1.85
        go = bpy.data.objects.new(f"Interbarrel firelight {gy:+.1f}", gl)
        s.collection.objects.link(go)
        go.location = Vector((-30.4, gy, 13.55))
        go.visible_glossy = False

        for j in range(130):
            px = u(-34.6, -24.5)
            py = gy + rng.gauss(0, 0.45)
            pz = 13.55 + rng.gauss(0, 0.32)
            rad = u(0.0025, 0.0085)
            ln = u(0.018, 0.09)
            ax = Vector((ln, u(-0.025, 0.025), u(-0.03, 0.045)))
            (gap_white if j % 6 == 0 else gap_orange).append((Vector((px, py, pz)), ax, rad))

    for j in range(85):
        px = u(-35.0, -23.0)
        py = -6.2 + rng.gauss(0, 0.90)
        pz = 15.05 + abs(rng.gauss(0, 0.65))
        rad = u(0.0025, 0.008)
        ln = u(0.012, 0.045)
        ax = Vector((ln, u(-0.02, 0.02), u(-0.015, 0.035)))
        (gap_white if j % 5 == 0 else gap_orange).append((Vector((px, py, pz)), ax, rad))

    add_ember_cloud("Interbarrel embers", hot_grit_mat, Matrix.Identity(4), gap_orange)
    add_ember_cloud("Interbarrel white sparks", white_spark_mat, Matrix.Identity(4), gap_white)

    s["neutron_leviathan_pass43_applied"] = True

    v = s.view_settings.view_transform
    look = s.view_settings.look
    art.configure_cycles(args.samples, args.width, args.height, s.view_settings.exposure)
    s.cycles.transparent_max_bounces = 32
    s.view_settings.view_transform = v
    s.view_settings.look = look
    s.render.filepath = "//Leviathan-" + label + ".png"
    bpy.ops.wm.save_as_mainfile(
        filepath=str(out_dir / (label + ".blend")), compress=True, relative_remap=False
    )
    if not args.no_render:
        s.render.filepath = str(out_dir / (label + ".png"))
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
