<div align="center">

<img src="docs/assets/concept/banner-skybattle.jpg" alt="Project Neutron — Flying Create: Aeronautics airship with cyan hexagonal Energy Shield deflecting an AC6 missile swarm while firing a spinal Particle Accelerator lance" width="100%" />

# PROJECT NEUTRON

**Create 6.0+ & Create: Aeronautics (Sable) expansion powered by a deterministic Rust SIMD simulation engine.**

[![CI](https://github.com/ICEFIR/project-neutron/actions/workflows/ci.yml/badge.svg)](https://github.com/ICEFIR/project-neutron/actions/workflows/ci.yml)
![Minecraft 1.21.1](https://img.shields.io/badge/Minecraft-1.21.1%20NeoForge-orange)
![Create 6.0+ & Sable](https://img.shields.io/badge/Create-6.0%2B%20%26%20Aeronautics%20(Sable)-c6953b)
![Rust SIMD Core](https://img.shields.io/badge/Simulation-Rust%20SIMD%20%2B%20Zero--Copy%20JNI-00bcd4)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

*AC6-style missile salvos & layered interception · Trailmakers-inspired energy shields & EMP warfare · Modular particle accelerator & beam big cannons · Viscous fluid (honey/cryo/steam) energy & cooling · Reactors, exo-armor & blueprints — engineered for rock-solid multiplayer on moving physics airships.*

</div>

---

## Concept Art & Visual Direction

Project Neutron blends **Create's riveted brass, copper, and andesite engineering** with **resonant crystal optics, hexagonal shields, customizable kinetic guns, comically massive Leviathan super-cannons, and live shipboard ammunition logistics**:

<div align="center">
<img src="docs/assets/concept/concept-super-cannon.jpg" alt="Colossal Create: Aeronautics sky-dreadnought firing a comically long, ultra-thick Triple-Barrel Leviathan 800mm+ Super-Cannon with amber honey recoil cylinders, cyan accelerator coils, overhead brass shell-crane gantry, and volumetric Mach shockwave cones" width="100%" />
<em>Leviathan 800mm+ Ultra-Long Triple Super-Cannon · Honey Hydraulic Recoil Cylinders · Cyan Accelerator Coils · Overhead Brass Shell-Crane Gantry</em>
</div>

| Naval Multi-Barrel Turret & Caliber Lineup (2× · 3× · 4× · 5×) | Super-Dreadnought Multi-Caliber Naval Broadside |
| :---: | :---: |
| <img src="docs/assets/concept/concept-naval-turrets-sheet.jpg" alt="Progressive Minecraft Create naval big cannon turret lineup from Twin 2-barrel light caliber to Triple 3-barrel cruiser, Quad 4-barrel battleship, and Quintuple 5-barrel super-dreadnought with honey recoil dampers and ammo hoists" width="100%" /> | <img src="docs/assets/concept/banner-dreadnought-broadside.jpg" alt="Colossal flying Create: Aeronautics sky-dreadnought firing triple and multi-barrel naval broadside cannons of varied calibers and barrel lengths with cubic shockwave rings" width="100%" /> |
| *Twin (`2×`) · Triple (`3×`) · Quad (`4×`) · Quintuple (`5×`) Naval Barbettes · Honey Dampers & Ammo Hoists* | *Multi-Caliber & Multi-Length Naval Broadside · Superfiring Batteries · Secondary Flak & Ammo Elevators* |

| Kinetic Broadside Battle (Railguns, Rotary Guns & Ammo Rails) | On-The-Fly Shipboard Munitions Workshop & Rail Loaders |
| :---: | :---: |
| <img src="docs/assets/concept/banner-kinetic-battle.jpg" alt="Create: Aeronautics battleship firing twin-rail electromagnetic railgun and rotary multi-barrel autocannons fed by deck ammo rails" width="100%" /> | <img src="docs/assets/concept/concept-munitions-workshop.jpg" alt="Shipboard Create munitions press forging brass shells onto overhead brass loading rails and mechanical loader arms feeding gun-port turrets" width="100%" /> |
| *Twin-Rail Railgun · Multi-Barrel Rotary Autocannons · Deck Ammo Rails & Mechanical Loader Arms* | *Create Munitions Press · Carriable Ammo Crates · Overhead Brass Loading Rails → Turret Breeches* |

| Core Machines & Turret Systems | Crystal Reactor Bay & Holographic Blueprints |
| :---: | :---: |
| <img src="docs/assets/concept/concept-blocks-sheet.jpg" alt="Energy Shield Projector, Modular Particle Accelerator Cannon, Honey Viscous Turbine, and EMP Missile Turret" width="100%" /> | <img src="docs/assets/concept/concept-reactor-blueprint.jpg" alt="Resonant Crystal Neutron Reactor with Honey & Cryo Cooling beside a Holographic Airship Blueprint Projector" width="100%" /> |
| *Energy Shield Projector · Modular Particle Accelerator Cannon · Honey Viscous Turbine · EMP & Micro-Missile Turret* | *Multi-Block Resonant Crystal Reactor · Honey Thermal Buffers & Cryo Pipes · Holographic Airship Blueprints* |

---

## Vision & Connected Resource Loop

**Create SU / RPM + Simulated Fluids (Honey, Water, Cryo, Molten) → Resonant Crystal Energy (Neutron Flux) → Shields, Big Cannons, AC6 Missiles, Interception, Beams, Reactors & Exo-Gear**

- **Energy Shields & EMP Warfare** — Directional panels and bubble shield projectors anchored in ship-local space on moving Aeronautics airships and bases. Absorb ballistic, explosive, and beam hits with finite integrity and overload cooldowns; countered by **EMP launchers and EMP bombs** that overload shields (`3×` damage) and scramble unshielded contraption controls.
- **AC6-Style Missiles & Layered Interception** — Multi-lock ripple-fire salvos (VLS vertical loft, split carriers, curving plasma/energy missiles, EMP missiles) guided by G-limited **Proportional Navigation** so nimble craft can dodge while capital airships rely on **CIWS flak, Point-Defense crystal beams, counter-missiles (ABM), flares, chaff, and shields**.
- **Naval Multi-Barrel Big Cannons, Leviathan `800mm+` Super-Cannons & Live Ammo Logistics** — Multi-block naval barbettes (**Twin `2×`, Triple `3×`, Quad `4×`, Quintuple `5×`, Sextuple+ `6×+`** across **`100mm`–`800mm+` physical voxel bore tiers** up to comically long `24–48+`-block Leviathan super-cannons braced by brass truss gantries & shell cranes, with synchronized full-broadside or staggered ripple fire), twin-rail electromagnetic railguns, rotary multi-barrel autocannons, spinal/turret particle accelerators, and modular energy beam cannons where physical **barrel length, bore thickness, coil/lens count, capacitor charge, and liquid cooling jackets** (water/steam, cryo, honey recoil dampers) govern velocity, heat quench, and recoil impulses—supplied by **carriable ammo crates, shipboard on-the-fly munitions workshops, and automated brass ammo-loading rails** feeding breeches mid-flight.
- **Physical Liquid & Thermal Simulation** — Viscosity, pressure, heat capacity, boiling/condensing, and dynamic tank sloshing feeding live center-of-mass offsets into Sable rigid bodies. Drive high-torque **viscous turbines with honey**, cool reactors with water/cryo/molten moderators, and vent pressurized leaks on hull breaches.
- **Crystal Beams, Reactors, Gears, Exo-Armor & Blueprints** — Multi-bounce beams via lenses/mirrors/prisms across moving sub-levels, compact ship reactors to multi-block cores, magnetic couplings, crystal-weave boarding exosuits, and holographic Neutron Blueprints.
- **Two-Tier Diegetic ("Hands-On") Interaction (`D-016`)** — Zero flat 2D inventory walls: built natively on `SubLevelAdapter` with zero extra UI-mod dependency. **Tier 1** gives instant, no-camera-lock walk-up controls under fire (slam shells into breeches, crank honey/cryo valves, flip breakers); **Tier 2** smoothly glides the camera in ship-local space into tactile 3D workstations (Munitions Workbench, Reactor Console, Shield/Crystal Pedestal, Fleet Holo-Table, Sky-City Trade Board) with instant `Esc`/damage abort while crewmates watch every move live.
- **Sky-Empires Game Loop (Economy, Trade, Salvage, Factions, Cities, NPCs & Fleet Command)** — Mine crystal geodes & strip-salvage disabled Sable wrecks (with EMP intact-capture bonuses), trade physical Create cargo across dynamic supply/demand markets at floating **Sky-Cities & Stations** for **Neutron Credits**, run escort/bounty/siege **Missions**, hire shipboard **NPC Crews**, align with **Factions**, and command allied **AI Fleets** in formation from your Command Bridge ([full spec](docs/design/world-and-gameloop.md)).

---

## Architecture & Engineering Promises

```mermaid
flowchart LR
    MC["Minecraft 1.21.1 / NeoForge<br/>Create 6.0+ & Sable Sub-Levels"]
    ADAPT["SubLevelAdapter<br/>Ship-Local Anchoring & Recoil"]
    JNI["Zero-Copy Direct ByteBuffer JNI<br/>Versioned ABI · catch_unwind · NaN Guard"]
    RUST["Rust SIMD Core (neutron-sim)<br/>SoA Missiles · Shields/EMP · Fluids · Cannons · 1-Bit Voxel DDA"]
    NET["4-Tier Per-Player Bandwidth Budget<br/>P0 Critical → P3 Cosmetic Shedding"]

    MC <--> ADAPT
    ADAPT <-->|"1 batched call / tick"| JNI
    JNI <--> RUST
    ADAPT --> NET
```

| Pillar | Guarantee |
| :--- | :--- |
| **Native Rust SIMD Core (`sim/`)** | Fluid, thermal, missile, interception, cannon, beam, and shield solvers run in flat Struct-of-Arrays (SoA) Rust buffers—**zero JVM GC pauses** and **zero vanilla `Entity` objects for missile salvos**. Shipped as cross-platform native libraries (`linux`/`windows`/`macos`, `x86_64`/`aarch64`) bundled inside the mod JAR. |
| **Zero-Copy Batched JNI (`neutron-ffi`)** | Crosses Java ↔ Rust once per tick via reusable direct `ByteBuffer` slabs with a versioned ABI, wrapped in `std::panic::catch_unwind` + `NaN`/`Inf` guards so a solver fault never crashes a dedicated server. |
| **Native 1-Bit Voxel Cache** | Mirrors compact 1-bit `16×16×16` sub-chunk and Sable ship hull occupancy masks (512 bytes/section) into Rust for zero-callback 3D DDA collision across missiles, beams, blast occlusion, and fluid breaches. |
| **Create: Aeronautics / Sable Native** | Integrates cleanly with **Minecraft 1.21.1 + NeoForge + Create 6.0+ + Sable** via `SubLevelAdapter`—no competing rigid-body engine. Ship systems anchor in ship-local space so shields, turrets, and fluid levels never rubber-band behind moving craft. |
| **Multiplayer Stability & Verification Loop** | Deterministic CPU SIMD server authority (optional `wgpu` strictly non-authoritative), generational handles, P0–P3 bandwidth budgets, parallel `.rc`/`.log` gates (`just gates`), patch-ID fresh-agent reviews (`just verify-patch`), Rust battle soak (`just sim-soak`), and live JNI/netcode tests (`just mod-nettest`). |

---

## Real GPU Rendering: Blender Cycles (OptiX) & Rust `wgpu` Live Sim

In-game Minecraft rendering uses **Rust-packed GPU buffers → single-draw OpenGL/Flywheel instancing** (zero JVM allocations, full Z-buffer & Iris/Sodium shader compatibility), paired with two real GPU renderers (`D-015`):

| Blender 5.x Cycles OptiX — Real Minecraft JSON Models (`just render-blender`) | Rust `wgpu` Vulkan — Live `neutron-sim` 56-Missile AC6 Battle (`just render-sim`) |
| :---: | :---: |
| <img src="docs/assets/concept/render-blender-showcase.png" alt="Real Blender Cycles OptiX raytraced studio render of Project Neutron's actual Minecraft 1.21.1 JSON block models and 16x16 pixel textures" width="100%" /> | <img src="docs/assets/concept/render-wgpu-live-battle.png" alt="Real Rust wgpu Vulkan GPU render of a live neutron-sim battle with 56 Proportional-Navigation AC6 missiles, cyan and violet shield domes, and an exact-aim accelerator beam" width="100%" /> |
| *Headless Blender Cycles OptiX raytracing our actual `.json` models & 16×16 textures* | *Real-time `sim/neutron-render` (`wgpu`) visualizing live `neutron-sim` PN missile curves & shields* |

<div align="center">
<img src="docs/assets/concept/render-blender-kinetic-battle.png" alt="Real Blender 5.3 Cycles OptiX multi-voxel 3D sky-dreadnought battle render with Create brass cogwheels, twin-rail railgun, twin rotary Gatlings, AC6 missile arcs, translucent cyan energy shield, and volumetric explosion" width="100%" />
<em>Mathematically Exact-Aim Multi-Voxel Cycles OptiX Render — Every Barrel, Plasma Beam & Gatling Tracer Verified Clear & Aligned Along <code>normalize(target - muzzle)</code></em>
</div>

---

## In-Game Resources, Pixel Textures & 3D Blockbench Mockups

Generated and validated deterministically via `just assets-gen` / `just assets-check` ([`docs/design/assets-and-models.md`](docs/design/assets-and-models.md)):

| Procedural 16×16 Create-Palette Texture Atlas (8×) | Generated 3D Block Models & `.bbmodel` Geometry |
| :---: | :---: |
| <img src="docs/assets/concept/texture-atlas-preview.png" alt="16x16 Create-palette pixel textures for Project Neutron blocks and items" width="100%" /> | <img src="docs/assets/concept/models-3d-preview.png" alt="3D isometric preview of generated Minecraft JSON and Blockbench block models" width="100%" /> |

---

## Repository Layout

```text
sim/
  neutron-sim/          # Pure Rust SIMD simulation core (missiles, shields, fluids, cannons, voxel DDA, soak)
  neutron-ffi/          # Zero-copy batched ByteBuffer JNI cdylib with panic/NaN isolation
  neutron-render/       # Standalone Rust wgpu live battle/debug GPU viewer (D-015)
mod/                    # Minecraft 1.21.1 NeoForge + Create 6.0+ + Sable mod, resources & live JNI/netcode tests
assets-src/blockbench/  # Editable Blockbench 4.10 `.bbmodel` mockups for all custom 3D machines
docs/
  assets/concept/       # Concept art, hero banner, texture atlas & 3D model geometry previews
  design/               # Vision, technical architecture, and asset/model pipeline spec
  decisions/            # Sequential ADR log (D-001+) & auto-generated index
  agents/               # Agent workflow, coordinator loop, doc format, handoffs & enforcement matrix
  plans/                # Active milestone plans (with expiry dates)
.agents/skills/         # Loop & domain review skills (`neutron-loop`, sim, Sable compat, netcode)
scripts/                # `docs-check.py`, `gates.py`, `verify-loop.py`, `generate_assets.py`, `render_blender.py`, `lfs/` + tests
```

---

## Quick Start (Local-First)

Prerequisites: **Rust toolchain (`cargo`)**, **JDK 21**, **Python 3.11+**, and **[`just`](https://github.com/casey/just)** (optional Pillow for regenerating PNGs via `just assets-gen`).

```bash
# Run all verification gates in parallel (records immutable .rc + .log evidence)
just gates docs-check workflow-test assets-check sim-test sim-soak mod-build

# Or run the full local check sequentially
just check

# Regenerate 16x16 textures, 3D JSON models, Blockbench .bbmodel mockups & previews
just assets-gen

# Run Rust 500-missile x 2,000-tick battle soak & live Java <-> Rust JNI / netcode tests
just sim-soak
just mod-nettest
```

---

## Roadmap

- **M0 — Foundation, Assets & Verification Loop *(done)*:** Workflow & `docs-check`, parallel `just gates` + patch-ID review loop, Rust SIMD `neutron-sim` + `neutron-ffi` cdylib, live Java ↔ Rust `ByteBuffer` JNI round-trip, 4-tier network budgeter, `SubLevelAdapter`, concept art, procedural 16×16 textures, 3D JSON models & Blockbench `.bbmodel` mockups, and cross-platform CI.
- **M1 — Energy Core, Shields & EMP *(next)*:** Create 6.0+ & Sable dependency wiring, server tick integration, Resonant Crystal + Kinetic Flux Generator + Ship-Anchored Bubble/Panel Shields + EMP Launcher + `/neutron perf`.
- **M2 — AC6 Missiles, Interception & Modular Big Cannons:** Multi-lock ripple-fire salvos, Proportional Navigation, CIWS/PD beams/counter-missiles, countermeasures, modular particle accelerators, and recoil-coupled turrets/bombs.
- **M3 — Viscous Fluids, Beams & Reactors:** Honey viscous turbines, pressurized cooling loops, sloshing CoM integration, multi-bounce crystal beams, and modular reactors.
- **M4 — Exo-Armor, Gears & Blueprints:** Crystal-weave exosuits, high-torque magnetic couplings, and Neutron Blueprint holographic fabrication.
- **M5 — Sky-Empires World, Economy & Fleet Command:** Floating Sky-Cities & docking stations, Neutron Credits & regional trade markets, derelict salvage & mining contracts, NPC/player factions, hireable ship crews, and Rust-driven AI fleet command.

---

## Documentation & Decisions

- [Gameplay Vision & Systems](docs/design/vision.md)
- [Sky-Empires Game Loop, Economy & Fleet Command](docs/design/world-and-gameloop.md)
- [Technical Architecture](docs/design/architecture.md)
- [Assets, 3D Models & Visual Direction](docs/design/assets-and-models.md)
- [Testing Strategy](docs/testing-strategy.md)
- [Architectural Decisions Index](docs/decisions/index.md)
- [Docs Map](docs/README.md)

## License

[MIT](LICENSE)
