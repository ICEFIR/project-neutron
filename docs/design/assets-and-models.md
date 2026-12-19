---
kind: design
area: assets
status: current
last_verified: 2026-12-19
---

# Assets, 3D Models & Visual Direction

## Summary

Project Neutron aligns with **Create 6.0+**'s riveted brass, oxidized copper, and dark andesite industrial aesthetic, contrasted against high-energy cyan resonant crystals, violet EMP arcs, and glowing golden honey fluid chambers (D-006). All in-game 16×16 textures, Minecraft 1.21.1 blockstates/models, and Blockbench `.bbmodel` mockups are generated and validated deterministically by `scripts/generate_assets.py`.

## Concept Art Reference

![Skybattle Concept](../../docs/assets/concept/banner-skybattle.jpg)

![Leviathan 800mm+ Ultra-Long Triple Super-Cannon](../../docs/assets/concept/concept-super-cannon.jpg)

| Naval Multi-Barrel Turret Lineup (2× / 3× / 4× / 5×) | Super-Dreadnought Naval Broadside |
|---|---|
| ![Naval Turrets Lineup](../../docs/assets/concept/concept-naval-turrets-sheet.jpg) | ![Dreadnought Broadside](../../docs/assets/concept/banner-dreadnought-broadside.jpg) |

| Kinetic Broadside Battle | Shipboard Munitions Workshop & Ammo Rails |
|---|---|
| ![Kinetic Battle Concept](../../docs/assets/concept/banner-kinetic-battle.jpg) | ![Munitions Workshop Concept](../../docs/assets/concept/concept-munitions-workshop.jpg) |

| Core Machines Sheet | Reactor Bay & Holographic Blueprints |
|---|---|
| ![Machines Concept](../../docs/assets/concept/concept-blocks-sheet.jpg) | ![Reactor & Blueprint Concept](../../docs/assets/concept/concept-reactor-blueprint.jpg) |

## Material Palette

Defined centrally in `scripts/generate_assets.py` (`PALETTE`) and enforced for both procedural textures and quantized concept imports (`--quantize`):

- **Structural metals:** Andesite dark/mid/light (`#30343A`–`#6A727C`), Industrial Iron (`#22262E`–`#3E444E`)
- **Create brass & copper:** Brass shadow/mid/light/bright (`#7A5622`–`#F8DE8A`), Copper coils (`#763C2A`–`#E09062`)
- **Neutron & cryo energy:** Deep/mid/glow/core cyan (`#0C5274`–`#E4FFFF`)
- **EMP & disruption:** Deep/mid/glow violet (`#4A1C7A`–`#D698FF`)
- **Viscous honey & thermal buffers:** Deep/mid/glow amber (`#9C560E`–`#FCCE48`)

## Satin-Metallic Concept-Art Block Direction (Pass 5)

Project Neutron preserves crisp nearest-sampled `16×16` Minecraft block silhouettes (zero mirror-chrome or smooth-cylinder loss of voxel identity) while differentiating material light response so gold, copper, steel, and oak read unmistakably like our concept paintings (`scripts/upgrade_skybattle_pass5.py`, `.agents/skills/concept-art-to-3d/references/compare-page.md`):

| Material Family | 16×16 Tile Construction | Metallic | Roughness | Specular | Micro-Bump |
|---|---|---:|---:|---:|---:|
| **Gold & Brass** | Smooth satin base + crisp `1px` pale-lemon catch-edges, horizontal brushed grain (zero diagonal chevrons), subtle corner rivets | `0.36` | `0.44` | `0.46` | `0.032` |
| **Copper Windings** | Vivid hammered salmon-copper ridges over dark recessed grooves | `0.34` | `0.48` | `0.42` | `0.040` |
| **Hull Steel & Iron** | 45/55 smooth brushed base + forged plate bevels & restrained corner fasteners (no noisy speckle) | `0.24` | `0.56` | `0.36` | `0.038` |
| **Oak & Timber** | Staggered warm plank lengths & recessed seams (matte contrast against satin metal) | `0.00` | `0.84` | `0.10` | `0.035` |

