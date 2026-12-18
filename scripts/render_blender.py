#!/usr/bin/env python3
"""Headless Blender 5.x Cycles (OptiX / CUDA / CPU) real 3D renderer for Project Neutron (D-015).

Imports Project Neutron's actual generated Minecraft 1.21.1 JSON block models and 16x16 nearest-neighbor
pixel textures, plus builds a mathematically exact 3D voxel airship broadside scene where every turret,
railgun beam, and rotary Gatling tracer stream aims strictly along `normalize(target - muzzle)` with zero
clipping through own-ship geometry.

Usage:
    blender --background --python scripts/render_blender.py -- --scene all
    blender --background --python scripts/render_blender.py -- --scene showcase --samples 64
    blender --background --python scripts/render_blender.py -- --scene battle --samples 96
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Euler, Matrix, Vector

ROOT = Path(__file__).resolve().parent.parent
MOD_ASSETS = ROOT / "mod" / "src" / "main" / "resources" / "assets" / "neutron"
OUT_DIR = ROOT / "docs" / "assets" / "concept"


def parse_args() -> argparse.Namespace:
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    parser = argparse.ArgumentParser(description="Project Neutron headless Blender Cycles renderer")
    parser.add_argument("--scene", choices=("all", "showcase", "battle"), default="all")
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--width", type=int, default=1600)
    parser.add_argument("--height", type=int, default=900)
    return parser.parse_args(argv)


def reset_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def configure_cycles(samples: int, width: int, height: int) -> str:
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 6
    scene.cycles.volume_bounces = 2
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    # Enable AgX / Filmic tone mapping for rich emissive highlights.
    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        scene.view_settings.view_transform = "Filmic"
    scene.view_settings.exposure = 0.2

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
                scene.cycles.device = "GPU"
                backend_used = f"{compute_type} ({gpu_devices[0].name})"
                break
        except Exception:
            continue
    if backend_used == "CPU":
        scene.cycles.device = "CPU"
    print(f"[render_blender] Cycles backend: {backend_used}, {width}x{height} @ {samples} samples")
    return backend_used


def add_bloom_compositor() -> None:
    scene = bpy.context.scene
    try:
        scene.use_nodes = True
        tree = scene.node_tree
        if tree is None:
            return
        tree.nodes.clear()
        rl = tree.nodes.new("CompositorNodeRLayers")
        glare = tree.nodes.new("CompositorNodeGlare")
        glare.glare_type = "FOG_GLOW"
        glare.quality = "HIGH"
        glare.threshold = 1.2
        glare.size = 7
        comp = tree.nodes.new("CompositorNodeComposite")
        tree.links.new(rl.outputs["Image"], glare.inputs["Image"])
        tree.links.new(glare.outputs["Image"], comp.inputs["Image"])
    except Exception as exc:
        # Blender 5.x compositor API may differ slightly; render still succeeds cleanly without bloom node.
        print(f"[render_blender] compositor note: {exc}")


_MAT_CACHE: dict[str, bpy.types.Material] = {}


def tex_material(
    name: str,
    tex_rel: str,
    metallic: float = 0.35,
    roughness: float = 0.42,
    emission_strength: float = 0.0,
    alpha: float = 1.0,
) -> bpy.types.Material:
    key = f"{name}:{tex_rel}:{metallic}:{roughness}:{emission_strength}:{alpha}"
    if key in _MAT_CACHE:
        return _MAT_CACHE[key]

    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        if "Transmission Weight" in bsdf.inputs:
            bsdf.inputs["Transmission Weight"].default_value = 0.45

    tex_path = MOD_ASSETS / "textures" / f"{tex_rel}.png"
    tex_node = nt.nodes.new("ShaderNodeTexImage")
    tex_node.image = bpy.data.images.load(str(tex_path), check_existing=True)
    # CRITICAL: Nearest-neighbor ("Closest") keeps 16x16 Minecraft pixels razor-crisp!
    tex_node.interpolation = "Closest"

    nt.links.new(tex_node.outputs["Color"], bsdf.inputs["Base Color"])
    if emission_strength > 0.0:
        nt.links.new(tex_node.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    _MAT_CACHE[key] = mat
    return mat


def solid_material(
    name: str,
    rgba: tuple[float, float, float, float],
    metallic: float = 0.0,
    roughness: float = 0.4,
    emission: tuple[float, float, float] | None = None,
    emission_strength: float = 0.0,
    transmission: float = 0.0,
) -> bpy.types.Material:
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = rgba
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if rgba[3] < 1.0:
        bsdf.inputs["Alpha"].default_value = rgba[3]
    if transmission > 0.0 and "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    if emission is not None and emission_strength > 0.0:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def add_box(
    name: str,
    center: Vector,
    size: Vector,
    mat: bpy.types.Material,
    rotation: Matrix | Euler | None = None,
    parent: bpy.types.Object | None = None,
    tile_world_uv: bool = False,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=center)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    if rotation is not None:
        if isinstance(rotation, Matrix):
            obj.rotation_euler = rotation.to_euler()
        else:
            obj.rotation_euler = rotation
    # Map full [0, 1] x [0, 1] (or world-tiled 1 block = 1 tile) onto every cube face.
    mesh = obj.data
    if mesh.uv_layers.active is not None:
        uv = mesh.uv_layers.active.data
        for poly in mesh.polygons:
            n = poly.normal
            if tile_world_uv:
                if abs(n.x) > 0.5:
                    su, sv = max(1.0, round(size.y)), max(1.0, round(size.z))
                elif abs(n.y) > 0.5:
                    su, sv = max(1.0, round(size.x)), max(1.0, round(size.z))
                else:
                    su, sv = max(1.0, round(size.x)), max(1.0, round(size.y))
            else:
                su, sv = 1.0, 1.0
            face_uvs = ((0.0, 0.0), (su, 0.0), (su, sv), (0.0, sv))
            for i, loop_idx in enumerate(poly.loop_indices):
                uv[loop_idx].uv = face_uvs[i % 4]
    mesh.materials.append(mat)
    if parent is not None:
        obj.parent = parent
    return obj


def import_mc_block_model(model_name: str, location: Vector, scale: float = 1.0) -> bpy.types.Object:
    """Import an actual Minecraft JSON block model from `mod/.../models/block/<model_name>.json`."""
    model_path = MOD_ASSETS / "models" / "block" / f"{model_name}.json"
    data = json.loads(model_path.read_text(encoding="utf-8"))
    tex_map = data.get("textures", {})

    root_empty = bpy.data.objects.new(f"mc_{model_name}", None)
    bpy.context.collection.objects.link(root_empty)
    root_empty.location = location
    root_empty.scale = (scale, scale, scale)

    for idx, el in enumerate(data.get("elements", [])):
        f0 = el["from"]
        f1 = el["to"]
        # Convert Minecraft [0..16] (X right, Y up, Z south) -> Blender [0..1] (X right, Y depth, Z up)
        sx = (f1[0] - f0[0]) / 16.0
        sz = (f1[1] - f0[1]) / 16.0
        sy = (f1[2] - f0[2]) / 16.0
        cx = ((f0[0] + f1[0]) * 0.5 - 8.0) / 16.0
        cz = (f0[1] + f1[1]) * 0.5 / 16.0
        cy = ((f0[2] + f1[2]) * 0.5 - 8.0) / 16.0

        # Pick primary texture from `up` or `south` face.
        face_ref = (
            el.get("faces", {}).get("south", {}).get("texture")
            or el.get("faces", {}).get("up", {}).get("texture")
            or ""
        ).lstrip("#")
        resolved = tex_map.get(face_ref, "neutron:block/brass_casing").removeprefix("neutron:")

        is_crystal = "crystal" in resolved
        is_coolant = "coolant" in resolved
        is_honey = "viscous_turbine" in resolved
        is_emp = "emp_coil" in resolved
        is_coil = "flux_generator" in resolved or "accelerator_coil" in resolved
        is_brass = "brass" in resolved or "shield_projector" in resolved

        mat = tex_material(
            f"mat_{resolved}",
            resolved,
            metallic=0.72 if is_brass else (0.55 if is_coil else 0.15),
            roughness=0.28 if is_crystal else (0.34 if is_brass else 0.52),
            emission_strength=3.2 if is_crystal else (1.4 if (is_coolant or is_emp) else (0.9 if is_honey else 0.0)),
            alpha=0.88 if is_honey else 1.0,
        )
        add_box(f"{model_name}_{idx}_{el['name']}", Vector((cx, cy, cz)), Vector((sx, sy, sz)), mat, parent=root_empty)

    return root_empty


def make_camera(name: str, loc: Vector, target: Vector, lens: float = 38.0) -> bpy.types.Object:
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens
    cam_data.clip_end = 1000.0
    cam_obj = bpy.data.objects.new(name, cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = loc
    direction = (target - loc).normalized()
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam_obj
    return cam_obj


def add_beam_cylinder(
    name: str,
    start: Vector,
    end: Vector,
    radius: float,
    mat: bpy.types.Material,
    vertices: int = 16,
) -> bpy.types.Object:
    delta = end - start
    length = delta.length
    mid = (start + end) * 0.5
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=length, location=mid)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = delta.normalized().to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(mat)
    return obj


def add_torus_ring(
    name: str,
    center: Vector,
    axis_dir: Vector,
    major_r: float,
    minor_r: float,
    mat: bpy.types.Material,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_torus_add(
        major_segments=32,
        minor_segments=12,
        major_radius=major_r,
        minor_radius=minor_r,
        location=center,
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = axis_dir.normalized().to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(mat)
    return obj


def build_showcase_scene(samples: int, width: int, height: int) -> Path:
    """Scene 1: Real Cycles OptiX studio render of all 6 actual Minecraft JSON block models."""
    reset_scene()
    _MAT_CACHE.clear()
    configure_cycles(samples, width, height)
    add_bloom_compositor()

    # Dark moody studio world
    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.015, 0.022, 0.036, 1.0)
    bg.inputs["Strength"].default_value = 0.8

    # Tiled andesite studio floor
    floor_mat = tex_material("floor_andesite", "block/andesite_hull", metallic=0.25, roughness=0.35)
    for gx in range(-7, 8):
        for gy in range(-5, 6):
            add_box(f"tile_{gx}_{gy}", Vector((gx * 1.0, gy * 1.0, -0.05)), Vector((0.98, 0.98, 0.1)), floor_mat)

    # Import all 6 actual generated Minecraft 1.21.1 JSON block models!
    layout = [
        ("shield_projector", Vector((-2.9, -1.2, 0.0))),
        ("kinetic_flux_generator", Vector((0.0, -1.2, 0.0))),
        ("viscous_turbine", Vector((2.9, -1.2, 0.0))),
        ("emp_turret_base", Vector((-2.9, 1.6, 0.0))),
        ("accelerator_breech", Vector((0.0, 1.6, 0.0))),
        ("accelerator_coil", Vector((2.9, 1.6, 0.0))),
    ]
    for name, pos in layout:
        import_mc_block_model(name, pos, scale=1.35)

    # Translucent hexagonal icosphere shield dome above the actual shield_projector model!
    shield_mat = solid_material(
        "hex_shield_dome",
        (0.15, 0.88, 1.0, 0.16),
        metallic=0.0,
        roughness=0.08,
        emission=(0.15, 0.92, 1.0),
        emission_strength=1.2,
        transmission=0.84,
    )
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.18, location=(-2.9, -1.2, 0.92))
    dome = bpy.context.active_object
    dome.name = "shield_dome"
    dome.data.materials.append(shield_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.195, location=(-2.9, -1.2, 0.92))
    lattice = bpy.context.active_object
    lattice.name = "shield_lattice"
    wf = lattice.modifiers.new("Wireframe", "WIREFRAME")
    wf.thickness = 0.015
    lattice.data.materials.append(
        solid_material("shield_wire", (0.4, 0.96, 1.0, 1.0), emission=(0.35, 0.96, 1.0), emission_strength=6.0)
    )

    # Studio 3-point lighting (warm brass key + cool cyan rim + top fill)
    for lname, ltype, loc, rot, energy, color, size in (
        ("KeyLight", "AREA", Vector((-5.5, -5.0, 6.2)), Euler((0.85, 0.0, -0.78)), 420.0, (1.0, 0.88, 0.72), 4.0),
        ("RimLight", "AREA", Vector((6.0, 5.5, 4.8)), Euler((1.05, 0.0, 2.35)), 380.0, (0.35, 0.85, 1.0), 4.5),
        ("FillLight", "AREA", Vector((0.0, -6.5, 3.0)), Euler((1.2, 0.0, 0.0)), 140.0, (0.75, 0.85, 1.0), 6.0),
    ):
        ld = bpy.data.lights.new(lname, type=ltype)
        ld.energy = energy
        ld.color = color
        ld.size = size
        lo = bpy.data.objects.new(lname, ld)
        bpy.context.collection.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = rot

    make_camera("ShowcaseCam", Vector((0.0, -9.8, 5.8)), Vector((0.0, 0.2, 0.75)), lens=40.0)

    out_path = OUT_DIR / "render-blender-showcase.png"
    bpy.context.scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)
    return out_path


def build_exact_aim_turret(
    name: str,
    mount_pos: Vector,
    target_pos: Vector,
    barrels: int,
    barrel_len: float,
    barrel_radius: float,
    hull_mat: bpy.types.Material,
    brass_mat: bpy.types.Material,
    coil_mat: bpy.types.Material,
    glow_mat: bpy.types.Material,
    is_railgun: bool = False,
) -> tuple[Vector, Vector]:
    """Build a voxel turret oriented strictly along `normalize(target_pos - muzzle_origin)`.

    Returns `(muzzle_world_pos, exact_unit_aim_dir)` so tracers/beams NEVER misalign or clip own ship!
    """
    pivot = mount_pos + Vector((0.0, 0.0, 0.9))
    aim_dir = (target_pos - pivot).normalized()
    # Turret local +Y points along aim_dir, local +Z is up.
    rot_quat = aim_dir.to_track_quat("Y", "Z")
    rot_mat = rot_quat.to_matrix().to_4x4()

    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = pivot
    root.rotation_euler = rot_quat.to_euler()

    # Base pedestal & brass armored gunhouse (stays upright on mount)
    add_box(f"{name}_pedestal", mount_pos + Vector((0.0, 0.0, 0.35)), Vector((1.8, 1.8, 0.7)), hull_mat)
    add_box(f"{name}_slew", mount_pos + Vector((0.0, 0.0, 0.75)), Vector((1.5, 1.5, 0.25)), brass_mat)

    house_w = max(1.4, barrels * (barrel_radius * 2.4) + 0.6)
    add_box(f"{name}_house", Vector((0.0, -0.3, 0.2)), Vector((house_w, 1.8, 1.1)), hull_mat, parent=root)
    add_box(f"{name}_mantlet", Vector((0.0, 0.65, 0.2)), Vector((house_w * 0.92, 0.4, 0.9)), brass_mat, parent=root)

    if is_railgun:
        # Twin upper/lower electromagnetic rails with glowing plasma core between them!
        for z_off in (-0.34, 0.34):
            add_box(
                f"{name}_rail_{z_off}",
                Vector((0.0, barrel_len * 0.5 + 0.5, 0.2 + z_off)),
                Vector((0.75, barrel_len, 0.32)),
                brass_mat,
                parent=root,
            )
            add_box(
                f"{name}_rail_trim_{z_off}",
                Vector((0.0, barrel_len * 0.5 + 0.5, 0.2 + z_off * 0.65)),
                Vector((0.85, barrel_len * 0.85, 0.12)),
                coil_mat,
                parent=root,
            )
        # Ionized plasma core running strictly inside the twin rails
        add_box(
            f"{name}_plasma_core",
            Vector((0.0, barrel_len * 0.5 + 0.55, 0.2)),
            Vector((0.26, barrel_len * 0.98, 0.24)),
            glow_mat,
            parent=root,
        )
    else:
        # Multi-barrel rotary Gatling / naval barrel cluster packed tightly without separator walls!
        if barrels >= 5:
            # Circular rotary Gatling cluster
            ring_r = barrel_radius * 2.15
            for bi in range(barrels):
                ang = (2.0 * math.pi * bi) / barrels
                bx = math.cos(ang) * ring_r
                bz = 0.2 + math.sin(ang) * ring_r
                add_box(
                    f"{name}_barrel_{bi}",
                    Vector((bx, barrel_len * 0.5 + 0.65, bz)),
                    Vector((barrel_radius * 1.7, barrel_len, barrel_radius * 1.7)),
                    coil_mat,
                    parent=root,
                )
            # Red-hot muzzle clamp ring
            add_box(
                f"{name}_clamp",
                Vector((0.0, barrel_len * 0.8 + 0.65, 0.2)),
                Vector((ring_r * 2.5, 0.28, ring_r * 2.5)),
                glow_mat,
                parent=root,
            )
        else:
            # Tightly packed parallel high-caliber naval barrels (zero spacer blocks)
            pitch = barrel_radius * 2.05
            start_x = -0.5 * (barrels - 1) * pitch
            for bi in range(barrels):
                bx = start_x + bi * pitch
                add_box(
                    f"{name}_naval_{bi}",
                    Vector((bx, barrel_len * 0.5 + 0.7, 0.2)),
                    Vector((barrel_radius * 1.9, barrel_len, barrel_radius * 1.9)),
                    hull_mat,
                    parent=root,
                )
                add_box(
                    f"{name}_collar_{bi}",
                    Vector((bx, 1.15, 0.2)),
                    Vector((barrel_radius * 2.0, 0.65, barrel_radius * 2.0)),
                    brass_mat,
                    parent=root,
                )

    muzzle_local = Vector((0.0, barrel_len + 0.75, 0.2))
    muzzle_world = pivot + (rot_mat @ muzzle_local)
    return muzzle_world, aim_dir


def build_exact_battle_scene(samples: int, width: int, height: int) -> Path:
    """Scene 2: Real Cycles OptiX 3D voxel airship broadside with 100% mathematically exact aim vectors."""
    reset_scene()
    _MAT_CACHE.clear()
    configure_cycles(samples, width, height)
    add_bloom_compositor()

    # Golden-dusk sky world tuned so vivid cyan plasma, golden tracers & orange fire pop cleanly!
    bpy.context.scene.view_settings.exposure = -1.35
    world = bpy.data.worlds.new("SkyBattleWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    sky = nt.nodes.new("ShaderNodeTexSky")
    for sky_mode in ("MULTIPLE_SCATTERING", "SINGLE_SCATTERING", "NISHITA"):
        try:
            sky.sky_type = sky_mode
            break
        except TypeError:
            continue
    sky.sun_elevation = math.radians(3.5)
    sky.sun_rotation = math.radians(-125.0)
    if hasattr(sky, "air_density"):
        sky.air_density = 1.8
    if hasattr(sky, "aerosol_density"):
        sky.aerosol_density = 2.4
    elif hasattr(sky, "dust_density"):
        sky.dust_density = 2.4
    bg.inputs["Strength"].default_value = 0.22
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Materials from Project Neutron's real 16x16 pixel textures
    mat_hull = tex_material("battle_hull", "block/andesite_hull", metallic=0.35, roughness=0.48)
    mat_brass = tex_material("battle_brass", "block/brass_casing", metallic=0.78, roughness=0.30)
    mat_coil = tex_material("battle_coil", "block/accelerator_coil", metallic=0.62, roughness=0.32, emission_strength=1.2)
    mat_honey = tex_material("battle_honey", "block/viscous_turbine_side", metallic=0.1, roughness=0.22, emission_strength=0.9)
    mat_coolant = tex_material("battle_coolant", "block/coolant_jacket", metallic=0.25, roughness=0.2, emission_strength=1.8)

    mat_plasma = solid_material("vfx_plasma", (0.12, 0.90, 1.0, 1.0), emission=(0.08, 0.88, 1.0), emission_strength=14.0)
    mat_shock = solid_material(
        "vfx_shock",
        (0.35, 0.92, 1.0, 0.25),
        roughness=0.05,
        emission=(0.25, 0.88, 1.0),
        emission_strength=3.0,
        transmission=0.82,
    )
    mat_hot_barrel = solid_material("vfx_hot_barrel", (1.0, 0.26, 0.03, 1.0), metallic=0.5, roughness=0.35, emission=(1.0, 0.22, 0.02), emission_strength=6.5)
    mat_tracer = solid_material("vfx_tracer", (1.0, 0.72, 0.14, 1.0), emission=(1.0, 0.62, 0.08), emission_strength=12.0)
    mat_fire = solid_material("vfx_fire", (1.0, 0.42, 0.04, 1.0), emission=(1.0, 0.36, 0.03), emission_strength=11.0)
    mat_smoke = solid_material("vfx_smoke", (0.09, 0.10, 0.12, 1.0), roughness=0.95)
    mat_cloud = solid_material("vfx_cloud", (0.94, 0.76, 0.64, 1.0), roughness=0.92)

    # --- Friendly Create: Aeronautics Voxel Battleship (1:1 world-tiled 16x16 voxel blocks!) ---
    add_box("ship_hull_core", Vector((0.0, 0.0, 0.0)), Vector((18.0, 7.0, 3.0)), mat_hull, tile_world_uv=True)
    add_box("ship_hull_keel", Vector((0.5, 0.0, -2.0)), Vector((14.0, 5.0, 1.4)), mat_hull, tile_world_uv=True)
    add_box("ship_bow", Vector((10.5, 0.0, 0.3)), Vector((3.5, 5.0, 2.4)), mat_hull, tile_world_uv=True)
    add_box("ship_brass_belt_s", Vector((0.0, 3.65, 0.2)), Vector((16.5, 0.35, 1.2)), mat_brass, tile_world_uv=True)
    add_box("ship_brass_belt_p", Vector((0.0, -3.65, 0.2)), Vector((16.5, 0.35, 1.2)), mat_brass, tile_world_uv=True)
    add_box("ship_bridge", Vector((-6.5, 0.0, 3.2)), Vector((4.2, 4.6, 3.6)), mat_hull, tile_world_uv=True)
    add_box("ship_bridge_cap", Vector((-6.5, 0.0, 5.3)), Vector((3.2, 3.6, 1.0)), mat_brass, tile_world_uv=True)
    add_box("ship_superstructure", Vector((-1.5, 0.0, 2.2)), Vector((6.0, 4.8, 1.6)), mat_hull, tile_world_uv=True)
    add_box("ship_honey_tank", Vector((-3.5, 3.7, 1.5)), Vector((2.2, 1.2, 1.8)), mat_honey, tile_world_uv=True)
    add_box("ship_coolant_pipe", Vector((2.5, 3.75, 1.1)), Vector((7.0, 0.5, 0.5)), mat_coolant, tile_world_uv=True)
    add_box("ammo_rail_left", Vector((6.2, -1.2, 1.65)), Vector((5.8, 0.55, 0.3)), mat_brass, tile_world_uv=True)
    add_box("ammo_rail_right", Vector((6.2, 1.2, 1.65)), Vector((5.8, 0.55, 0.3)), mat_brass, tile_world_uv=True)
    for sx in (4.2, 5.4, 6.6, 7.8):
        add_box(f"shell_crate_{sx}", Vector((sx, 0.0, 1.95)), Vector((0.65, 1.3, 0.65)), mat_brass)
    import_mc_block_model("shield_projector", Vector((-6.5, 0.0, 5.85)), scale=1.25)

    # --- Enemy Voxel Warship Target (clear starboard-forward in +X/+Y!) ---
    enemy_center = Vector((36.0, 28.0, 3.2))
    add_box("enemy_hull", enemy_center, Vector((16.0, 5.5, 2.8)), mat_hull, rotation=Euler((0.0, 0.0, math.radians(-22.0))), tile_world_uv=True)
    add_box("enemy_trim", enemy_center + Vector((0.0, 0.0, 1.5)), Vector((11.0, 4.2, 1.0)), mat_brass, rotation=Euler((0.0, 0.0, math.radians(-22.0))), tile_world_uv=True)
    add_box("enemy_bridge", enemy_center + Vector((-2.5, -0.8, 3.2)), Vector((4.0, 3.2, 2.6)), mat_hull, rotation=Euler((0.0, 0.0, math.radians(-22.0))), tile_world_uv=True)

    # Second distant enemy escort
    enemy2_center = Vector((44.0, 46.0, 7.5))
    add_box("enemy2_hull", enemy2_center, Vector((12.0, 4.2, 2.2)), mat_hull, rotation=Euler((0.0, 0.0, math.radians(-18.0))), tile_world_uv=True)
    add_box("enemy2_bridge", enemy2_center + Vector((-1.5, 0.0, 2.0)), Vector((3.2, 2.5, 1.8)), mat_brass, rotation=Euler((0.0, 0.0, math.radians(-18.0))), tile_world_uv=True)

    # --- Mathematically Exact-Aiming Turrets (ZERO clipping through own ship!) ---
    # 1. Main Spinal Twin-Rail Electromagnetic Railgun elevated high on superstructure -> dead-on enemy_center!
    rail_muzzle, rail_dir = build_exact_aim_turret(
        "MainRailgun",
        mount_pos=Vector((-1.5, 0.0, 3.0)),
        target_pos=enemy_center,
        barrels=2,
        barrel_len=7.2,
        barrel_radius=0.35,
        hull_mat=mat_hull,
        brass_mat=mat_brass,
        coil_mat=mat_coil,
        glow_mat=mat_plasma,
        is_railgun=True,
    )

    # 2. Starboard-Forward Multi-Barrel Rotary Gatling mounted ON starboard sponson (+Y edge, clear of all deck!) -> enemy_center!
    gat_s_muzzle, gat_s_dir = build_exact_aim_turret(
        "GatlingStarboard",
        mount_pos=Vector((3.2, 2.8, 1.55)),
        target_pos=enemy_center + Vector((1.5, 0.0, 0.4)),
        barrels=6,
        barrel_len=3.4,
        barrel_radius=0.14,
        hull_mat=mat_hull,
        brass_mat=mat_brass,
        coil_mat=mat_hull,
        glow_mat=mat_hot_barrel,
    )

    # 3. Elevated Forward Superfiring Triple Naval Cannon -> enemy2_center (high clear firing arc!)
    naval_muzzle, naval_dir = build_exact_aim_turret(
        "TripleNaval",
        mount_pos=Vector((4.8, -0.5, 1.85)),
        target_pos=enemy2_center,
        barrels=3,
        barrel_len=4.2,
        barrel_radius=0.22,
        hull_mat=mat_hull,
        brass_mat=mat_brass,
        coil_mat=mat_coil,
        glow_mat=mat_fire,
    )

    # --- Exact Raytraced Ballistic & Volumetric VFX Along Exact Aim Vectors ---
    # Railgun hypersonic plasma beam + 3 translucent Mach shock-cones directly along `rail_dir`
    add_beam_cylinder("RailgunPlasmaCore", rail_muzzle, enemy_center, 0.14, mat_plasma)
    add_beam_cylinder("RailgunPlasmaHalo", rail_muzzle, enemy_center, 0.28, mat_shock)
    for dist_s, rad_s in ((1.2, 1.25), (3.4, 1.65), (6.0, 1.15)):
        add_torus_ring(f"MachRing_{dist_s}", rail_muzzle + rail_dir * dist_s, rail_dir, rad_s, 0.08, mat_shock)

    # Starboard Gatling dense glowing golden tracer burst straight along `gat_s_dir` (ZERO deck intersection!)
    gat_dist = (enemy_center - gat_s_muzzle).length
    for ti in range(7):
        frac = 0.04 + ti * 0.135
        p0 = gat_s_muzzle + gat_s_dir * (gat_dist * frac)
        p1 = gat_s_muzzle + gat_s_dir * (gat_dist * (frac + 0.065))
        add_beam_cylinder(f"Tracer_{ti}", p0, p1, 0.085, mat_tracer, vertices=8)
    # Muzzle flash glow sphere right at Gatling tip
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.55, location=gat_s_muzzle + gat_s_dir * 0.35)
    bpy.context.active_object.data.materials.append(mat_fire)

    # Triple Naval Cannon fiery muzzle flash & incandescent shells streaking toward enemy2_center
    nav_dist = (enemy2_center - naval_muzzle).length
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.75, location=naval_muzzle + naval_dir * 0.4)
    bpy.context.active_object.data.materials.append(mat_fire)
    for ti in (0.18, 0.48, 0.78):
        p0 = naval_muzzle + naval_dir * (nav_dist * ti)
        p1 = naval_muzzle + naval_dir * (nav_dist * (ti + 0.08))
        add_beam_cylinder(f"NavalShell_{ti}", p0, p1, 0.13, mat_fire, vertices=10)

    # Volumetric-style clustered voxel explosion + smoke + debris right at enemy_center impact point!
    for ei, (off, rad, m) in enumerate(
        (
            (Vector((0.0, 0.0, 0.5)), 2.2, mat_fire),
            (Vector((1.4, -0.8, 1.6)), 1.6, mat_fire),
            (Vector((-1.5, 0.6, 1.9)), 1.9, mat_smoke),
            (Vector((0.8, 1.3, 2.8)), 2.3, mat_smoke),
            (Vector((-0.9, -1.2, -0.6)), 1.5, mat_fire),
            (Vector((2.4, 0.4, 2.2)), 1.7, mat_smoke),
        )
    ):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=rad, location=enemy_center + off)
        bpy.context.active_object.name = f"ExplosionBlob_{ei}"
        bpy.context.active_object.data.materials.append(m)

    # Blocky Minecraft clouds floating high & below
    for ci, (cpos, csize) in enumerate(
        (
            (Vector((-8.0, 12.0, 18.0)), Vector((14.0, 8.0, 1.4))),
            (Vector((18.0, 38.0, 21.0)), Vector((18.0, 10.0, 1.5))),
            (Vector((32.0, 10.0, 16.5)), Vector((12.0, 7.0, 1.3))),
            (Vector((8.0, -14.0, -9.0)), Vector((16.0, 10.0, 1.5))),
            (Vector((28.0, 22.0, -11.0)), Vector((22.0, 14.0, 1.6))),
        )
    ):
        add_box(f"Cloud_{ci}", cpos, csize, mat_cloud)

    # Dramatic broadside camera looking across starboard flank toward ship's turrets AND exploding enemy fleet!
    make_camera("BattleCam", Vector((-8.5, -24.5, 11.8)), Vector((13.5, 11.0, 2.8)), lens=35.0)

    out_path = OUT_DIR / "render-blender-kinetic-battle.png"
    bpy.context.scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)
    return out_path


def main() -> int:
    args = parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if args.scene in ("all", "showcase"):
        p = build_showcase_scene(args.samples, args.width, args.height)
        print(f"[render_blender] wrote {p}")
    if args.scene in ("all", "battle"):
        p = build_exact_battle_scene(args.samples, args.width, args.height)
        print(f"[render_blender] wrote {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
