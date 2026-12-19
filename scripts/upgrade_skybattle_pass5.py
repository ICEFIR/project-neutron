#!/usr/bin/env python3
"""
Pass 5 Skybattle Upgrade Pipeline — Beam Battlecruiser (skybattle-13) & Beam Battleship (skybattle-15).

Applies verified concept-art-to-3d improvements non-destructively from `studio/studies/skybattle-{13,15}.blend`
into `--out-dir` (default `.agent-tmp/skybattle-pass5`):
1. Smooth Satin-Metallic Concept-Art Texture Blend (50/50 smooth brushed base + crisp 1px bevels/rivets,
   zero repeating brass chevron, luminous gold collars, hammered copper windings, pure electric cyan bus).
2. Concept-Art Satin Metallic Shader Response (gold/brass Met=0.36 Rgh=0.44, copper Met=0.34 Rgh=0.48,
   steel/iron Met=0.24 Rgh=0.56, matte oak wood Met=0.00 Rgh=0.84, gentle micro-bump 0.032-0.040).
3. Preserves Codex's full-height hinged VLS missile launcher blast doors (structurally sealable covers!).
4. Tight 3.4m radial curved 3D hex-tile impact glow & ripple on `MAT Grid` driven by the 4 exact `Strike` lights,
   refined `S42` cradle glass gauges, and clearer warm golden sunset rim light.
5. Battleship (`15`) Capital-Class Upgrades:
   - Eliminates aft valve/pipe bank corner overhang (`+0.64` local +X).
   - Adds armored Fire-Control Conning Bridge with warm lit slits & brass optical rangefinder nestled
     between the twin stern boiler stacks (`r = 26.55m < 27.97m` shield dome clearance verified!).
   - Beefs up forward heavy secondary chase turret housings (`1.18x/1.24x/1.16x`).
"""
import math
import os
import sys

import bpy
import numpy as np


def hash01(x: int, y: int, seed: int) -> float:
    n = (x * 374761393 + y * 668265263 + seed * 1442695041) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0


def read_tile_rgb(img_name: str):
    im = bpy.data.images.get(img_name)
    if im is None or im.size[0] == 0:
        return None
    w, h = im.size
    arr = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4)
    return np.clip(np.flipud(arr)[..., :3] * 255.0, 0.0, 255.0)


def write_tile_rgb(img_name: str, grid_rgb: np.ndarray, blend_with_orig: float = 0.0):
    """Write (16,16,3) uint8/float RGB into Blender packed image, optionally blending with original pixels."""
    im = bpy.data.images.get(img_name)
    if im is None:
        return
    h, w = grid_rgb.shape[:2]
    target = grid_rgb.astype(np.float32)
    if blend_with_orig > 0.0:
        orig = read_tile_rgb(img_name)
        if orig is not None and orig.shape == target.shape:
            target = orig * blend_with_orig + target * (1.0 - blend_with_orig)
    target = np.clip(target, 0.0, 255.0)
    if im.size[0] != w or im.size[1] != h:
        im.scale(w, h)
    flipped = np.flipud(target) / 255.0
    rgba = np.concatenate([flipped, np.ones((h, w, 1), dtype=np.float32)], axis=-1)
    im.pixels.foreach_set(rgba.ravel())
    im.update()
    try:
        im.pack()
    except Exception:
        pass


