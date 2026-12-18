#!/usr/bin/env python3
"""Headless Blender 5.x Cycles (OptiX / CUDA / CPU) real 3D renderer for Project Neutron (D-015).

Scene 1 (`showcase`):
    Imports Project Neutron's actual generated Minecraft 1.21.1 JSON block models and 16x16
    nearest-neighbor pixel textures onto an illuminated studio pedestal with a translucent
    hexagonal Energy Shield dome.

Scene 2 (`battle`):
    Builds a grand, multi-voxel Minecraft Create: Aeronautics sky-dreadnought broadside using
    culled bmesh 1m voxel geometry, crisp 16x16 nearest-neighbor pixel textures, micro-beveled
    block edges, real Cycles Principled Volume explosions & smoke plumes, stormy-blue-to-golden
    sunset voxel clouds & high-altitude snowy mountain valley, AC6 curving missile contrails,
    translucent cyan energy shield, Blender 5.x Fog Glow compositor bloom, and 100%
    mathematically exact turret aim vectors (`normalize(target - muzzle)`) verified clear of
    own-ship hull voxels.

Usage:
    blender --background --python scripts/render_blender.py -- --scene all
    blender --background --python scripts/render_blender.py -- --scene showcase --samples 64
    blender --background --python scripts/render_blender.py -- --scene battle --samples 96
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
from pathlib import Path

import bmesh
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
    parser.add_argument("--samples", type=int, default=96)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    return parser.parse_args(argv)


def reset_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


def ensure_nodes(datablock: bpy.types.Material | bpy.types.World) -> bpy.types.NodeTree:
    if datablock.node_tree is None:
        datablock.use_nodes = True
    return datablock.node_tree


def configure_cycles(samples: int, width: int, height: int, exposure: float = 0.0) -> str:
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.015
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 6
    scene.cycles.transparent_max_bounces = 10
    scene.cycles.volume_bounces = 1
    scene.cycles.volume_step_rate = 1.0
    scene.cycles.volume_max_steps = 64
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Punchy"
    except Exception:
        try:
            scene.view_settings.view_transform = "AgX"
            scene.view_settings.look = "AgX - Medium High Contrast"
        except Exception:
            scene.view_settings.view_transform = "Filmic"
    scene.view_settings.exposure = exposure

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


def add_bloom_compositor(threshold: float = 1.15, strength: float = 0.45, size: float = 0.72) -> None:
    """Attach Blender 5.x (or legacy 4.x) Fog Glow bloom compositor node tree."""
    scene = bpy.context.scene
    if hasattr(scene, "compositing_node_group"):
        ng = bpy.data.node_groups.new("NeutronBloomComp", "CompositorNodeTree")
        ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        scene.compositing_node_group = ng
        rl = ng.nodes.new("CompositorNodeRLayers")
        glare = ng.nodes.new("CompositorNodeGlare")
        glare.inputs["Type"].default_value = "Fog Glow"
        glare.inputs["Quality"].default_value = "High"
        glare.inputs["Threshold"].default_value = threshold
        glare.inputs["Strength"].default_value = strength
        glare.inputs["Size"].default_value = size
        out_node = ng.nodes.new("NodeGroupOutput")
        ng.links.new(rl.outputs["Image"], glare.inputs["Image"])
        ng.links.new(glare.outputs["Image"], out_node.inputs["Image"])
        return

    scene.use_nodes = True
    tree = scene.node_tree
    if tree is None:
        return
    tree.nodes.clear()
    rl = tree.nodes.new("CompositorNodeRLayers")
    glare = tree.nodes.new("CompositorNodeGlare")
    glare.glare_type = "FOG_GLOW"
    glare.quality = "HIGH"
    glare.threshold = threshold
    glare.size = 7
    comp = tree.nodes.new("CompositorNodeComposite")
    tree.links.new(rl.outputs["Image"], glare.inputs["Image"])
    tree.links.new(glare.outputs["Image"], comp.inputs["Image"])


_MAT_CACHE: dict[str, bpy.types.Material] = {}
_PROC_IMG_CACHE: dict[str, bpy.types.Image] = {}


def make_pixel_image(name: str, rgba_grid: list[tuple[float, float, float, float]]) -> bpy.types.Image:
    """Create a deterministic 16x16 pixel-art Blender image (nearest-neighbor)."""
    if name in _PROC_IMG_CACHE:
        return _PROC_IMG_CACHE[name]
    img = bpy.data.images.new(name, width=16, height=16, alpha=True)
    flat: list[float] = []
    for r, g, b, a in rgba_grid:
        flat.extend((r, g, b, a))
    img.pixels.foreach_set(flat)
    img.pack()
    _PROC_IMG_CACHE[name] = img
    return img


def build_procedural_pixel_textures() -> dict[str, bpy.types.Image]:
    """Generate crisp 16x16 Create-palette pixel textures for Minecraft voxel ship & world blocks."""
    rng = random.Random(202612)
    imgs: dict[str, bpy.types.Image] = {}

    def jitter(rgb: tuple[float, float, float], amp: float) -> tuple[float, float, float, float]:
        d = (rng.random() - 0.5) * 2.0 * amp
        return (
            max(0.0, min(1.0, rgb[0] + d)),
            max(0.0, min(1.0, rgb[1] + d)),
            max(0.0, min(1.0, rgb[2] + d)),
            1.0,
        )

    # 1. Weathered pale stone brick (crenellated gunwales & bridge trim)
    px = []
    for y in range(16):
        for x in range(16):
            row = y // 8
            mortar = y in (0, 8) or (row == 0 and x in (0, 8)) or (row == 1 and x in (4, 12))
            if mortar:
                px.append(jitter((0.24, 0.26, 0.29), 0.03))
            elif y in (1, 9):
                px.append(jitter((0.56, 0.59, 0.63), 0.03))
            else:
                px.append(jitter((0.44, 0.47, 0.51), 0.045))
    imgs["stone_brick"] = make_pixel_image("px_stone_brick", px)

    # 2. Warm weathered spruce deck planks
    px = []
    for y in range(16):
        for x in range(16):
            plank = y // 4
            seam = (y % 4 == 0) or ((plank % 2 == 0 and x == 7) or (plank % 2 == 1 and x == 14))
            if seam:
                px.append(jitter((0.18, 0.11, 0.06), 0.02))
            else:
                grain = 0.03 * math.sin(x * 0.7 + plank * 2.1)
                px.append(jitter((0.40 + grain, 0.25 + grain * 0.6, 0.14 + grain * 0.4), 0.035))
    imgs["spruce_plank"] = make_pixel_image("px_spruce_plank", px)

    # 3. Dark riveted iron/andesite lower armor plating
    px = []
    for y in range(16):
        for x in range(16):
            border = x in (0, 15) or y in (0, 15)
            rivet = (x in (2, 13)) and (y in (2, 13))
            if border:
                px.append(jitter((0.09, 0.10, 0.12), 0.02))
            elif rivet:
                px.append(jitter((0.36, 0.38, 0.42), 0.02))
            else:
                px.append(jitter((0.18, 0.20, 0.24), 0.03))
    imgs["riveted_iron"] = make_pixel_image("px_riveted_iron", px)

    # 4. Warm oxidized copper plating & pipework
    px = []
    for y in range(16):
        for x in range(16):
            band = y in (0, 15) or x in (0, 15)
            patina = ((x * 5 + y * 3) % 19 == 0) or (y in (1, 14) and x % 3 == 0)
            if band:
                px.append(jitter((0.42, 0.22, 0.14), 0.03))
            elif patina:
                px.append(jitter((0.28, 0.56, 0.48), 0.04))
            else:
                px.append(jitter((0.68, 0.37, 0.23), 0.04))
    imgs["copper_plate"] = make_pixel_image("px_copper_plate", px)

    # 5. Glowing warm amber porthole lantern block
    px = []
    for y in range(16):
        for x in range(16):
            in_glass = 3 <= x <= 12 and 3 <= y <= 12
            cross = x in (7, 8) or y in (7, 8)
            if in_glass and not cross:
                dist = math.hypot(x - 7.5, y - 7.5) / 6.5
                px.append((1.0, max(0.45, 0.88 - dist * 0.35), max(0.10, 0.45 - dist * 0.3), 1.0))
            else:
                px.append(jitter((0.18, 0.15, 0.12), 0.02))
    imgs["lantern"] = make_pixel_image("px_lantern", px)

    # 6. Naval red-oxide armor (enemy lower keel & trim)
    px = []
    for y in range(16):
        for x in range(16):
            border = x in (0, 15) or y in (0, 15)
            if border:
                px.append(jitter((0.18, 0.06, 0.05), 0.02))
            else:
                px.append(jitter((0.40, 0.13, 0.10), 0.035))
    imgs["red_hull"] = make_pixel_image("px_red_hull", px)

    # 7. Create wooden crate (munitions bay)
    px = []
    for y in range(16):
        for x in range(16):
            frame = x < 2 or x > 13 or y < 2 or y > 13 or abs(x - y) <= 1
            if frame:
                px.append(jitter((0.62, 0.45, 0.20), 0.03))
            else:
                px.append(jitter((0.44, 0.30, 0.14), 0.035))
    imgs["ammo_crate"] = make_pixel_image("px_ammo_crate", px)

    # 8. Landscape: snow, mountain stone, dark spruce forest, deep valley river
    imgs["snow"] = make_pixel_image("px_snow", [jitter((0.86, 0.90, 0.96), 0.03) for _ in range(256)])
    imgs["mtn_stone"] = make_pixel_image("px_mtn_stone", [jitter((0.28, 0.31, 0.35), 0.05) for _ in range(256)])
    imgs["pine"] = make_pixel_image("px_pine", [jitter((0.10, 0.20, 0.12), 0.04) for _ in range(256)])
    imgs["river"] = make_pixel_image("px_river", [jitter((0.12, 0.26, 0.42), 0.03) for _ in range(256)])

    return imgs


def make_voxel_material(
    name: str,
    image: bpy.types.Image,
    metallic: float = 0.30,
    roughness: float = 0.46,
    emission_strength: float = 0.0,
    bevel_radius: float = 0.026,
    bump_strength: float = 0.14,
    alpha: float = 1.0,
) -> bpy.types.Material:
    """Create a nearest-neighbor Minecraft PBR shader with micro-beveled block edges & pixel bump."""
    mat = bpy.data.materials.new(name=name)
    nt = ensure_nodes(mat)
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        if "Transmission Weight" in bsdf.inputs:
            bsdf.inputs["Transmission Weight"].default_value = 0.42

    tex_node = nt.nodes.new("ShaderNodeTexImage")
    tex_node.image = image
    tex_node.interpolation = "Closest"
    nt.links.new(tex_node.outputs["Color"], bsdf.inputs["Base Color"])

    if emission_strength > 0.0:
        nt.links.new(tex_node.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission_strength

    normal_out = None
    if bevel_radius > 0.0:
        bevel = nt.nodes.new("ShaderNodeBevel")
        bevel.samples = 4
        bevel.inputs["Radius"].default_value = bevel_radius
        normal_out = bevel.outputs["Normal"]
    if bump_strength > 0.0:
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.035
        nt.links.new(tex_node.outputs["Color"], bump.inputs["Height"])
        if normal_out is not None:
            nt.links.new(normal_out, bump.inputs["Normal"])
        normal_out = bump.outputs["Normal"]
    if normal_out is not None:
        nt.links.new(normal_out, bsdf.inputs["Normal"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def tex_material(
    name: str,
    tex_rel: str,
    metallic: float = 0.35,
    roughness: float = 0.42,
    emission_strength: float = 0.0,
    alpha: float = 1.0,
    bevel_radius: float = 0.0,
    bump_strength: float = 0.0,
) -> bpy.types.Material:
    key = f"{name}:{tex_rel}:{metallic}:{roughness}:{emission_strength}:{alpha}:{bevel_radius}:{bump_strength}"
    if key in _MAT_CACHE:
        return _MAT_CACHE[key]
    tex_path = MOD_ASSETS / "textures" / f"{tex_rel}.png"
    img = bpy.data.images.load(str(tex_path), check_existing=True)
    mat = make_voxel_material(
        name=name,
        image=img,
        metallic=metallic,
        roughness=roughness,
        emission_strength=emission_strength,
        bevel_radius=bevel_radius,
        bump_strength=bump_strength,
        alpha=alpha,
    )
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
    nt = ensure_nodes(mat)
    bsdf = nt.nodes.get("Principled BSDF")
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


def make_volumetric_fireball_material(
    name: str,
    fire_intensity: float = 34.0,
    smoke_density: float = 2.6,
    noise_scale: float = 4.4,
) -> bpy.types.Material:
    """Detailed fiery volumetric detonation: high-contrast orange-gold flame core laced with dark billowy soot."""
    mat = bpy.data.materials.new(name=name)
    nt = ensure_nodes(mat)
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (0.14, 0.10, 0.09, 1.0)
    vol.inputs["Anisotropy"].default_value = 0.30

    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    vec_len = nt.nodes.new("ShaderNodeVectorMath")
    vec_len.operation = "LENGTH"
    nt.links.new(tex_coord.outputs["Object"], vec_len.inputs[0])

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = noise_scale
    noise.inputs["Detail"].default_value = 9.0
    noise.inputs["Roughness"].default_value = 0.68
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])

    falloff = nt.nodes.new("ShaderNodeMapRange")
    falloff.clamp = True
    falloff.inputs["From Min"].default_value = 0.14
    falloff.inputs["From Max"].default_value = 0.96
    falloff.inputs["To Min"].default_value = 1.0
    falloff.inputs["To Max"].default_value = 0.0
    nt.links.new(vec_len.outputs["Value"], falloff.inputs["Value"])

    noise_bias = nt.nodes.new("ShaderNodeMath")
    noise_bias.operation = "MULTIPLY"
    noise_bias.inputs[1].default_value = 0.68
    nt.links.new(noise.outputs["Fac"], noise_bias.inputs[0])

    sub_den = nt.nodes.new("ShaderNodeMath")
    sub_den.operation = "SUBTRACT"
    sub_den.use_clamp = True
    nt.links.new(falloff.outputs["Result"], sub_den.inputs[0])
    nt.links.new(noise_bias.outputs["Value"], sub_den.inputs[1])

    mul_den = nt.nodes.new("ShaderNodeMath")
    mul_den.operation = "MULTIPLY"
    mul_den.inputs[1].default_value = smoke_density * 1.4
    nt.links.new(sub_den.outputs["Value"], mul_den.inputs[0])
    nt.links.new(mul_den.outputs["Value"], vol.inputs["Density"])

    fire_mask = nt.nodes.new("ShaderNodeMapRange")
    fire_mask.clamp = True
    fire_mask.inputs["From Min"].default_value = 0.14
    fire_mask.inputs["From Max"].default_value = 0.72
    fire_mask.inputs["To Min"].default_value = 0.0
    fire_mask.inputs["To Max"].default_value = 1.0
    nt.links.new(sub_den.outputs["Value"], fire_mask.inputs["Value"])

    fire_pow = nt.nodes.new("ShaderNodeMath")
    fire_pow.operation = "POWER"
    fire_pow.inputs[1].default_value = 1.65
    nt.links.new(fire_mask.outputs["Result"], fire_pow.inputs[0])

    fire_mul = nt.nodes.new("ShaderNodeMath")
    fire_mul.operation = "MULTIPLY"
    fire_mul.inputs[1].default_value = fire_intensity
    nt.links.new(fire_pow.outputs["Value"], fire_mul.inputs[0])
    nt.links.new(fire_mul.outputs["Value"], vol.inputs["Emission Strength"])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    elems = ramp.color_ramp.elements
    elems[0].position = 0.0
    elems[0].color = (0.48, 0.03, 0.0, 1.0)
    elems[1].position = 0.38
    elems[1].color = (1.0, 0.24, 0.01, 1.0)
    e2 = ramp.color_ramp.elements.new(0.72)
    e2.color = (1.0, 0.62, 0.08, 1.0)
    e3 = ramp.color_ramp.elements.new(0.94)
    e3.color = (1.0, 0.94, 0.58, 1.0)
    nt.links.new(fire_mask.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], vol.inputs["Emission Color"])

    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    return mat


def make_volumetric_smoke_material(
    name: str,
    color: tuple[float, float, float] = (0.24, 0.24, 0.27),
    density: float = 1.15,
    noise_scale: float = 3.8,
) -> bpy.types.Material:
    """Real Cycles wispy turbulent Principled Volume smoke plume shader."""
    mat = bpy.data.materials.new(name=name)
    nt = ensure_nodes(mat)
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*color, 1.0)
    vol.inputs["Anisotropy"].default_value = 0.45

    tc = nt.nodes.new("ShaderNodeTexCoord")
    vlen = nt.nodes.new("ShaderNodeVectorMath")
    vlen.operation = "LENGTH"
    nt.links.new(tc.outputs["Object"], vlen.inputs[0])

    falloff = nt.nodes.new("ShaderNodeMapRange")
    falloff.clamp = True
    falloff.inputs["From Min"].default_value = 0.10
    falloff.inputs["From Max"].default_value = 0.95
    falloff.inputs["To Min"].default_value = 1.0
    falloff.inputs["To Max"].default_value = 0.0
    nt.links.new(vlen.outputs["Value"], falloff.inputs["Value"])

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = noise_scale
    noise.inputs["Detail"].default_value = 7.0
    noise.inputs["Roughness"].default_value = 0.68
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])

    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    sub.use_clamp = True
    nt.links.new(falloff.outputs["Result"], sub.inputs[0])

    nb = nt.nodes.new("ShaderNodeMath")
    nb.operation = "MULTIPLY"
    nb.inputs[1].default_value = 0.72
    nt.links.new(noise.outputs["Fac"], nb.inputs[0])
    nt.links.new(nb.outputs["Value"], sub.inputs[1])

    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = density
    nt.links.new(sub.outputs["Value"], mul.inputs[0])
    nt.links.new(mul.outputs["Value"], vol.inputs["Density"])

    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    return mat


def make_translucent_energy_material(
    name: str,
    color: tuple[float, float, float],
    emission_strength: float = 5.5,
    base_alpha: float = 0.14,
    edge_alpha: float = 0.85,
) -> bpy.types.Material:
    """Fresnel-edged translucent energy shader (for Mach shockwaves, plasma halos, and Energy Shields)."""
    mat = bpy.data.materials.new(name=name)
    nt = ensure_nodes(mat)
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (*color, 1.0)
    emit.inputs["Strength"].default_value = emission_strength

    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35

    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.clamp = True
    mr.inputs["From Min"].default_value = 0.0
    mr.inputs["From Max"].default_value = 1.0
    mr.inputs["To Min"].default_value = base_alpha
    mr.inputs["To Max"].default_value = edge_alpha
    nt.links.new(lw.outputs["Facing"], mr.inputs["Value"])

    nt.links.new(mr.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
    nt.links.new(emit.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return mat


class VoxelGrid:
    """Fast bmesh multi-voxel Minecraft structure builder with hidden-face culling & exact 1:1 UVs."""

    _FACES = (
        ((1, 0, 0), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))),
        ((-1, 0, 0), ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1))),
        ((0, 1, 0), ((1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1))),
        ((0, -1, 0), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))),
        ((0, 0, 1), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))),
        ((0, 0, -1), ((0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0))),
    )
    _UVS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))

    def __init__(self) -> None:
        self.cells: dict[tuple[int, int, int], str] = {}

    def set(self, x: int, y: int, z: int, mat: str) -> None:
        self.cells[(x, y, z)] = mat

    def clear(self, x: int, y: int, z: int) -> None:
        self.cells.pop((x, y, z), None)

    def fill(self, x0: int, x1: int, y0: int, y1: int, z0: int, z1: int, mat: str) -> None:
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.cells[(x, y, z)] = mat

    def hollow(self, x0: int, x1: int, y0: int, y1: int, z0: int, z1: int) -> None:
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.cells.pop((x, y, z), None)

    def build_object(
        self,
        name: str,
        materials: dict[str, bpy.types.Material],
        world_matrix: Matrix | None = None,
        voxel_size: float = 1.0,
    ) -> bpy.types.Object:
        mat_keys = sorted(set(self.cells.values()))
        mat_idx = {k: i for i, k in enumerate(mat_keys)}

        bm = bmesh.new()
        uv_layer = bm.loops.layers.uv.new("UVMap")
        cells = self.cells
        s = voxel_size

        for (x, y, z), mkey in cells.items():
            mi = mat_idx[mkey]
            for (dx, dy, dz), corners in self._FACES:
                if (x + dx, y + dy, z + dz) in cells:
                    continue
                verts = [bm.verts.new(((x + cx) * s, (y + cy) * s, (z + cz) * s)) for cx, cy, cz in corners]
                face = bm.faces.new(verts)
                face.material_index = mi
                for loop, uv in zip(face.loops, self._UVS):
                    loop[uv_layer].uv = uv

        mesh = bpy.data.meshes.new(name)
        bm.to_mesh(mesh)
        bm.free()

        for k in mat_keys:
            mesh.materials.append(materials[k])

        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        if world_matrix is not None:
            obj.matrix_world = world_matrix
        return obj


def add_box(
    name: str,
    center: Vector,
    size: Vector,
    mat: bpy.types.Material,
    rotation: Matrix | Euler | None = None,
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=center)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    if rotation is not None:
        obj.rotation_euler = rotation.to_euler() if isinstance(rotation, Matrix) else rotation
    mesh = obj.data
    if mesh.uv_layers.active is not None:
        uv = mesh.uv_layers.active.data
        face_uvs = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))
        for poly in mesh.polygons:
            for i, loop_idx in enumerate(poly.loop_indices):
                uv[loop_idx].uv = face_uvs[i % 4]
    mesh.materials.append(mat)
    if parent is not None:
        obj.parent = parent
    return obj


def add_cogwheel(
    name: str,
    center: Vector,
    axis: Vector,
    radius: float,
    thickness: float,
    teeth: int,
    rim_mat: bpy.types.Material,
    hub_mat: bpy.types.Material,
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    """Create a chunky Create-style Minecraft brass cogwheel with crisp rectangular gear teeth."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = center
    root.rotation_euler = axis.normalized().to_track_quat("Z", "Y").to_euler()
    if parent is not None:
        root.parent = parent

    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=radius * 0.78, depth=thickness, location=(0, 0, 0))
    wheel = bpy.context.active_object
    wheel.name = f"{name}_wheel"
    wheel.data.materials.append(rim_mat)
    wheel.parent = root

    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=radius * 0.28, depth=thickness * 1.6, location=(0, 0, 0))
    hub = bpy.context.active_object
    hub.name = f"{name}_hub"
    hub.data.materials.append(hub_mat)
    hub.parent = root

    for ti in range(teeth):
        ang = (2.0 * math.pi * ti) / teeth
        tx = math.cos(ang) * radius * 0.88
        ty = math.sin(ang) * radius * 0.88
        add_box(
            f"{name}_tooth_{ti}",
            Vector((tx, ty, 0.0)),
            Vector((radius * 0.34, radius * 0.22, thickness * 0.92)),
            rim_mat,
            rotation=Euler((0.0, 0.0, ang)),
            parent=root,
        )
    return root