- **Ordnance & Effects Invariants:** Keep VLS missile launcher blast covers full-height and structurally sealable; drive shield missile impact glow through tight (`~3.4m`) curved 3D hex cells without obscuring hull silhouettes; keep `Guide crystal` bus tiles 100% pure luminous white-cyan (`Emission = 1.45`).
- **Permanent Visual Comparison Hub:** Open [latest-compare.html](../assets/concept/latest-compare.html) (regenerated automatically by `just compare-page` / `just render-skybattle-pass5`) to drag-wipe **Before ↔ Latest** and **Concept ↔ Latest** plus inspect `3×` and `10×` crops after every pass.

## Real GPU Renders (Blender Cycles OptiX & Rust `wgpu`, D-015)

| Blender Cycles OptiX — Actual Minecraft JSON Models | Rust `wgpu` — Live `neutron-sim` AC6 Battle |
|---|---|
| ![Blender Cycles Block Showcase](../../docs/assets/concept/render-blender-showcase.png) | ![Rust wgpu Live Sim Battle](../../docs/assets/concept/render-wgpu-live-battle.png) |

![Blender Cycles Exact-Aim 3D Battle](../../docs/assets/concept/render-blender-kinetic-battle.png)

## Generated In-Game Resources & Blockbench Mockups

![Texture Atlas Preview](../../docs/assets/concept/texture-atlas-preview.png)

![3D Block Model Preview](../../docs/assets/concept/models-3d-preview.png)

| Asset ID | Minecraft Resource Paths | Blockbench Mockup |
|---|---|---|
| `neutron:shield_projector` | `blockstates/`, `models/block/`, `models/item/` | `assets-src/blockbench/shield_projector.bbmodel` |
| `neutron:kinetic_flux_generator` | `blockstates/`, `models/block/`, `models/item/` | `assets-src/blockbench/kinetic_flux_generator.bbmodel` |
| `neutron:viscous_turbine` | `blockstates/`, `models/block/`, `models/item/` | `assets-src/blockbench/viscous_turbine.bbmodel` |
| `neutron:emp_turret_base` | `blockstates/`, `models/block/`, `models/item/` | `assets-src/blockbench/emp_turret_base.bbmodel` |
| `neutron:accelerator_breech` | `blockstates/`, `models/block/`, `models/item/` | `assets-src/blockbench/accelerator_breech.bbmodel` |
| `neutron:accelerator_coil` | `blockstates/`, `models/block/`, `models/item/` | `assets-src/blockbench/accelerator_coil.bbmodel` |
| `neutron:neutron_crystal_block` | `blockstates/`, `models/block/`, `models/item/` | standard `block/cube_all` |
| `neutron:resonant_crystal`, `emp_launcher`, `neutron_blueprint` | `models/item/`, `textures/item/` | 16×16 generated item sprites |

## Commands & Invariants

- **Regenerate assets & previews:** `just assets-gen` (requires Pillow).
- **Validate all references & PNG dimensions:** `just assets-check` (pure Python stdlib; runs in `just gates` and CI).
- **Render real 3D Cycles OptiX scenes:** `just render-blender --scene all` (requires Blender on PATH).
- **Refresh permanent Before / After visual hub:** `just compare-page` (outputs `docs/assets/concept/latest-compare.html`).
- **Render live `neutron-sim` battle via Rust `wgpu`:** `just render-sim` (runs on host Vulkan/DX12/Metal GPU).
- **Quantize concept art to Create palette:** `python3 scripts/generate_assets.py --quantize <in.png> <out.png> --size 16`.
- Every blockstate must resolve to an existing model, every model texture reference in `neutron:` must resolve to a valid 16×16 or 32×32 PNG, and every `.bbmodel` must parse with non-empty cube geometry.
