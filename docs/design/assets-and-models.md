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

Use the [concept art to 3D skill](../../.agents/skills/concept-art-to-3d/SKILL.md) to build an editable scene and compare its [individual parts](ship-comparison.md). Run `just ship-inspect` to reopen the packed Skybattle file and write projected origins and local positions to `.agent-tmp/ship-audit/`. The coordinates guide crop selection. An origin may be hidden or outside its own silhouette, so verify the point in the actual frame.

The [ship anatomy report](ship-anatomy.md) pairs enlarged reference views with 124 numbered details, the job of each assembly and a mechanical audit. Use the numbered keys to check silhouettes, connections, wear and materials before adjusting the lighting. The [ship material guide](ship-materials.md) distinguishes Minecraft gold on the breech from Create-style brass on the gears. Compare the grain, edge wear and shaded returns before grading.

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

## Clean Matte Block Surface Direction (Official Art Direction)

Project Neutron uses **Codex's Clean Matte Block Surface Direction** across all hero renders, in-game textures, and upcoming Leviathan / Skybattle rebuilds. Brass, copper, and iron describe the color, block construction, and subtle bevel wear—not glossy metallic shaders or noisy micro-bump:

| Parameter | Official Target | Visual Intent |
|---|---|---|
| **Shader Response (Opaque Blocks)** | `Metallic = 0.0`, `Roughness = 0.86`, `Specular IOR Level = 0.14`, `Coat = 0.0`, **unmodified normals** | Crisp, clean Create-style block planes shaped by sunlight, sky fill, contact shadows, and warm bounce—zero metallic glare or noisy bump static. |
| **16×16 Tile Construction** | Smooth restrained dark charcoal/steel & ochre-brass faces with crisp `1px` pale catch-edges and dark border joints | Every full block reads cleanly side-by-side at thumbnail and `10×` crop scale; zero noisy speckle or repeated diagonal chevrons across flat walls. |
| **Material Differentiation** | **Iron/Steel:** charcoal face + subtle cool-grey bevel; **Brass/Gold:** warm ochre face + pale top bevel + dark joint; **Copper:** red-brown body; **Oak:** matte warm planks | Distinct silhouette & color readability even in deep shadow without relying on specular highlights. |
| **Reflective / Luminous Exceptions** | Water, sight glass (`IOR 1.46`), glowing honey chambers, cyan accelerator bands, pilot lamps, shield fields | Reserve specular reflection and emission strictly for fluids, glazing, and active energy/light sources. |

- **Ordnance & Effects Invariants:** Keep VLS missile launcher blast covers full-height and structurally sealable; drive shield missile impact glow through tight (`~3.4m`) curved 3D hex cells without obscuring hull silhouettes; keep `Guide crystal` bus tiles 100% pure luminous white-cyan (`Emission = 1.45`); render Leviathan Mach shockwave arcs in crisp cool-silver translucent vapor over soft backlit ember smoke + pinpoint sparks.
- **Permanent Visual Comparison Hub:** Open [latest-compare.html](../assets/concept/latest-compare.html) (regenerated automatically by `just compare-page`) to drag-wipe **Before ↔ Latest** and **Concept ↔ Latest** plus inspect `3×` and `10×` crops across both Skybattle and Leviathan passes.

## Block silhouettes in cinematic shots

The Minecraft block is the scale reference for the entire shot. Keep long straight armor courses, stepped keels, squared cargo, chunky turrets and terraced mountain silhouettes visible at trailer size. Allow diagonals where the machinery needs them. A pitched barrel carries its own local cross-section with it.

- **Large forms.** Start with full blocks, slabs and stairs. Use flat broad faces on receivers, housings, ammunition and engines. A large shaft can suggest a circle with a stair cut at each corner. The opening through a jacket stays square and centered. Keep the teeth, paddles and outer steps readable against the sky.
- **Structural slopes.** Use a continuous flat diagonal when a single plate spans two supports. Keep the plate thick, with sharp corners, a squared seat and a recessed face. The Skybattle beam mount uses two triangular plates beside the instrument. Check the dark outer edge and the lit inset separately. Pixel staircasing alone is weak evidence for modeled treads. Keep genuine steps where repeated horizontal tops and vertical risers are visible, such as the bow and stepped rotor tips.
- **Diagonal faces.** The skyship accelerator has four flat sides and four broad 45° shoulders. Continue the copper windings across these planes. Run a cyan line along each upper shoulder as well as the side and interrupt both with gold clamps. Keep the siege bores square. Cut the four outer corners of the bronze housings and cyan rings. Three housings bound two pairs of rings on each tube.
- **Landscape.** Generate original 16×16 tiles for the alpine valley with nearest sampling. Grass has a jagged fringe on its dirt sides. Dark trunks and tiered leaves break up the ridges. Use light shoals against gravel and a darker reflective channel with horizontal ripple marks. Water is opaque in these distance shots. The terrain uses 1.25 scene units per cell for staging. Group oak crowns and layered conifers over moss patches. Alpha gaps break up the leaf edges.
- **Fine detail.** Reserve fractional geometry for ledges, clips, copper ribs, seals, guides and fasteners. Use hard pixel transitions for material patterns. Paint short, narrow highlights on brass, red-brown turns distinct on copper and a few broad yellow-orange patches inside the honey sleeves. Sample the sleeves in one ship-local grid so the pattern continues across joints.
- **Effects.** Keep a shield dome and beam physically coherent in space. Give contact rings, compression fronts, missile bodies and exhaust fragments visible square cells. Use soft sun shafts, bounce, smoke and haze to separate depth. Watch for bloom that merges the stairs into smooth hoops.