def add_propeller_nacelle(
    name: str,
    center: Vector,
    forward_dir: Vector,
    hull_mat: bpy.types.Material,
    brass_mat: bpy.types.Material,
    wood_mat: bpy.types.Material,
    parent: bpy.types.Object | None = None,
) -> None:
    """Build a Create: Aeronautics outboard engine nacelle with 4-blade voxel propeller."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = center
    root.rotation_euler = forward_dir.normalized().to_track_quat("Y", "Z").to_euler()
    if parent is not None:
        root.parent = parent

    add_box(f"{name}_pod", Vector((0.0, 0.0, 0.0)), Vector((1.5, 3.0, 1.5)), hull_mat, parent=root)
    add_box(f"{name}_cowling", Vector((0.0, 1.55, 0.0)), Vector((1.65, 0.5, 1.65)), brass_mat, parent=root)
    add_box(f"{name}_spinner", Vector((0.0, 2.0, 0.0)), Vector((0.6, 0.7, 0.6)), brass_mat, parent=root)
    for bi in range(4):
        ang = bi * (math.pi * 0.5) + 0.35
        bx = math.cos(ang) * 1.45
        bz = math.sin(ang) * 1.45
        add_box(
            f"{name}_blade_{bi}",
            Vector((bx, 1.95, bz)),
            Vector((2.2, 0.16, 0.44)),
            wood_mat,
            rotation=Euler((0.28, ang, 0.0)),
            parent=root,
        )


def import_mc_block_model(
    model_name: str,
    location: Vector,
    scale: float = 1.0,
    parent: bpy.types.Object | None = None,
) -> bpy.types.Object:
    """Import an actual Minecraft JSON block model from `mod/.../models/block/<model_name>.json`."""
    model_path = MOD_ASSETS / "models" / "block" / f"{model_name}.json"
    data = json.loads(model_path.read_text(encoding="utf-8"))
    tex_map = data.get("textures", {})

    root_empty = bpy.data.objects.new(f"mc_{model_name}", None)
    bpy.context.collection.objects.link(root_empty)
    root_empty.location = location
    root_empty.scale = (scale, scale, scale)
    if parent is not None:
        root_empty.parent = parent

    for idx, el in enumerate(data.get("elements", [])):
        f0 = el["from"]
        f1 = el["to"]
        sx = (f1[0] - f0[0]) / 16.0
        sz = (f1[1] - f0[1]) / 16.0
        sy = (f1[2] - f0[2]) / 16.0
        cx = ((f0[0] + f1[0]) * 0.5 - 8.0) / 16.0
        cz = (f0[1] + f1[1]) * 0.5 / 16.0
        cy = ((f0[2] + f1[2]) * 0.5 - 8.0) / 16.0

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
            emission_strength=3.6 if is_crystal else (1.6 if (is_coolant or is_emp) else (1.0 if is_honey else 0.0)),
            alpha=0.88 if is_honey else 1.0,
            bevel_radius=0.015,
            bump_strength=0.10,
        )
        add_box(f"{model_name}_{idx}_{el['name']}", Vector((cx, cy, cz)), Vector((sx, sy, sz)), mat, parent=root_empty)

    return root_empty


def make_camera(name: str, loc: Vector, target: Vector, lens: float = 25.0) -> bpy.types.Object:
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens
    cam_data.clip_end = 1800.0
    cam_obj = bpy.data.objects.new(name, cam_data)
    bpy.context.collection.objects.link(cam_obj)
    cam_obj.location = loc
    direction = (target - loc).normalized()
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam_obj
    return cam_obj


def add_point_light(name: str, loc: Vector, energy: float, color: tuple[float, float, float], radius: float = 1.0) -> None:
    ld = bpy.data.lights.new(name, type="POINT")
    ld.energy = energy
    ld.color = color
    ld.shadow_soft_size = radius
    lo = bpy.data.objects.new(name, ld)
    bpy.context.collection.objects.link(lo)
    lo.location = loc


def add_beam_cylinder(
    name: str,
    start: Vector,
    end: Vector,
    radius: float,
    mat: bpy.types.Material,
    vertices: int = 12,
    taper_end: float | None = None,
) -> bpy.types.Object:
    delta = end - start
    length = delta.length
    mid = (start + end) * 0.5
    if taper_end is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=length, location=mid)
    else:
        bpy.ops.mesh.primitive_cone_add(
            vertices=vertices,
            radius1=radius,
            radius2=taper_end,
            depth=length,
            location=mid,
        )
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = delta.normalized().to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(mat)
    return obj


def add_starburst_muzzle_flash(
    name: str,
    muzzle: Vector,
    aim_dir: Vector,
    scale: float,
    core_mat: bpy.types.Material,
    flame_mat: bpy.types.Material,
) -> None:
    """Create a multi-spike volumetric-look muzzle flash + warm illumination light at a gun tip."""
    up = Vector((0.0, 0.0, 1.0))
    if abs(aim_dir.dot(up)) > 0.95:
        up = Vector((1.0, 0.0, 0.0))
    right = aim_dir.cross(up).normalized()
    real_up = right.cross(aim_dir).normalized()

    add_beam_cylinder(
        f"{name}_jet_core",
        muzzle - aim_dir * (0.1 * scale),
        muzzle + aim_dir * (3.2 * scale),
        0.38 * scale,
        core_mat,
        vertices=10,
        taper_end=0.02,
    )
    add_beam_cylinder(
        f"{name}_jet_outer",
        muzzle - aim_dir * (0.15 * scale),
        muzzle + aim_dir * (4.4 * scale),
        0.62 * scale,
        flame_mat,
        vertices=10,
        taper_end=0.04,
    )

    for si in range(7):
        ang = si * (2.0 * math.pi / 7.0) + 0.25
        rad_dir = (right * math.cos(ang) + real_up * math.sin(ang) + aim_dir * 0.45).normalized()
        add_beam_cylinder(
            f"{name}_spike_{si}",
            muzzle + aim_dir * (0.15 * scale),
            muzzle + aim_dir * (0.15 * scale) + rad_dir * (1.45 * scale),
            0.24 * scale,
            flame_mat,
            vertices=6,
            taper_end=0.01,
        )

    add_point_light(f"{name}_light", muzzle + aim_dir * (0.7 * scale), 4500.0 * scale, (1.0, 0.56, 0.14), radius=0.9)


def add_jagged_lightning_arc(
    name: str,
    start: Vector,
    end: Vector,
    segments: int,
    jitter_amp: float,
    radius: float,
    mat: bpy.types.Material,
    seed: int,
) -> None:
    """Add a crackling electric plasma arc spiraling tightly along a railgun trajectory."""
    rng = random.Random(seed)
    delta = end - start
    axis = delta.normalized()
    ref = Vector((0.0, 0.0, 1.0)) if abs(axis.z) < 0.9 else Vector((1.0, 0.0, 0.0))
    u = axis.cross(ref).normalized()
    v = axis.cross(u).normalized()

    pts: list[Vector] = []
    for i in range(segments + 1):
        t = i / segments
        base = start.lerp(end, t)
        env = math.sin(t * math.pi)
        ang = t * 15.0 + seed * 1.7 + (rng.random() - 0.5) * 1.1
        rad = jitter_amp * env * (0.45 + 0.75 * rng.random())
        pts.append(base + (u * math.cos(ang) + v * math.sin(ang)) * rad)

    for i in range(segments):
        add_beam_cylinder(f"{name}_{i}", pts[i], pts[i + 1], radius, mat, vertices=6)


def add_mach_shock_ring(
    name: str,
    center: Vector,
    axis_dir: Vector,
    inner_r: float,
    outer_r: float,
    mat: bpy.types.Material,
) -> bpy.types.Object:
    """Create a razor-crisp translucent swept Mach vapor shock-ring along a railgun beam."""
    bpy.ops.mesh.primitive_torus_add(
        major_segments=40,
        minor_segments=12,
        major_radius=outer_r,
        minor_radius=max(0.06, (outer_r - inner_r) * 0.16),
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
    _PROC_IMG_CACHE.clear()
    configure_cycles(samples, width, height, exposure=0.2)
    add_bloom_compositor(threshold=1.15, strength=0.35, size=0.68)

    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    nt = ensure_nodes(world)
    bg = nt.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.015, 0.022, 0.036, 1.0)
    bg.inputs["Strength"].default_value = 0.8

    floor_mat = tex_material(
        "floor_andesite", "block/andesite_hull", metallic=0.25, roughness=0.35, bevel_radius=0.02, bump_strength=0.1
    )
    for gx in range(-7, 8):
        for gy in range(-5, 6):
            add_box(f"tile_{gx}_{gy}", Vector((gx * 1.0, gy * 1.0, -0.05)), Vector((0.98, 0.98, 0.1)), floor_mat)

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

    shield_mat = make_translucent_energy_material(
        "hex_shield_dome", (0.15, 0.90, 1.0), emission_strength=2.2, base_alpha=0.06, edge_alpha=0.55
    )
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1.18, location=(-2.9, -1.2, 0.92))
    dome = bpy.context.active_object
    dome.name = "shield_dome"
    dome.data.materials.append(shield_mat)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1.195, location=(-2.9, -1.2, 0.92))
    lattice = bpy.context.active_object
    lattice.name = "shield_lattice"
    wf = lattice.modifiers.new("Wireframe", "WIREFRAME")
    wf.thickness = 0.012
    lattice.data.materials.append(
        solid_material("shield_wire", (0.4, 0.96, 1.0, 1.0), emission=(0.35, 0.96, 1.0), emission_strength=6.5)
    )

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


def build_dramatic_storm_sunset_world() -> None:
    """Build a high-contrast stormy-indigo upper-left sky sweeping into a blazing golden-amber sunset on the right."""
    world = bpy.data.worlds.new("SkyBattleStormSunset")
    bpy.context.scene.world = world
    nt = ensure_nodes(world)
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 1.65

    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])

    # Horizontal blue-storm (left, -X) to warm-gold (right, +X) gradient!
    x_map = nt.nodes.new("ShaderNodeMapRange")
    x_map.clamp = True
    x_map.inputs["From Min"].default_value = -0.55
    x_map.inputs["From Max"].default_value = 0.65
    x_map.inputs["To Min"].default_value = 0.0
    x_map.inputs["To Max"].default_value = 1.0
    nt.links.new(sep.outputs["X"], x_map.inputs["Value"])

    # Vertical sky band: rich stormy blue-slate above vs glowing warm horizon!
    z_map = nt.nodes.new("ShaderNodeMapRange")
    z_map.clamp = True
    z_map.inputs["From Min"].default_value = -0.25
    z_map.inputs["From Max"].default_value = 0.30
    z_map.inputs["To Min"].default_value = 0.0
    z_map.inputs["To Max"].default_value = 1.0
    nt.links.new(sep.outputs["Z"], z_map.inputs["Value"])

    # Cool stormy upper-left palette
    storm_ramp = nt.nodes.new("ShaderNodeValToRGB")
    se = storm_ramp.color_ramp.elements
    se[0].position = 0.0
    se[0].color = (0.16, 0.21, 0.28, 1.0)
    se[1].position = 0.52
    se[1].color = (0.11, 0.18, 0.29, 1.0)
    se2 = storm_ramp.color_ramp.elements.new(0.92)
    se2.color = (0.04, 0.08, 0.15, 1.0)
    nt.links.new(z_map.outputs["Result"], storm_ramp.inputs["Fac"])

    # Warm golden sunset right-horizon palette
    gold_ramp = nt.nodes.new("ShaderNodeValToRGB")
    ge = gold_ramp.color_ramp.elements
    ge[0].position = 0.0
    ge[0].color = (0.58, 0.38, 0.24, 1.0)
    ge[1].position = 0.45
    ge[1].color = (1.0, 0.64, 0.26, 1.0)
    ge2 = gold_ramp.color_ramp.elements.new(0.88)
    ge2.color = (0.28, 0.31, 0.38, 1.0)
    nt.links.new(z_map.outputs["Result"], gold_ramp.inputs["Fac"])

    # Blend cool stormy left -> golden sunset right!
    mix_lr = nt.nodes.new("ShaderNodeMix")
    mix_lr.data_type = "RGBA"
    nt.links.new(x_map.outputs["Result"], mix_lr.inputs["Factor"])
    nt.links.new(storm_ramp.outputs["Color"], mix_lr.inputs["A"])
    nt.links.new(gold_ramp.outputs["Color"], mix_lr.inputs["B"])

    # Dramatic sweeping painted thunderhead clouds across the sky
    vec_scale = nt.nodes.new("ShaderNodeVectorMath")
    vec_scale.operation = "MULTIPLY"
    vec_scale.inputs[1].default_value = (1.5, 1.5, 5.2)
    nt.links.new(tc.outputs["Generated"], vec_scale.inputs[0])

    cloud_noise = nt.nodes.new("ShaderNodeTexNoise")
    cloud_noise.inputs["Scale"].default_value = 3.4
    cloud_noise.inputs["Detail"].default_value = 7.0
    cloud_noise.inputs["Roughness"].default_value = 0.62
    nt.links.new(vec_scale.outputs["Vector"], cloud_noise.inputs["Vector"])

    cloud_ramp = nt.nodes.new("ShaderNodeValToRGB")
    ce = cloud_ramp.color_ramp.elements
    ce[0].position = 0.36
    ce[0].color = (0.05, 0.08, 0.14, 1.0)
    ce[1].position = 0.72
    ce[1].color = (0.88, 0.66, 0.45, 1.0)
    nt.links.new(cloud_noise.outputs["Fac"], cloud_ramp.inputs["Fac"])

    mix_clouds = nt.nodes.new("ShaderNodeMix")
    mix_clouds.data_type = "RGBA"
    mix_clouds.inputs["Factor"].default_value = 0.36
    nt.links.new(mix_lr.outputs["Result"], mix_clouds.inputs["A"])
    nt.links.new(cloud_ramp.outputs["Color"], mix_clouds.inputs["B"])

    # Blazing golden solar god-ray bloom on right-far horizon!
    sun_dir = Vector((0.72, 0.68, 0.07)).normalized()
    dot = nt.nodes.new("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = (sun_dir.x, sun_dir.y, sun_dir.z)
    nt.links.new(tc.outputs["Generated"], dot.inputs[0])

    sun_glow = nt.nodes.new("ShaderNodeMapRange")
    sun_glow.clamp = True
    sun_glow.inputs["From Min"].default_value = 0.52
    sun_glow.inputs["From Max"].default_value = 0.995
    sun_glow.inputs["To Min"].default_value = 0.0
    sun_glow.inputs["To Max"].default_value = 1.0
    nt.links.new(dot.outputs["Value"], sun_glow.inputs["Value"])

    sun_pow = nt.nodes.new("ShaderNodeMath")
    sun_pow.operation = "POWER"
    sun_pow.inputs[1].default_value = 2.8
    nt.links.new(sun_glow.outputs["Result"], sun_pow.inputs[0])

    add_sun = nt.nodes.new("ShaderNodeMix")
    add_sun.data_type = "RGBA"
    add_sun.blend_type = "ADD"
    add_sun.inputs["B"].default_value = (2.8, 1.45, 0.38, 1.0)
    nt.links.new(sun_pow.outputs["Value"], add_sun.inputs["Factor"])
    nt.links.new(mix_clouds.outputs["Result"], add_sun.inputs["A"])

    nt.links.new(add_sun.outputs["Result"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Golden low-angle sunset directional SUN casting long dramatic warm rim highlights!
    sun_data = bpy.data.lights.new("SunsetKeySun", type="SUN")
    sun_data.energy = 8.0
    sun_data.color = (1.0, 0.68, 0.32)
    sun_data.angle = math.radians(2.0)
    sun_obj = bpy.data.objects.new("SunsetKeySun", sun_data)
    bpy.context.collection.objects.link(sun_obj)
    sun_obj.rotation_euler = (-sun_dir).to_track_quat("-Z", "Y").to_euler()

    # Cool storm-blue sky fill from upper-left for dramatic warm/cool contrast
    fill_data = bpy.data.lights.new("StormSkyFill", type="SUN")
    fill_data.energy = 1.55
    fill_data.color = (0.38, 0.62, 1.0)
    fill_data.angle = math.radians(32.0)
    fill_obj = bpy.data.objects.new("StormSkyFill", fill_data)
    bpy.context.collection.objects.link(fill_obj)
    fill_obj.rotation_euler = Vector((0.35, 0.25, -0.9)).normalized().to_track_quat("-Z", "Y").to_euler()


def build_friendly_dreadnought(
    mats: dict[str, bpy.types.Material],
    ship_matrix: Matrix,
) -> tuple[VoxelGrid, bpy.types.Object]:
    """Construct a massive, densely detailed multi-voxel Create: Aeronautics Super-Dreadnought."""
    vg = VoxelGrid()

    # 1. Multi-deck tapered armored hull (x in -15..14, y in -5..5, z in -2..3)
    for x in range(-15, 15):
        if x >= 12:
            half_w = 2
        elif x >= 9:
            half_w = 3
        elif x >= 6:
            half_w = 4
        elif x <= -13:
            half_w = 3
        elif x <= -11:
            half_w = 4
        else:
            half_w = 5

        for y in range(-half_w, half_w + 1):
            if abs(y) <= max(1, half_w - 2) and -12 <= x <= 10:
                vg.set(x, y, -2, "iron")
            if abs(y) <= max(1, half_w - 1) and -14 <= x <= 12:
                vg.set(x, y, -1, "iron" if (x + y) % 3 else "andesite")

            for z in (0, 1, 2):
                is_edge = abs(y) == half_w or x in (-15, 14)
                if is_edge:
                    if z == 0:
                        vg.set(x, y, z, "iron")
                    elif z == 1:
                        if x in (-10, -4, 2, 7) and abs(y) == half_w:
                            vg.set(x, y, z, "brass")
                        elif x in (-7, -1, 5) and abs(y) == half_w:
                            vg.set(x, y, z, "lantern")
                        else:
                            vg.set(x, y, z, "andesite")
                    else:
                        vg.set(x, y, z, "stone_brick")
                else:
                    vg.set(x, y, z, "andesite")

            if abs(y) < half_w and -14 <= x <= 12:
                vg.set(x, y, 3, "spruce")
            else:
                vg.set(x, y, 3, "stone_brick")
                if (x + y) % 2 == 0 and (abs(y) == half_w or x >= 12 or x <= -14):
                    vg.set(x, y, 4, "stone_brick")

    # Heavy Brass Prow Ram & Reinforced Bow Ribs
    for z in (0, 1, 2, 3):
        vg.set(14, 0, z, "brass")
        vg.set(15, 0, max(1, z), "brass")

    # 2. Recessed Foredeck Munitions Loading Bay (x in 6..11, y in -2..2)
    vg.hollow(6, 11, -2, 2, 2, 3)
    for x in range(6, 12):
        for y in range(-2, 3):
            vg.set(x, y, 1, "iron")
        vg.set(x, -2, 2, "brass")
        vg.set(x, 2, 2, "brass")
    for cx, cy, cz in ((7, -1, 2), (7, 1, 2), (9, 0, 2), (10, -1, 2), (10, 1, 2), (6, -3, 4), (9, -3, 4)):
        vg.set(cx, cy, cz, "crate")

    # 3. Elevated Midships Armored Citadel / Railgun Barbette (x in -6..0, y in -3..3, z = 4..5)
    vg.fill(-6, 0, -3, 3, 4, 4, "stone_brick")
    vg.fill(-5, -1, -2, 2, 5, 5, "andesite")
    for x in (-6, 0):
        for y in (-3, 3):
            vg.set(x, y, 4, "brass")
    for y in (-3, 3):
        vg.set(-3, y, 4, "lantern")

    # 4. Aft Multi-Tier Command Bridge, Smokestack & VLS Missile Pod (x in -13..-7)
    vg.fill(-13, -7, -3, 3, 4, 5, "andesite")
    vg.fill(-12, -8, -2, 2, 6, 7, "stone_brick")
    for y in (-2, 0, 2):
        vg.set(-8, y, 6, "lantern")
    for x in (-12, -8):
        for y in (-2, 2):
            vg.set(x, y, 6, "brass")
            vg.set(x, y, 7, "brass")
    # Armored smokestack funnel rising aft
    vg.fill(-11, -9, -1, 1, 8, 10, "iron")
    vg.hollow(-10, -10, 0, 0, 9, 10)
    # Aft Port VLS Missile Pod (visible AC6 launch source!)
    vg.fill(-9, -7, 2, 4, 6, 7, "iron")
    for vx in (-9, -8, -7):
        vg.set(vx, 3, 7, "brass")

    # Glowing viscous honey fuel tanks along starboard & port flanks!
    for y_side in (-5, 5):
        for x in (-6, -5):
            vg.set(x, y_side, 1, "honey")
            vg.set(x, y_side, 2, "honey")
        vg.set(-7, y_side, 1, "brass")
        vg.set(-7, y_side, 2, "brass")
        vg.set(-4, y_side, 1, "brass")
        vg.set(-4, y_side, 2, "brass")

    # 5. Well-Separated Raised Armored Plinths for the Two Rotary Gatling Turrets!
    # Gatling #1 (Forward Port Gunwale at x=6, y=3)
    vg.fill(5, 7, 2, 4, 4, 4, "andesite")
    vg.set(6, 3, 5, "brass")
    # Gatling #2 (Mid-Starboard Elevated Plinth at x=1, y=-2 — crisp screen separation!)
    vg.fill(0, 2, -3, -1, 4, 4, "andesite")
    vg.fill(0, 2, -3, -1, 5, 5, "stone_brick")
    vg.set(1, -2, 5, "brass")

    hull_obj = vg.build_object("FriendlyDreadnoughtVoxels", mats, world_matrix=ship_matrix, voxel_size=1.0)

    details_root = bpy.data.objects.new("FriendlyDreadnoughtDetails", None)
    bpy.context.collection.objects.link(details_root)
    details_root.matrix_world = ship_matrix

    # Iconic Create Brass Cogwheels meshed prominently along the visible starboard (-Y) hull flank!
    add_cogwheel("Cog_Starboard_1", Vector((-3.2, -5.25, 1.3)), Vector((0, -1, 0)), 1.45, 0.42, 10, mats["brass"], mats["iron"], parent=details_root)
    add_cogwheel("Cog_Starboard_2", Vector((-0.6, -5.25, 1.3)), Vector((0, -1, 0)), 1.15, 0.42, 8, mats["brass"], mats["iron"], parent=details_root)
    add_cogwheel("Cog_Starboard_3", Vector((4.2, -5.25, 0.9)), Vector((0, -1, 0)), 1.25, 0.42, 8, mats["brass"], mats["iron"], parent=details_root)

    # Oxidized Copper Steam Pipes running horizontally along the starboard flank
    add_beam_cylinder("CopperPipe_Main", Vector((-0.2, -5.3, 0.85)), Vector((8.2, -4.1, 0.85)), 0.34, mats["copper"], vertices=10).parent = details_root
    add_beam_cylinder("CopperPipe_Top", Vector((-10.5, -5.2, 2.3)), Vector((-4.2, -5.2, 2.3)), 0.26, mats["copper"], vertices=10).parent = details_root
    add_beam_cylinder("CoolantConduit", Vector((-4.5, -4.8, 3.6)), Vector((-1.2, -3.2, 4.6)), 0.22, mats["coolant"], vertices=8).parent = details_root

    # Foredeck Brass Ammo Loading Rails & Loading Crane Arm
    add_box("AmmoRail_Left", Vector((8.8, -1.6, 2.55)), Vector((5.8, 0.28, 0.22)), mats["brass"], parent=details_root)
    add_box("AmmoRail_Right", Vector((8.8, 1.6, 2.55)), Vector((5.8, 0.28, 0.22)), mats["brass"], parent=details_root)
    for rx in range(6, 12):
        add_box(f"RailSleeper_{rx}", Vector((rx + 0.3, 0.0, 2.42)), Vector((0.25, 3.3, 0.14)), mats["iron"], parent=details_root)
    add_box("CranePost", Vector((6.2, -2.5, 4.4)), Vector((0.45, 0.45, 2.2)), mats["brass"], parent=details_root)
    add_box("CraneBoom", Vector((7.4, -1.7, 5.4)), Vector((2.6, 0.32, 0.32)), mats["brass"], rotation=Euler((0.0, -0.35, 0.55)), parent=details_root)

    # Aft Lattice Signal Mast & Crossbars
    add_box("MastPole", Vector((-12.2, 0.0, 10.8)), Vector((0.38, 0.38, 6.6)), mats["iron"], parent=details_root)
    add_box("MastYard1", Vector((-12.2, 0.0, 12.6)), Vector((0.22, 4.0, 0.22)), mats["brass"], parent=details_root)
    add_box("MastYard2", Vector((-12.2, 0.0, 11.0)), Vector((0.22, 2.8, 0.22)), mats["brass"], parent=details_root)

    # Outboard Create: Aeronautics Spinning 4-Blade Propeller Engine Nacelles!
    add_propeller_nacelle("PropNacelle_StbdAft", Vector((-9.2, -6.4, 0.8)), Vector((1.0, 0.0, 0.0)), mats["andesite"], mats["brass"], mats["spruce"], parent=details_root)
    add_propeller_nacelle("PropNacelle_PortAft", Vector((-9.2, 6.4, 0.8)), Vector((1.0, 0.0, 0.0)), mats["andesite"], mats["brass"], mats["spruce"], parent=details_root)

    # Import real generated Minecraft 1.21.1 JSON block models onto the flagship deck!
    import_mc_block_model("shield_projector", Vector((-10.0, 0.0, 8.0)), scale=1.25, parent=details_root)
    import_mc_block_model("kinetic_flux_generator", Vector((-7.5, -2.2, 6.0)), scale=1.05, parent=details_root)

    return vg, hull_obj


def build_enemy_warship(
    name: str,
    mats: dict[str, bpy.types.Material],
    world_matrix: Matrix,
    length_scale: float = 1.0,
) -> bpy.types.Object:
    """Build a detailed multi-voxel enemy airship battleship with red lower keel, bridge & masts."""
    vg = VoxelGrid()
    L = int(round(14 * length_scale))
    W = max(3, int(round(4 * length_scale)))

    for x in range(-L, L + 1):
        taper = 0
        if abs(x) >= L - 2:
            taper = 2
        elif abs(x) >= L - 4:
            taper = 1
        hw = max(1, W - taper)
        for y in range(-hw, hw + 1):
            if abs(y) <= max(1, hw - 1) and abs(x) <= L - 2:
                vg.set(x, y, -2, "red_hull")
                vg.set(x, y, -1, "red_hull")
            vg.set(x, y, 0, "red_hull" if abs(y) == hw else "iron")
            vg.set(x, y, 1, "iron" if (x % 3 == 0 and abs(y) == hw) else "andesite")
            vg.set(x, y, 2, "stone_brick" if abs(y) == hw else "spruce")
            if abs(y) == hw and (x % 2 == 0):
                vg.set(x, y, 3, "stone_brick")

    vg.fill(-4, 4, -2, 2, 3, 5, "andesite")
    vg.fill(-2, 2, -1, 1, 6, 9, "stone_brick")
    vg.set(1, -1, 7, "lantern")
    vg.set(1, 1, 7, "lantern")
    vg.fill(-6, -4, -1, 1, 4, 8, "iron")
    vg.fill(6, 9, -1, 1, 3, 4, "brass")
    vg.fill(-10, -7, -1, 1, 3, 4, "brass")

    ship_obj = vg.build_object(name, mats, world_matrix=world_matrix, voxel_size=1.0)

    mast_root = bpy.data.objects.new(f"{name}_rigging", None)
    bpy.context.collection.objects.link(mast_root)
    mast_root.matrix_world = world_matrix
    add_box(f"{name}_mast_main", Vector((0.5, 0.0, 12.8)), Vector((0.38, 0.38, 7.6)), mats["iron"], parent=mast_root)
    add_box(f"{name}_yard_main", Vector((0.5, 0.0, 14.2)), Vector((0.22, 5.2, 0.22)), mats["iron"], parent=mast_root)
    add_box(f"{name}_mast_aft", Vector((-5.5, 0.0, 10.6)), Vector((0.30, 0.30, 5.6)), mats["iron"], parent=mast_root)
    add_box(f"{name}_fore_gun", Vector((11.0, 0.0, 3.8)), Vector((4.8, 0.5, 0.5)), mats["iron"], parent=mast_root)
    add_box(f"{name}_aft_gun", Vector((-12.0, 0.0, 3.8)), Vector((4.8, 0.5, 0.5)), mats["iron"], parent=mast_root)
    return ship_obj


def build_hero_railgun_turret(
    name: str,
    mount_world: Vector,
    target_world: Vector,
    mats: dict[str, bpy.types.Material],
) -> tuple[Vector, Vector]:
    """Build the towering Twin-Rail Electromagnetic Railgun with brass A-frame, cyan capacitors & toothed coils."""
    pivot = mount_world + Vector((0.0, 0.0, 2.0))
    aim_dir = (target_world - pivot).normalized()
    rot_quat = aim_dir.to_track_quat("Y", "Z")
    rot_mat = rot_quat.to_matrix().to_4x4()

    add_box(f"{name}_slew_ring", mount_world + Vector((0.0, 0.0, 0.35)), Vector((4.0, 4.0, 0.7)), mats["brass"])
    add_box(f"{name}_trunnion_l", mount_world + Vector((-1.4, 0.0, 1.45)), Vector((0.85, 2.2, 1.9)), mats["brass"])
    add_box(f"{name}_trunnion_r", mount_world + Vector((1.4, 0.0, 1.45)), Vector((0.85, 2.2, 1.9)), mats["brass"])

    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = pivot
    root.rotation_euler = rot_quat.to_euler()

    add_box(f"{name}_breech", Vector((0.0, -1.6, 0.25)), Vector((2.6, 3.8, 2.1)), mats["iron"], parent=root)
    add_box(f"{name}_breech_brass_l", Vector((-1.42, -1.4, 0.25)), Vector((0.35, 3.2, 1.6)), mats["brass"], parent=root)
    add_box(f"{name}_breech_brass_r", Vector((1.42, -1.4, 0.25)), Vector((0.35, 3.2, 1.6)), mats["brass"], parent=root)

    for ci, cy in enumerate((-2.5, -1.5, -0.5)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.42, depth=1.65, location=(0.0, cy, 1.55))
        cap = bpy.context.active_object
        cap.name = f"{name}_cap_{ci}"
        cap.rotation_euler = Euler((0.0, math.pi * 0.5, 0.0))
        cap.data.materials.append(mats["plasma"])
        cap.parent = root
        for side in (-0.85, 0.85):
            add_box(f"{name}_cap_ring_{ci}_{side}", Vector((side, cy, 1.55)), Vector((0.28, 0.95, 0.95)), mats["brass"], parent=root)

    rail_len = 8.6
    for label, z_off in (("lower", -0.68), ("upper", 0.68)):
        add_box(f"{name}_rail_{label}", Vector((0.0, rail_len * 0.5 + 0.2, 0.25 + z_off)), Vector((1.55, rail_len, 0.58)), mats["iron"], parent=root)
        add_box(f"{name}_rail_rib_l_{label}", Vector((-0.88, rail_len * 0.42 + 0.2, 0.25 + z_off)), Vector((0.26, rail_len * 0.72, 0.42)), mats["brass"], parent=root)
        add_box(f"{name}_rail_rib_r_{label}", Vector((0.88, rail_len * 0.42 + 0.2, 0.25 + z_off)), Vector((0.26, rail_len * 0.72, 0.42)), mats["brass"], parent=root)
        add_box(f"{name}_muzzle_cuff_{label}", Vector((0.0, rail_len - 0.35, 0.25 + z_off)), Vector((1.88, 1.35, 0.78)), mats["brass"], parent=root)

        tooth_z = 0.25 + (z_off - 0.34 if z_off > 0 else z_off + 0.34)
        for ti in range(9):
            ty = 0.95 + ti * 0.84
            add_box(f"{name}_tooth_{label}_{ti}", Vector((0.0, ty, tooth_z)), Vector((0.95, 0.34, 0.22)), mats["coil"], parent=root)

    add_box(f"{name}_plasma_channel", Vector((0.0, rail_len * 0.52 + 0.3, 0.25)), Vector((0.36, rail_len * 0.98, 0.34)), mats["plasma_core"], parent=root)
    add_box(f"{name}_plasma_halo", Vector((0.0, rail_len * 0.52 + 0.3, 0.25)), Vector((0.72, rail_len * 0.98, 0.62)), mats["shock"], parent=root)

    muzzle_local = Vector((0.0, rail_len + 0.45, 0.25))
    muzzle_world = pivot + (rot_mat @ muzzle_local)
    add_point_light(f"{name}_cyan_glow", muzzle_world - aim_dir * 2.5, 11000.0, (0.18, 0.88, 1.0), radius=1.6)
    return muzzle_world, aim_dir


def build_hero_gatling_turret(
    name: str,
    mount_world: Vector,
    target_world: Vector,
    mats: dict[str, bpy.types.Material],
) -> tuple[Vector, Vector]:
    """Build a 6-barrel glowing red-hot Rotary Gatling autocannon aimed strictly at target_world."""
    pivot = mount_world + Vector((0.0, 0.0, 1.05))
    aim_dir = (target_world - pivot).normalized()
    rot_quat = aim_dir.to_track_quat("Y", "Z")
    rot_mat = rot_quat.to_matrix().to_4x4()

    add_box(f"{name}_pedestal", mount_world + Vector((0.0, 0.0, 0.45)), Vector((1.7, 1.7, 0.9)), mats["iron"])
    add_box(f"{name}_collar", mount_world + Vector((0.0, 0.0, 0.92)), Vector((1.4, 1.4, 0.2)), mats["brass"])

    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = pivot
    root.rotation_euler = rot_quat.to_euler()

    add_box(f"{name}_house", Vector((0.0, -0.45, 0.2)), Vector((1.75, 2.0, 1.3)), mats["iron"], parent=root)
    add_box(f"{name}_mantlet", Vector((0.0, 0.62, 0.2)), Vector((1.45, 0.45, 1.05)), mats["brass"], parent=root)
    add_box(f"{name}_ammo_drum", Vector((-1.15, -0.3, 0.1)), Vector((0.75, 1.15, 0.95)), mats["brass"], parent=root)

    barrel_len = 3.6
    ring_r = 0.34
    for bi in range(6):
        ang = (2.0 * math.pi * bi) / 6.0
        bx = math.cos(ang) * ring_r
        bz = 0.2 + math.sin(ang) * ring_r
        add_box(f"{name}_bar_rear_{bi}", Vector((bx, 1.45, bz)), Vector((0.18, 1.5, 0.18)), mats["iron"], parent=root)
        add_box(f"{name}_bar_hot_{bi}", Vector((bx, 3.15, bz)), Vector((0.18, 2.0, 0.18)), mats["hot_barrel"], parent=root)

    for cy in (1.75, 3.65):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=ring_r + 0.16, depth=0.22, location=(0.0, cy, 0.2))
        cl = bpy.context.active_object
        cl.name = f"{name}_clamp_{cy}"
        cl.rotation_euler = Euler((math.pi * 0.5, 0.0, 0.0))
        cl.data.materials.append(mats["iron"])
        cl.parent = root

    muzzle_local = Vector((0.0, barrel_len + 0.72, 0.2))
    muzzle_world = pivot + (rot_mat @ muzzle_local)
    return muzzle_world, aim_dir


def verify_ray_clears_ship(
    turret_name: str,
    muzzle_world: Vector,
    aim_dir: Vector,
    ship_grid: VoxelGrid,
    ship_matrix: Matrix,
) -> None:
    """Assert mathematically that the firing ray never clips own-ship hull voxels."""
    inv = ship_matrix.inverted()
    for step in range(1, 36):
        p_world = muzzle_world + aim_dir * (step * 0.5)
        p_local = inv @ p_world
        cell = (math.floor(p_local.x), math.floor(p_local.y), math.floor(p_local.z))
        if cell in ship_grid.cells:
            raise AssertionError(
                f"Turret {turret_name} firing ray clips own-ship voxel {cell} at dist {step * 0.5:.1f}m!"
            )


def build_voxel_mountain_valley(mats: dict[str, bpy.types.Material]) -> None:
    """Build a deep emerald-pine & stone Minecraft voxel alpine valley with sharp snow-capped peaks far below."""
    vg = VoxelGrid()
    for gx in range(-22, 42):
        for gy in range(-8, 48):
            wx = gx * 4.0
            wy = gy * 4.0
            river_x = 12.0 + 16.0 * math.sin(wy * 0.028)
            valley = abs(wx - river_x)
            peak_left = 10.2 * math.exp(-((wx + 24.0) ** 2 + (wy - 18.0) ** 2) / 480.0)
            peak_right = 11.5 * math.exp(-((wx - 78.0) ** 2 + (wy - 90.0) ** 2) / 680.0)
            peak_mid = 8.5 * math.exp(-((wx - 28.0) ** 2 + (wy - 132.0) ** 2) / 620.0)
            undul = 1.2 * math.sin(wx * 0.07) * math.cos(wy * 0.07)
            if valley < 9.5:
                vg.set(gx, gy, 0, "river")
                continue
            h = int(round(max(1.0, min(11.0, (valley * 0.035) + peak_left + peak_right + peak_mid + undul))))
            for gz in range(max(0, h - 2), h + 1):
                if gz >= 9:
                    mat = "snow"
                elif gz >= 5:
                    mat = "mtn_stone"
                else:
                    mat = "pine"
                vg.set(gx, gy, gz, mat)

    vg.build_object(
        "VoxelMountainValley",
        mats,
        world_matrix=Matrix.Translation(Vector((0.0, 0.0, -90.0))),
        voxel_size=4.0,
    )


def add_stepped_minecraft_cloud(
    name: str,
    origin: Vector,
    blocks: list[tuple[int, int, int, int]],
    voxel_size: float,
    mat: bpy.types.Material,
) -> None:
    """Build an authentic multi-block stepped Minecraft voxel cloud cluster (never a plain single slab)."""
    vg = VoxelGrid()
    for x0, x1, y0, y1 in blocks:
        vg.fill(x0, x1, y0, y1, 0, 0, "cloud")
    vg.build_object(name, {"cloud": mat}, world_matrix=Matrix.Translation(origin), voxel_size=voxel_size)


def build_exact_battle_scene(samples: int, width: int, height: int) -> Path:
    """Scene 2: Grand multi-voxel Cycles OptiX sky-dreadnought battle with real volumetrics & exact aim."""
    reset_scene()
    _MAT_CACHE.clear()
    _PROC_IMG_CACHE.clear()
    configure_cycles(samples, width, height, exposure=-0.18)
    add_bloom_compositor(threshold=1.12, strength=0.48, size=0.72)

    build_dramatic_storm_sunset_world()
    proc_imgs = build_procedural_pixel_textures()

    mats: dict[str, bpy.types.Material] = {
        "andesite": tex_material("m_andesite", "block/andesite_hull", metallic=0.32, roughness=0.48, bevel_radius=0.028, bump_strength=0.14),
        "brass": tex_material("m_brass", "block/brass_casing", metallic=0.84, roughness=0.26, bevel_radius=0.026, bump_strength=0.12),
        "coil": tex_material("m_coil", "block/accelerator_coil", metallic=0.65, roughness=0.30, emission_strength=2.6, bevel_radius=0.02, bump_strength=0.10),
        "honey": tex_material("m_honey", "block/viscous_turbine_side", metallic=0.12, roughness=0.18, emission_strength=1.6, alpha=0.92, bevel_radius=0.02, bump_strength=0.08),
        "coolant": tex_material("m_coolant", "block/coolant_jacket", metallic=0.25, roughness=0.20, emission_strength=2.6, bevel_radius=0.02, bump_strength=0.08),
        "stone_brick": make_voxel_material("m_stone_brick", proc_imgs["stone_brick"], metallic=0.08, roughness=0.68, bevel_radius=0.030, bump_strength=0.18),
        "spruce": make_voxel_material("m_spruce", proc_imgs["spruce_plank"], metallic=0.04, roughness=0.62, bevel_radius=0.024, bump_strength=0.16),
        "iron": make_voxel_material("m_iron", proc_imgs["riveted_iron"], metallic=0.62, roughness=0.38, bevel_radius=0.026, bump_strength=0.14),
        "copper": make_voxel_material("m_copper", proc_imgs["copper_plate"], metallic=0.78, roughness=0.32, bevel_radius=0.024, bump_strength=0.12),
        "lantern": make_voxel_material("m_lantern", proc_imgs["lantern"], metallic=0.35, roughness=0.30, emission_strength=5.2, bevel_radius=0.022, bump_strength=0.08),
        "red_hull": make_voxel_material("m_red_hull", proc_imgs["red_hull"], metallic=0.22, roughness=0.58, bevel_radius=0.028, bump_strength=0.15),
        "crate": make_voxel_material("m_crate", proc_imgs["ammo_crate"], metallic=0.15, roughness=0.55, bevel_radius=0.024, bump_strength=0.14),
        "snow": make_voxel_material("m_snow", proc_imgs["snow"], metallic=0.0, roughness=0.78, bevel_radius=0.04, bump_strength=0.08),
        "mtn_stone": make_voxel_material("m_mtn_stone", proc_imgs["mtn_stone"], metallic=0.04, roughness=0.82, bevel_radius=0.04, bump_strength=0.16),
        "pine": make_voxel_material("m_pine", proc_imgs["pine"], metallic=0.0, roughness=0.86, bevel_radius=0.04, bump_strength=0.14),
        "river": make_voxel_material("m_river", proc_imgs["river"], metallic=0.15, roughness=0.18, bevel_radius=0.0, bump_strength=0.06),
        "plasma_core": solid_material("vfx_plasma_core", (0.76, 0.98, 1.0, 1.0), emission=(0.45, 0.96, 1.0), emission_strength=32.0),
        "plasma": solid_material("vfx_plasma", (0.14, 0.88, 1.0, 1.0), emission=(0.08, 0.84, 1.0), emission_strength=16.0),
        "shock": make_translucent_energy_material("vfx_shock", (0.35, 0.94, 1.0), emission_strength=7.5, base_alpha=0.05, edge_alpha=0.78),
        "hot_barrel": solid_material("vfx_hot_barrel", (1.0, 0.24, 0.02, 1.0), metallic=0.45, roughness=0.34, emission=(1.0, 0.20, 0.01), emission_strength=8.5),
        "tracer": solid_material("vfx_tracer", (1.0, 0.84, 0.30, 1.0), emission=(1.0, 0.70, 0.14), emission_strength=22.0),
        "flash_core": solid_material("vfx_flash_core", (1.0, 0.97, 0.82, 1.0), emission=(1.0, 0.94, 0.65), emission_strength=36.0),
        "flash_flame": make_translucent_energy_material("vfx_flash_flame", (1.0, 0.48, 0.06), emission_strength=16.0, base_alpha=0.25, edge_alpha=0.92),
        "missile_trail": make_translucent_energy_material("vfx_missile_trail", (1.0, 0.86, 0.60), emission_strength=3.2, base_alpha=0.14, edge_alpha=0.58),
        "shield_enemy": make_translucent_energy_material("vfx_shield_enemy", (0.18, 0.88, 1.0), emission_strength=2.8, base_alpha=0.04, edge_alpha=0.52),
        "cloud_top": solid_material("vfx_cloud_top", (0.42, 0.48, 0.56, 1.0), roughness=0.96),
        "cloud_low": solid_material("vfx_cloud_low", (0.95, 0.78, 0.62, 1.0), roughness=0.94, emission=(0.95, 0.68, 0.40), emission_strength=0.16),
    }

    mat_exp_fire = make_volumetric_fireball_material("VolFireHero", fire_intensity=34.0, smoke_density=2.6, noise_scale=4.4)
    mat_exp_small = make_volumetric_fireball_material("VolFireSmall", fire_intensity=24.0, smoke_density=2.2, noise_scale=4.8)
    mat_smoke_dark = make_volumetric_smoke_material("VolSmokeDark", color=(0.22, 0.22, 0.25), density=1.15, noise_scale=3.8)
    mat_mist_valley = make_volumetric_smoke_material("VolMistValley", color=(0.98, 0.76, 0.52), density=0.040, noise_scale=1.2)

    # --- 1. Hero Friendly Super-Dreadnought angled dramatically across foreground ---
    ship_yaw = math.radians(-22.0)
    ship_matrix = Matrix.Translation(Vector((0.0, 0.0, 0.0))) @ Euler((0.0, 0.0, ship_yaw)).to_matrix().to_4x4()
    ship_grid, _ = build_friendly_dreadnought(mats, ship_matrix)

    # --- 2. Vast Enemy Sky-Fleet silhouetted in the golden sunset distance! ---
    enemy1_pos = Vector((40.0, 56.0, 5.8))
    enemy1_mat = Matrix.Translation(enemy1_pos) @ Euler((0.0, 0.0, math.radians(-10.0))).to_matrix().to_4x4()
    build_enemy_warship("EnemyFlagship", mats, enemy1_mat, length_scale=1.15)

    enemy2_pos = Vector((15.0, 74.0, 12.2))
    enemy2_mat = Matrix.Translation(enemy2_pos) @ Euler((0.0, 0.0, math.radians(-14.0))).to_matrix().to_4x4()
    build_enemy_warship("EnemyCruiser", mats, enemy2_mat, length_scale=0.88)

    enemy3_pos = Vector((78.0, 96.0, 14.8))
    enemy3_mat = Matrix.Translation(enemy3_pos) @ Euler((0.0, 0.0, math.radians(-6.0))).to_matrix().to_4x4()
    build_enemy_warship("EnemyEscort", mats, enemy3_mat, length_scale=0.82)

    # Sleek translucent hexagonal Energy Shield dome flaring around EnemyCruiser!
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=13.2, location=enemy2_pos + Vector((0.0, 0.0, 2.2)))
    sh_dome = bpy.context.active_object
    sh_dome.name = "EnemyCruiserShield"
    sh_dome.scale = (1.18, 0.58, 0.65)
    sh_dome.rotation_euler = Euler((0.0, 0.0, math.radians(-14.0)))
    sh_dome.data.materials.append(mats["shield_enemy"])
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=13.3, location=enemy2_pos + Vector((0.0, 0.0, 2.2)))
    sh_wire = bpy.context.active_object
    sh_wire.name = "EnemyCruiserShieldWire"
    sh_wire.scale = (1.18, 0.58, 0.65)
    sh_wire.rotation_euler = Euler((0.0, 0.0, math.radians(-14.0)))
    wf = sh_wire.modifiers.new("Wireframe", "WIREFRAME")
    wf.thickness = 0.032
    sh_wire.data.materials.append(mats["plasma"])

    # --- 3. Mathematically Exact-Aiming Weapons (verified ZERO own-ship clipping!) ---
    impact_main = enemy1_pos + Vector((-2.0, -3.2, 2.0))

    rail_mount = ship_matrix @ Vector((-3.0, 0.0, 6.0))
    rail_muzzle, rail_dir = build_hero_railgun_turret("HeroRailgun", rail_mount, impact_main, mats)
    verify_ray_clears_ship("HeroRailgun", rail_muzzle, rail_dir, ship_grid, ship_matrix)

    gat1_mount = ship_matrix @ Vector((6.0, 3.2, 5.4))
    gat1_target = impact_main + Vector((2.6, 0.0, 0.4))
    gat1_muzzle, gat1_dir = build_hero_gatling_turret("HeroGatlingPort", gat1_mount, gat1_target, mats)
    verify_ray_clears_ship("HeroGatlingPort", gat1_muzzle, gat1_dir, ship_grid, ship_matrix)

    gat2_mount = ship_matrix @ Vector((1.0, -2.0, 6.0))
    gat2_target = impact_main + Vector((-2.4, 0.4, 0.8))
    gat2_muzzle, gat2_dir = build_hero_gatling_turret("HeroGatlingMid", gat2_mount, gat2_target, mats)
    verify_ray_clears_ship("HeroGatlingMid", gat2_muzzle, gat2_dir, ship_grid, ship_matrix)

    # --- 4. Real Raytraced Plasma Beam, Lightning Arcs, Mach Shock-Cones, Tracers & Brass Casings ---
    add_beam_cylinder("RailPlasmaCore", rail_muzzle, impact_main, 0.19, mats["plasma_core"], vertices=12)
    add_beam_cylinder("RailPlasmaSheath", rail_muzzle, impact_main, 0.48, mats["shock"], vertices=14)
    add_jagged_lightning_arc("RailLightningA", rail_muzzle, impact_main, 26, 1.15, 0.075, mats["plasma_core"], seed=101)
    add_jagged_lightning_arc("RailLightningB", rail_muzzle, impact_main, 22, 0.78, 0.050, mats["plasma"], seed=202)
    for dist_s, r_in, r_out in ((2.2, 1.5, 2.55), (5.8, 1.85, 3.15), (10.2, 1.25, 2.15)):
        add_mach_shock_ring(f"MachShock_{dist_s}", rail_muzzle + rail_dir * dist_s, rail_dir, r_in, r_out, mats["shock"])

    rng = random.Random(9001)
    for gname, gmuz, gdir, gtgt in (
        ("GatPort", gat1_muzzle, gat1_dir, gat1_target),
        ("GatMid", gat2_muzzle, gat2_dir, gat2_target),
    ):
        add_starburst_muzzle_flash(f"{gname}_Flash", gmuz, gdir, 1.05, mats["flash_core"], mats["flash_flame"])
        dist = (gtgt - gmuz).length
        up_v = Vector((0.0, 0.0, 1.0))
        side_v = gdir.cross(up_v).normalized()
        for ti in range(13):
            frac = 0.04 + ti * 0.074 + rng.uniform(-0.012, 0.012)
            spread = side_v * rng.uniform(-0.4, 0.4) + up_v * rng.uniform(-0.28, 0.28)
            p0 = gmuz + gdir * (dist * frac) + spread * frac * 3.5
            p1 = gmuz + gdir * (dist * min(0.99, frac + 0.048)) + spread * (frac + 0.048) * 3.5
            add_beam_cylinder(f"{gname}_Tracer_{ti}", p0, p1, 0.075, mats["tracer"], vertices=6, taper_end=0.02)

        ejection_origin = gmuz - gdir * 3.6 + side_v * 0.9
        for ci in range(14):
            off = Vector((rng.uniform(-1.8, 1.4), rng.uniform(-1.5, 1.5), rng.uniform(-1.2, 2.0)))
            add_box(
                f"{gname}_Casing_{ci}",
                ejection_origin + off,
                Vector((0.10, 0.26, 0.10)),
                mats["brass"],
                rotation=Euler((rng.uniform(0, 3.1), rng.uniform(0, 3.1), rng.uniform(0, 3.1))),
            )

    # --- 5. Sleek Curving AC6-Style Missile Salvo launching from visible Aft VLS Pod -> EnemyCruiser! ---
    vls_origin = ship_matrix @ Vector((-8.0, 3.0, 8.2))
    for mi in range(5):
        p0 = vls_origin + Vector((rng.uniform(-0.8, 0.8), rng.uniform(-0.6, 0.6), 0.0))
        p1 = p0 + Vector((-1.5 + mi * 1.6, 10.0, 13.5 + mi * 1.4))
        p2 = enemy2_pos + Vector((-8.0 + mi * 3.2, -20.0, 14.0 - mi * 1.1))
        p3 = enemy2_pos + Vector((-4.5 + mi * 2.1, -6.5, 2.2 + (mi % 2) * 1.6))
        prev = p0
        steps = 16
        for si in range(1, steps + 1):
            t = si / steps
            mt = 1.0 - t
            pt = (mt**3) * p0 + 3 * (mt**2) * t * p1 + 3 * mt * (t**2) * p2 + (t**3) * p3
            if si <= steps - 2:
                add_beam_cylinder(f"AC6Trail_{mi}_{si}", prev, pt, 0.055 + 0.055 * (1.0 - t), mats["missile_trail"], vertices=6)
            else:
                add_beam_cylinder(f"AC6Warhead_{mi}_{si}", prev, pt, 0.18, mats["flash_core"], vertices=8)
            prev = pt

    # --- 6. Blazing Volumetric Fireball Explosion + Backlit Smoke Plumes + Tumbling Voxel Debris! ---
    def add_vol_sphere(vname: str, loc: Vector, scale: tuple[float, float, float], vmat: bpy.types.Material) -> None:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1.0, location=loc)
        obj = bpy.context.active_object
        obj.name = vname
        obj.scale = scale
        obj.data.materials.append(vmat)

    # Incandescent fiery blast erupting OUTWARD from EnemyFlagship with crisp flame detail & billowing smoke!
    add_vol_sphere("MainBlast_FireCore", impact_main + Vector((0.0, -1.2, 0.8)), (6.6, 5.6, 6.6), mat_exp_fire)
    add_vol_sphere("MainBlast_FireFlare1", impact_main + Vector((3.6, -0.6, 2.8)), (4.4, 4.0, 4.4), mat_exp_fire)
    add_vol_sphere("MainBlast_FireFlare2", impact_main + Vector((-3.2, -0.8, -1.4)), (3.8, 3.4, 3.8), mat_exp_fire)
    add_vol_sphere("MainBlast_FireFlare3", impact_main + Vector((1.2, -1.4, -2.6)), (3.2, 3.0, 3.2), mat_exp_fire)
    add_vol_sphere("MainBlast_SmokeBack1", impact_main + Vector((-2.6, 3.8, 7.4)), (6.8, 5.8, 7.6), mat_smoke_dark)
    add_vol_sphere("MainBlast_SmokeBack2", impact_main + Vector((4.8, 4.2, 6.0)), (5.6, 4.8, 6.0), mat_smoke_dark)
    add_point_light("MainBlastLight", impact_main + Vector((-1.5, -4.0, 1.5)), 150000.0, (1.0, 0.44, 0.06), radius=3.8)

    # Secondary blazing hit on EnemyCruiser!
    c2_hit = enemy2_pos + Vector((2.5, -3.0, 2.0))
    add_vol_sphere("CruiserBlast", c2_hit, (4.4, 3.8, 4.6), mat_exp_small)
    add_point_light("CruiserBlastLight", c2_hit + Vector((0.0, -2.0, 0.5)), 42000.0, (1.0, 0.48, 0.12), radius=2.2)

    # Flickering stern deck blaze & continuous wispy wind-swept smokestack plume on our flagship!
    stern_fire_pos = ship_matrix @ Vector((-12.0, -1.5, 6.6))
    add_vol_sphere("AftStackFire", stern_fire_pos, (1.6, 1.5, 2.1), mat_exp_small)
    add_point_light("AftFireLight", stern_fire_pos + Vector((0.0, -0.8, 0.6)), 7500.0, (1.0, 0.40, 0.06), radius=1.0)
    stack_top = ship_matrix @ Vector((-10.0, 0.0, 11.2))
    for si in range(7):
        t = si / 6.0
        pos_s = stack_top + Vector((-1.4 - t * 9.5, t * 4.5, 1.0 + t * 8.2))
        sc = 1.45 + t * 2.55
        add_vol_sphere(f"StackSmoke_{si}", pos_s, (sc * 1.25, sc * 0.9, sc * 0.95), mat_smoke_dark)

    # 54 Blazing Ember Sparks & Tumbling Voxel Hull Shards flying outward from EnemyFlagship!
    for di in range(54):
        dir_v = Vector((rng.uniform(-1.0, 1.0), rng.uniform(-1.0, 1.0), rng.uniform(-0.6, 1.0))).normalized()
        dist_d = rng.uniform(3.8, 15.5)
        pos_d = impact_main + dir_v * dist_d
        if di < 24:
            add_beam_cylinder(f"BlastSpark_{di}", pos_d, pos_d + dir_v * rng.uniform(1.6, 3.8), 0.11, mats["tracer"], vertices=6, taper_end=0.01)
        else:
            sz = rng.uniform(0.38, 0.95)
            dmat = mats["iron"] if di % 3 else (mats["brass"] if di % 2 else mats["andesite"])
            add_box(
                f"BlastDebris_{di}",
                pos_d,
                Vector((sz, sz, sz)),
                dmat,
                rotation=Euler((rng.uniform(0, 3.1), rng.uniform(0, 3.1), rng.uniform(0, 3.1))),
            )

    # --- 7. High-Altitude Voxel Mountain Valley + Authentic Stepped Minecraft Cloud Canopies ---
    build_voxel_mountain_valley(mats)

    # Overhead dramatic stepped Minecraft voxel clouds framing the upper sky (visible right in frame!)
    add_stepped_minecraft_cloud(
        "CloudUpper_Left",
        Vector((-28.0, 30.0, 21.5)),
        [(-3, 2, -1, 1), (-1, 4, 0, 2), (-4, 0, 1, 2)],
        3.5,
        mats["cloud_top"],
    )
    add_stepped_minecraft_cloud(
        "CloudUpper_MidLeft",
        Vector((-8.0, 48.0, 27.5)),
        [(-2, 3, -1, 1), (0, 5, 0, 1), (-3, 1, 1, 2)],
        3.5,
        mats["cloud_top"],
    )
    add_stepped_minecraft_cloud(
        "CloudUpper_Right",
        Vector((44.0, 72.0, 30.5)),
        [(-4, 3, -1, 1), (-2, 5, 0, 2), (1, 6, -2, 0)],
        4.0,
        mats["cloud_low"],
    )
    add_stepped_minecraft_cloud(
        "CloudUpper_FarRight",
        Vector((84.0, 92.0, 30.0)),
        [(-3, 4, -1, 1), (-1, 5, 0, 2)],
        4.2,
        mats["cloud_low"],
    )

    # Lower sunlit stepped Minecraft voxel clouds framing the alpine river valley far below!
    add_stepped_minecraft_cloud(
        "CloudLower_Left",
        Vector((-36.0, 14.0, -24.0)),
        [(-3, 2, -2, 2), (-1, 4, -1, 3), (-4, 1, 1, 3)],
        4.5,
        mats["cloud_low"],
    )
    add_stepped_minecraft_cloud(
        "CloudLower_Right",
        Vector((46.0, 18.0, -26.0)),
        [(-2, 3, -2, 2), (0, 5, -1, 3), (-3, 1, 0, 2)],
        4.8,
        mats["cloud_low"],
    )
    add_stepped_minecraft_cloud(
        "CloudLower_Far",
        Vector((54.0, 76.0, -22.0)),
        [(-4, 4, -2, 2), (-2, 6, 0, 3)],
        5.5,
        mats["cloud_low"],
    )

    # Low valley-hugging golden mist pancakes strictly below Z = -38 (adds rich atmospheric aerial depth!)
    add_vol_sphere("GoldenValleyMist_1", Vector((12.0, 36.0, -52.0)), (62.0, 52.0, 12.0), mat_mist_valley)
    add_vol_sphere("GoldenValleyMist_2", Vector((52.0, 80.0, -48.0)), (68.0, 56.0, 14.0), mat_mist_valley)

    # --- 8. Grand Wide-Angle 24mm Hero Camera showing ENTIRE Dreadnought + Vast Exploding Sky Fleet! ---
    make_camera("BattleCam", Vector((4.5, -35.5, 17.8)), Vector((11.0, 16.0, 3.2)), lens=24.0)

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