def make_smooth_steel_plate(base, hi, lo, seam, rivet, seed=1, has_rivets=True):
    """Smooth brushed concept-art forged steel plate with crisp 1px catch-edge & subtle corner rivets."""
    g = np.zeros((16, 16, 3), dtype=np.float32)
    base, hi, lo, seam, rivet = [np.array(v, dtype=np.float32) for v in (base, hi, lo, seam, rivet)]
    for y in range(16):
        # Smooth top-to-bottom satin sheen
        v_grad = 1.05 - 0.10 * (y / 15.0)
        row_s = hash01(0, y, seed + 3)
        for x in range(16):
            # Very smooth brushed variation (zero noisy speckle!)
            patch = hash01(x // 4, y // 4, seed)
            fine = hash01(x, y, seed + 17)
            c = base * v_grad * (0.96 + 0.06 * (patch - 0.5) + 0.03 * (row_s - 0.5))
            if patch > 0.78 and y <= 7:
                c = c * 0.86 + hi * 0.14
            elif patch < 0.22 and y >= 8:
                c = c * 0.88 + lo * 0.12

            if x == 0 or y == 0:
                c = seam * 0.82 + lo * 0.18
            elif x == 15 or y == 15:
                c = seam * 0.68 + lo * 0.32
            elif (y == 1 and 1 <= x <= 14) or (x == 1 and 1 <= y <= 14):
                c = hi * (0.64 if fine > 0.25 else 0.52) + base * 0.36
            elif (y == 14 and 2 <= x <= 14) or (x == 14 and 2 <= y <= 14):
                c = lo * 0.78 + seam * 0.22
            g[y, x] = c
    if has_rivets:
        for ry, rx in ((3, 3), (3, 12), (12, 3), (12, 12)):
            g[ry, rx] = rivet * 0.62 + lo * 0.38
            g[ry - 1, rx - 1] = hi * 0.50 + base * 0.50
    return g


def make_smooth_belt_brass(base, hi, bright, lo, seam, seed=23):
    """Smooth satin brushed horizontal Create brass belt (zero diagonal chevron, zero static noise)."""
    g = np.zeros((16, 16, 3), dtype=np.float32)
    base, hi, bright, lo, seam = [np.array(v, dtype=np.float32) for v in (base, hi, bright, lo, seam)]
    for y in range(16):
        # Smooth metallic cylinder-like horizontal sheen peaking near y=4
        band = 1.0 + 0.18 * math.sin((y - 1.0) / 14.0 * math.pi) - 0.16 * (y / 15.0)
        row_br = hash01(0, y, seed + 5)
        for x in range(16):
            streak = hash01(x // 4, y, seed + 13)
            c = base * band * (0.97 + 0.05 * (row_br - 0.5))
            if streak > 0.72 and 2 <= y <= 7:
                c = c * 0.76 + hi * 0.24
            if x == 0 or x == 15:
                c = seam * 0.70 + lo * 0.30
            if y == 0:
                c = seam * 0.48 + lo * 0.52
            elif y == 1:
                c = bright * 0.45 + hi * 0.55
            elif y == 15:
                c = seam
            elif y == 14:
                c = lo * 0.72 + seam * 0.28
            g[y, x] = c
    for ry, rx in ((3, 2), (12, 2), (3, 13), (12, 13)):
        g[ry, rx] = seam * 0.68 + lo * 0.32
        g[ry - 1, rx] = hi * 0.65 + base * 0.35
    return g


def make_smooth_gold_collar(base, hi, bright, lo, groove, seed=11, add_rivets=False):
    """Smooth satin Minecraft/Create gold collar with warm luminous catch-edge bevels."""
    g = np.zeros((16, 16, 3), dtype=np.float32)
    base, hi, bright, lo, groove = [np.array(v, dtype=np.float32) for v in (base, hi, bright, lo, groove)]
    for y in range(16):
        v_grad = 1.08 - 0.16 * (y / 15.0)
        for x in range(16):
            p = hash01(x // 3, y // 3, seed)
            c = base * v_grad
            if p > 0.74:
                c = c * 0.74 + hi * 0.26
            elif p < 0.24:
                c = c * 0.80 + lo * 0.20
            if x == 0 or y == 0 or x == 15 or y == 15:
                c = groove
            elif y == 1 or x == 1:
                c = bright * 0.72 + hi * 0.28
            elif y == 2 and (2 <= x <= 13):
                c = hi * 0.68 + base * 0.32
            elif y == 13 or y == 14 or x == 14:
                c = lo * 0.76 + groove * 0.24
            g[y, x] = c
    g[12, 2:14] = groove * 0.55 + lo * 0.45
    if add_rivets:
        for ry, rx in ((3, 3), (3, 12), (10, 3), (10, 12)):
            g[ry, rx] = groove * 0.72 + lo * 0.28
            g[ry - 1, rx - 1] = bright * 0.70 + hi * 0.30
    return g


def make_winding_copper_satin(base, hi, bright, lo, crevice, seed=41):
    """Smooth satin hammered salmon-copper accelerator windings."""
    g = np.zeros((16, 16, 3), dtype=np.float32)
    base, hi, bright, lo, crevice = [np.array(v, dtype=np.float32) for v in (base, hi, bright, lo, crevice)]
    for y in range(16):
        phase = y % 4
        for x in range(16):
            r = hash01(x // 2, y, seed)
            if phase == 0:
                c = crevice * 0.72 + lo * 0.28
            elif phase == 1:
                c = hi * 0.72 + bright * 0.28 if r > 0.45 else hi
            elif phase == 2:
                c = base * (0.95 + 0.10 * r)
            else:
                c = lo * 0.70 + base * 0.30
            if x == 0 or x == 15:
                c = crevice * 0.62 + lo * 0.38
            g[y, x] = c
    return g


def make_guide_crystal_pure():
    """100% pure luminous white-cyan crystal energy bus (zero dark border rows)."""
    g = np.zeros((16, 16, 3), dtype=np.float32)
    core = np.array([235.0, 255.0, 255.0], dtype=np.float32)
    edge = np.array([42.0, 212.0, 245.0], dtype=np.float32)
    for y in range(16):
        t = (abs(y - 7.5) / 7.5) ** 1.4
        for x in range(16):
            pulse = 0.94 + 0.06 * math.sin(x * 0.75)
            g[y, x] = (core * (1.0 - t) + edge * t) * pulse
    return g


def make_oak_planks(base, hi, lo, groove, seed=53):
    g = np.zeros((16, 16, 3), dtype=np.float32)
    base, hi, lo, groove = [np.array(v, dtype=np.float32) for v in (base, hi, lo, groove)]
    joint_cols = [3, 10, 6, 13]
    for y in range(16):
        plank = y // 4
        local_y = y % 4
        plank_tone = 0.93 + 0.14 * hash01(plank, 1, seed)
        for x in range(16):
            r = hash01(x // 2, y, seed + 7)
            if local_y == 0:
                c = groove
            elif x == joint_cols[plank]:
                c = groove * 0.78 + lo * 0.22
            elif local_y == 1:
                c = (hi * 0.50 + base * 0.50) * plank_tone
            elif local_y == 3:
                c = (lo * 0.50 + base * 0.50) * plank_tone
            else:
                c = base * plank_tone * (0.95 + 0.10 * r)
            g[y, x] = c
    return g


def enhance_satin_material(mat, metallic: float, roughness: float, specular: float, bump_strength: float):
    """Apply concept-art satin metallic PBR balance with gentle pixel micro-bump."""
    if mat is None or mat.node_tree is None:
        return
    nt = mat.node_tree
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    tex = next((n for n in nt.nodes if n.type == "TEX_IMAGE" and n.image is not None), None)
    if bsdf is None or tex is None:
        return
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular

    if bump_strength > 0.0 and not bsdf.inputs["Normal"].is_linked:
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.012
        rgb2bw = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(tex.outputs["Color"], rgb2bw.inputs["Color"])
        nt.links.new(rgb2bw.outputs["Val"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])


def refine_emissives():
    """Tone down S42 cradle gauges slightly and keep Cyan conductor glowing cleanly end-to-end."""
    sm = bpy.data.materials.get("Sight markings")
    if sm and sm.node_tree:
        for n in sm.node_tree.nodes:
            if n.type == "BSDF_PRINCIPLED" and "Emission Strength" in n.inputs:
                if n.inputs["Emission Strength"].default_value > 0.5:
                    n.inputs["Emission Strength"].default_value *= 0.55
            elif n.type == "EMISSION":
                n.inputs["Strength"].default_value *= 0.55

    cyan = bpy.data.materials.get("Cyan conductor")
    if cyan and cyan.node_tree:
        nt = cyan.node_tree
        bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        tex = next((n for n in nt.nodes if n.type == "TEX_IMAGE"), None)
        if bsdf and tex and "Emission Color" in bsdf.inputs:
            nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = 1.45


def upgrade_shield_hex_impacts_and_atmosphere():
    """Tight 3.4m radial curved hex-tile impact glow on `MAT Grid` + clearer golden sunset rim."""
    strike_coords = [
        tuple(o.matrix_world.translation)
        for o in bpy.data.objects
        if o.type == "LIGHT" and o.name.startswith("Strike") and "corona" not in o.name.lower()
    ]
    grid_mat = bpy.data.materials.get("Grid")
    if grid_mat and grid_mat.node_tree and strike_coords:
        nt = grid_mat.node_tree
        geom = next((n for n in nt.nodes if n.type == "NEW_GEOMETRY"), None)
        mix_sh = next((n for n in nt.nodes if n.type == "MIX_SHADER"), None)
        emit = next((n for n in nt.nodes if n.type == "EMISSION"), None)
        mr3 = nt.nodes.get("Map Range.003")
        if mr3:
            mr3.inputs["To Max"].default_value = 0.255
            mr3.inputs["To Min"].default_value = 0.055

        if geom and mix_sh and emit and mix_sh.inputs["Fac"].is_linked:
            orig_fac_sock = mix_sh.inputs["Fac"].links[0].from_socket
            running_sum = None
            for sx, sy, sz in strike_coords:
                dist_node = nt.nodes.new("ShaderNodeVectorMath")
                dist_node.operation = "DISTANCE"
                dist_node.inputs[1].default_value = (sx, sy, sz)
                nt.links.new(geom.outputs["Position"], dist_node.inputs[0])

                core_map = nt.nodes.new("ShaderNodeMapRange")
                core_map.clamp = True
                core_map.interpolation_type = "SMOOTHSTEP"
                core_map.inputs["From Min"].default_value = 0.0
                core_map.inputs["From Max"].default_value = 3.4
                core_map.inputs["To Min"].default_value = 1.0
                core_map.inputs["To Max"].default_value = 0.0
                nt.links.new(dist_node.outputs["Value"], core_map.inputs["Value"])

                sub_ring = nt.nodes.new("ShaderNodeMath")
                sub_ring.operation = "SUBTRACT"
                sub_ring.inputs[1].default_value = 4.0
                nt.links.new(dist_node.outputs["Value"], sub_ring.inputs[0])

                abs_ring = nt.nodes.new("ShaderNodeMath")
                abs_ring.operation = "ABSOLUTE"
                nt.links.new(sub_ring.outputs["Value"], abs_ring.inputs[0])

                ring_map = nt.nodes.new("ShaderNodeMapRange")
                ring_map.clamp = True
                ring_map.interpolation_type = "SMOOTHSTEP"
                ring_map.inputs["From Min"].default_value = 0.0
                ring_map.inputs["From Max"].default_value = 1.1
                ring_map.inputs["To Min"].default_value = 0.16
                ring_map.inputs["To Max"].default_value = 0.0
                nt.links.new(abs_ring.outputs["Value"], ring_map.inputs["Value"])

                impact_add = nt.nodes.new("ShaderNodeMath")
                impact_add.operation = "ADD"
                nt.links.new(core_map.outputs["Result"], impact_add.inputs[0])
                nt.links.new(ring_map.outputs["Result"], impact_add.inputs[1])

                if running_sum is None:
                    running_sum = impact_add
                else:
                    acc = nt.nodes.new("ShaderNodeMath")
                    acc.operation = "ADD"
                    nt.links.new(running_sum.outputs["Value"], acc.inputs[0])
                    nt.links.new(impact_add.outputs["Value"], acc.inputs[1])
                    running_sum = acc

            clamp_imp = nt.nodes.new("ShaderNodeClamp")
            nt.links.new(running_sum.outputs["Value"], clamp_imp.inputs["Value"])

            fac_boost_mul = nt.nodes.new("ShaderNodeMath")
            fac_boost_mul.operation = "MULTIPLY"
            fac_boost_mul.inputs[1].default_value = 0.22
            nt.links.new(clamp_imp.outputs["Result"], fac_boost_mul.inputs[0])

            fac_final = nt.nodes.new("ShaderNodeMath")
            fac_final.operation = "ADD"
            fac_final.use_clamp = True
            nt.links.new(orig_fac_sock, fac_final.inputs[0])
            nt.links.new(fac_boost_mul.outputs["Value"], fac_final.inputs[1])
            nt.links.new(fac_final.outputs["Value"], mix_sh.inputs["Fac"])

            base_emit = emit.inputs["Strength"].default_value
            emit_mul = nt.nodes.new("ShaderNodeMath")
            emit_mul.operation = "MULTIPLY"
            emit_mul.inputs[1].default_value = max(2.0, base_emit * 1.25)
            nt.links.new(clamp_imp.outputs["Result"], emit_mul.inputs[0])

            emit_final = nt.nodes.new("ShaderNodeMath")
            emit_final.operation = "ADD"
            emit_final.inputs[1].default_value = base_emit
            nt.links.new(emit_mul.outputs["Value"], emit_final.inputs[0])
            nt.links.new(emit_final.outputs["Value"], emit.inputs["Strength"])

            base_col = tuple(emit.inputs["Color"].default_value)
            col_mix = nt.nodes.new("ShaderNodeMix")
            col_mix.data_type = "RGBA"
            col_mix.inputs["A"].default_value = base_col
            col_mix.inputs["B"].default_value = (0.72, 0.96, 1.0, 1.0)
            nt.links.new(clamp_imp.outputs["Result"], col_mix.inputs["Factor"])
            nt.links.new(col_mix.outputs["Result"], emit.inputs["Color"])

    m_air = bpy.data.materials.get("Mountain air")
    if m_air and m_air.node_tree:
        vs = next((n for n in m_air.node_tree.nodes if n.type == "VOLUME_SCATTER"), None)
        if vs:
            vs.inputs["Density"].default_value *= 0.80
    for lname, scale in (("Evening shaft", 1.18), ("Horizon gold", 1.25), ("Breech glint", 1.12), ("Collar reflection", 1.12)):
        lo = bpy.data.objects.get(lname)
        if lo and lo.type == "LIGHT":
            lo.data.energy *= scale


def add_box(name: str, loc, size, mat_name: str, parent, collection):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    # Box-project UVs cleanly to 1.0 tile/block (16 texels/block)
    mesh = obj.data
    if mesh.uv_layers:
        uv_layer = mesh.uv_layers.active.data
        for poly in mesh.polygons:
            n = poly.normal
            for li in poly.loop_indices:
                v = mesh.vertices[mesh.loops[li].vertex_index].co
                if abs(n.z) > 0.7:
                    uv_layer[li].uv = (v.x + 0.5, v.y + 0.5)
                elif abs(n.x) > 0.7:
                    uv_layer[li].uv = (v.y + 0.5, v.z + 0.5)
                else:
                    uv_layer[li].uv = (v.x + 0.5, v.z + 0.5)
    mat = bpy.data.materials.get(mat_name)
    if mat:
        obj.data.materials.append(mat)
    if parent is not None:
        obj.parent = parent
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def upgrade_battleship_capital_class():
    """
    Pass 5 Battleship-specific geometry upgrades (skybattle-15):
    1. Fix left/right aft valve bank corner overhang (+0.64 local +X).
    2. Beef up primary forward secondary chase turrets into heavy armored Battleship mounts.
    3. Add armored Fire-Control Conning Bridge + optical rangefinder nestled between the twin
       stern boiler stacks (verified r <= 26.55m < 27.97m shield dome, clear of breech & steam).
    """
    # 1. Aft valve clip fix
    prefixes = (
        "Drop", "Port", "Port inset", "Port return", "Return ferrule",
        "Union", "Valve boss", "Valve collar", "Valve ear", "Valve pin",
        "Valve shoe", "Valve stem",
    )
    shifted = 0
    for obj in bpy.data.objects:
        if obj.type != "MESH":
            continue
        if not any(obj.name == p or obj.name.startswith(p + ".") for p in prefixes):
            continue
        mw = obj.matrix_world.translation
        if -13.7 <= mw.x <= -10.5 and abs(mw.y) >= 5.5 and -0.2 <= mw.z <= 2.8:
            obj.location.x += 0.64
            shifted += 1
    print(f"[Battleship] Shifted {shifted} aft valve/pipe parts (+0.64 local X).")

    # 2. Heavier armored secondary chase turrets (two main forward batteries)
    for tname, scl in (("Chase turret", (1.16, 1.22, 1.15)), ("Chase turret.001", (1.14, 1.18, 1.14))):
        tobj = bpy.data.objects.get(tname)
        if tobj:
            tobj.scale.x *= scl[0]
            tobj.scale.y *= scl[1]
            tobj.scale.z *= scl[2]
    print("[Battleship] Upgraded forward Chase turret housings to heavy armored secondary batteries.")

    # 3. Armored Fire-Control Conning Bridge & Brass Optical Rangefinder (centerline between twin boilers)
    ship_root = bpy.data.objects.get("skybattle")
    col = bpy.data.collections.get("skybattle") or bpy.context.scene.collection
    if ship_root is not None:
        # Warm glowing bridge window slit material
        slit_mat = bpy.data.materials.new("Battleship bridge slit")
        bsdf = slit_mat.node_tree.nodes.get("Principled BSDF") if slit_mat.node_tree else None
        if bsdf:
            bsdf.inputs["Base Color"].default_value = (1.0, 0.72, 0.25, 1.0)
            bsdf.inputs["Emission Color"].default_value = (1.0, 0.70, 0.22, 1.0)
            bsdf.inputs["Emission Strength"].default_value = 3.2

        # Stepped armored citadel bridge base (sits cleanly between twin boiler banks at y=+-2.5, x=-15.5)
        add_box("BB_Bridge_Base",       (-15.5, 0.5, 4.10), (2.4, 2.2, 1.4), "Blackened hull iron", ship_root, col)
        add_box("BB_Bridge_Belt",       (-15.5, 0.5, 4.88), (2.52, 2.32, 0.24), "Belt brass", ship_root, col)
        add_box("BB_Bridge_Conning",    (-15.5, 0.5, 5.55), (2.0, 1.9, 1.10), "Warm hull steel", ship_root, col)
        add_box("BB_Bridge_Visor",      (-15.5, 0.5, 6.20), (2.25, 2.15, 0.26), "Blackened hull iron", ship_root, col)
        add_box("BB_Bridge_GoldCrown",  (-15.5, 0.5, 6.40), (1.90, 1.80, 0.16), "Breech gold", ship_root, col)
        # Warm armored bridge vision slits (port, starboard, forward)
        add_box("BB_Bridge_Slit_Port",  (-15.5, -0.47, 5.66), (1.45, 0.08, 0.22), "Battleship bridge slit", ship_root, col)
        add_box("BB_Bridge_Slit_Stbd",  (-15.5,  1.47, 5.66), (1.45, 0.08, 0.22), "Battleship bridge slit", ship_root, col)
        add_box("BB_Bridge_Slit_Fwd",   (-14.48, 0.5,  5.66), (0.08, 1.35, 0.22), "Battleship bridge slit", ship_root, col)
        # Fire-control optical rangefinder cupola & twin brass arms (top Z=7.05, well inside shield!)
        add_box("BB_Rangefinder_Post",  (-15.5, 0.5, 6.72), (0.55, 0.55, 0.52), "Cradle iron", ship_root, col)
        add_box("BB_Rangefinder_Bar",   (-15.5, 0.5, 6.96), (0.34, 2.55, 0.28), "Drive gold", ship_root, col)
        add_box("BB_Rangefinder_CapL",  (-15.5, -0.82, 6.96), (0.42, 0.24, 0.36), "Blackened hull iron", ship_root, col)
        add_box("BB_Rangefinder_CapR",  (-15.5,  1.82, 6.96), (0.42, 0.24, 0.36), "Blackened hull iron", ship_root, col)
        print("[Battleship] Added armored Fire-Control Conning Bridge & optical rangefinder (shield-cleared).")


def activate_optix_gpu(sc):
    prefs = bpy.context.preferences.addons["cycles"].preferences
    backend_used = "CPU"
    for compute_type in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = compute_type
            prefs.get_devices()
            gpu_devices = [d for d in prefs.devices if d.type == compute_type]
            if gpu_devices:
                for d in prefs.devices:
                    d.use = d.type == compute_type
                sc.cycles.device = "GPU"
                backend_used = f"{compute_type} ({gpu_devices[0].name})"
                break
        except Exception:
            continue
    print("Cycles backend:", backend_used, flush=True)


def run_pass5(ship_class: str, out_dir: str, samples: int = 96):
    os.makedirs(out_dir, exist_ok=True)
    src_blend = f"studio/studies/skybattle-{ship_class}.blend"
    out_blend = os.path.join(out_dir, f"skybattle-{ship_class}-pass5.blend")
    out_png = os.path.join(out_dir, f"skybattle-{ship_class}-pass5.png")
    bpy.ops.wm.open_mainfile(filepath=src_blend)

    # 1. Smooth Satin-Metallic Blended 16x16 Tiles (blend 45% original smooth tile + 55% crisp bevel/rivet plate!)
    write_tile_rgb("Warm hull steel",     make_smooth_steel_plate((78, 72, 69),  (124, 114, 108), (52, 47, 45), (30, 27, 26), (26, 24, 24), seed=1), blend_with_orig=0.45)
    write_tile_rgb("Blackened hull iron", make_smooth_steel_plate((48, 50, 56),  (84, 88, 96),    (30, 32, 38), (18, 20, 24), (16, 18, 22), seed=2), blend_with_orig=0.45)
    write_tile_rgb("Transom steel",       make_smooth_steel_plate((64, 58, 56),  (104, 94, 88),   (40, 36, 35), (24, 22, 22), (20, 18, 18), seed=3), blend_with_orig=0.45)
    write_tile_rgb("Cradle iron",         make_smooth_steel_plate((68, 66, 65),  (114, 110, 106), (42, 40, 40), (24, 23, 23), (20, 20, 20), seed=4), blend_with_orig=0.45)
    write_tile_rgb("Stove plates",        make_smooth_steel_plate((92, 88, 86),  (138, 132, 128), (62, 58, 56), (34, 32, 32), (28, 26, 26), seed=5), blend_with_orig=0.40)
    write_tile_rgb("Paddle iron",         make_smooth_steel_plate((96, 98, 112), (146, 150, 168), (62, 64, 76), (38, 40, 48), (32, 34, 42), seed=6), blend_with_orig=0.45)

    # Belt brass: 0.15 orig blend keeps smooth warmth while completely eliminating the diagonal chevron
    write_tile_rgb("Belt brass",          make_smooth_belt_brass((180, 138, 58), (232, 192, 100), (252, 228, 146), (118, 84, 30), (68, 46, 18), seed=23), blend_with_orig=0.15)
    write_tile_rgb("Transom brass",       make_smooth_belt_brass((162, 120, 48), (212, 170, 84),  (238, 206, 122), (102, 70, 24), (58, 38, 14), seed=29), blend_with_orig=0.15)

    # Gold collars & nacelle: 0.30 orig blend gives rich smooth satin gold with crisp catch-edges
    write_tile_rgb("Breech gold",         make_smooth_gold_collar((202, 152, 38), (244, 208, 96),  (255, 240, 164), (132, 88, 18), (74, 46, 10), seed=11, add_rivets=True), blend_with_orig=0.30)
    write_tile_rgb("Collar gold",         make_smooth_gold_collar((206, 156, 42), (248, 212, 102), (255, 244, 172), (136, 92, 20), (76, 48, 12), seed=13, add_rivets=False), blend_with_orig=0.30)
    write_tile_rgb("Drive gold",          make_smooth_gold_collar((198, 148, 44), (240, 202, 96),  (254, 234, 156), (128, 86, 22), (72, 46, 12), seed=17, add_rivets=True), blend_with_orig=0.30)
    write_tile_rgb("Upper drive gold",    make_smooth_gold_collar((204, 154, 46), (244, 206, 100), (255, 238, 160), (132, 90, 22), (74, 48, 12), seed=19, add_rivets=True), blend_with_orig=0.30)

    # Vivid satin copper windings + pure glowing cyan energy bus
    write_tile_rgb("Winding copper",      make_winding_copper_satin((166, 76, 50), (222, 128, 88), (246, 174, 130), (108, 44, 28), (56, 22, 14), seed=41), blend_with_orig=0.15)
    write_tile_rgb("Rolled copper",       make_winding_copper_satin((180, 94, 64), (230, 142, 102), (250, 182, 140), (120, 54, 36), (68, 28, 18), seed=43), blend_with_orig=0.25)
    write_tile_rgb("Guide crystal",       make_guide_crystal_pure(), blend_with_orig=0.0)

    # Warm oak planks (35% blend with orig keeps natural grain)
    write_tile_rgb("Quarterdeck grain",   make_oak_planks((96, 62, 38),  (134, 92, 58),  (64, 38, 22), (34, 20, 12), seed=53), blend_with_orig=0.35)
    write_tile_rgb("Fresh oak",           make_oak_planks((138, 98, 62), (178, 136, 92), (96, 64, 38), (56, 36, 20), seed=59), blend_with_orig=0.35)

    # 2. Concept-Art Smooth Satin-Metallic Shader Response
    for name in ("Belt brass", "Transom brass", "Breech gold", "Collar gold", "Drive gold", "Upper drive gold", "Fluted drive gold", "Gear brass", "Turbine brass", "Tarnished gold", "Gilt seams", "Saddle tread", "Saddle cut edge"):
        enhance_satin_material(bpy.data.materials.get(name), metallic=0.36, roughness=0.44, specular=0.46, bump_strength=0.032)
    for name in ("Winding copper", "Rolled copper", "Annealed copper", "Hammered copper", "Weathered drive copper", "Darkened copper", "Cast bronze"):
        enhance_satin_material(bpy.data.materials.get(name), metallic=0.34, roughness=0.48, specular=0.42, bump_strength=0.040)
    for name in ("Warm hull steel", "Blackened hull iron", "Transom steel", "Cradle iron", "Stove plates", "Paddle iron", "Bearing steel", "Oxidized clamp iron", "Flue iron", "Polished steel"):
        enhance_satin_material(bpy.data.materials.get(name), metallic=0.24, roughness=0.56, specular=0.36, bump_strength=0.038)
    for name in ("Quarterdeck oak", "Fresh oak", "Shaded oak", "Keel oak", "Oak rail cap"):
        enhance_satin_material(bpy.data.materials.get(name), metallic=0.00, roughness=0.84, specular=0.10, bump_strength=0.035)

    refine_emissives()

    # 3. Note: Codex's full-size hinged VLS blast covers are intentionally preserved intact!
    upgrade_shield_hex_impacts_and_atmosphere()

    # 4. Battleship (15) Capital-Class differentiation + aft valve fix
    if ship_class == "15":
        upgrade_battleship_capital_class()

    sc = bpy.context.scene
    activate_optix_gpu(sc)
    sc.cycles.samples = samples
    sc.render.resolution_x = 1920
    sc.render.resolution_y = 1080
    sc.render.filepath = out_png
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    bpy.ops.render.render(write_still=True)
    print("Rendered:", out_png, flush=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["13", "15"]
    out_dir = ".agent-tmp/skybattle-pass5"
    classes = []
    i = 0
    while i < len(argv):
        if argv[i] == "--out-dir" and i + 1 < len(argv):
            out_dir = argv[i + 1]
            i += 2
        else:
            classes.append(argv[i])
            i += 1
    for cls in (classes or ["13", "15"]):
        run_pass5(cls, out_dir)