Run the [thumbnail, end-view and enlarged-crop checks](../../.agents/skills/concept-art-to-3d/SKILL.md#lock-the-visual-language-before-adding-detail) before accepting a change to the art direction.

## Sub-block detailing

The [modular cannon design](vision.md#6-modular-big-cannons-customizable-kinetic-weapons-ammo-logistics-ac6-missiles--interception) gives players control over the machinery. A placed section supplies its own fine geometry. The same principle applies to selected ship parts such as engine nacelles, winches and armor edges. No player chiseling or inventory of individual rivets is required.

| Part | Player choice | Automatic detail |
|---|---|---|
| Barrel | Caliber, length, number of bores | Recessed muzzle, stepped liner, locking pins, joint bands |
| Accelerator | Coil count and coolant connections | Split collars, clamps, bus bars, connected pipe elbows |
| Turret | Bed, elevation assembly and ammo feed | Bearings, gear teeth, recoil slides, shell guides |
| Engine and hull | Nacelle, armor run and end pieces | Shaft bosses, access panels, corner trim and fasteners |

**Art direction.** Keep the stepped silhouette legible across a valley. At deck distance, use modeled recesses and projecting edges to catch light. Put scratches and flush seams in the pixel texture. Keep the bore center, connection sockets and moving pivots aligned at every distance. The Blender sets use one unit per block and include fittings as thin as 1/16 block. They are visual studies with their own proportions, independent of gameplay caliber and collision.

![Five-section cannon study with a recessed muzzle, two barrel sections and twin coils](../assets/concept/render-blender-module-study.png)

**Editable study.** Align the [muzzle](../../assets-src/blockbench/study_muzzle.bbmodel), two copies of the [barrel](../../assets-src/blockbench/study_barrel.bbmodel) and two [coil](../../assets-src/blockbench/study_coil.bbmodel) sections along local +X, spaced 16 model units apart. The bore is centered at Y = Z = 8. The sleeve projects half a model unit (1/32 block) beyond the jacket. These standalone Blockbench studies use existing textures and have no registered gameplay blocks. Keep them separate from the generated in-game resources below.

**Proposed game rendering.** Start with the existing generated cuboids and Blockbench workflow. [NeoForge 1.21.1 model elements](https://docs.neoforged.net/docs/1.21.1/resources/client/models/) use sixteenths of a block. Prototype 1/16-block geometry and test half-unit offsets for finer edges where useful. Texture resolution is independent of geometry precision. Use connected variants for exposed ends, joins and service ports. Instance repeated moving parts in the existing OpenGL/Flywheel path (D-015). Drop small fittings at distance while retaining the profile and lit rings.

The server owns functional sections, occupied space, assembly cost and firing clearance in ship-local coordinates (D-001, D-010, D-013). Decorative detail stays within the reserved envelope and adds no separate blocks, collision bodies, ticking entities or network state. The [prototype plan](../plans/cannon-assembly.md) covers the open choices.

## Real GPU Renders (Blender Cycles OptiX & Rust `wgpu`, D-015)

| Blender Cycles OptiX — Actual Minecraft JSON Models | Rust `wgpu` — Live `neutron-sim` AC6 Battle |
|---|---|
| ![Blender Cycles Block Showcase](../../docs/assets/concept/render-blender-showcase.png) | ![Rust wgpu Live Sim Battle](../../docs/assets/concept/render-wgpu-live-battle.png) |

![Blender Cycles Exact-Aim 3D Battle](../../docs/assets/concept/render-blender-kinetic-battle.png)

| Skybattle | Super cannon |
|---|---|
| ![Shield intercepts and accelerator fire](../assets/concept/render-blender-skybattle.png) | ![Triple-bore siege battery](../assets/concept/render-blender-super-cannon.png) |

Run `git lfs pull` to fetch the packed sets in `studio/`. In Blender, append a ship collection into a shot file and move its root. The skyship has independent propeller and accelerator pivots. The siege battery elevates as a unit. The kinetic battle includes BattleCam, Broadside, Siege and Escort cameras. Effects are staged in world space for the stills.

For the enemy capital ship append the `Struck battleship` collection from `studio/skybattle.blend`. Its root is on the impact face. Local X increases toward the stern. Rotate each of the three turret parents around local Z and the two rotor parents around local X. The world-space beam and particles stay in the battle set. Recheck clearances before animating.

Generate a still with `just render-blender --scene skybattle --samples 112`. Substitute `super-cannon` or `battle` for the other sets. Adding `--save-blend` rebuilds the corresponding `skybattle.blend`, `super-cannon.blend` or `kinetic-battle.blend` from Python, overwriting manual edits in that set.

### Close-up review

1. Run `just render-blender --scene super-cannon --preview --width 1152 --height 648 --samples 10` for a scratch render. Substitute `skybattle` for the other ship. Preview mode writes to `.agent-tmp/blender-preview/` and excludes `--save-blend`.
2. Run `just compare-blender --scene super-cannon --render-dir .agent-tmp/blender-preview` with Pillow installed. Open the paired panels in `.agent-tmp/blender-detail/`. Skybattle has nine pairs and the siege has six, with separate crop centers for the painting and camera. Update the regions in `scripts/compare_blender.py` if the composition changes.
3. Check the [mechanical audit](ship-anatomy.md#mechanical-audit) in orthographic views before accepting a close match in perspective. Run `just compare-blender` after rendering Skybattle. All three comparison commands default to Skybattle. Select Leviathan separately with `--scene super-cannon`.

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
