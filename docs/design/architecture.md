---
kind: design
area: sim
status: draft
last_verified: 2026-12-17
---

# Project Neutron — Technical Architecture

## Summary

Project Neutron pairs a **Minecraft 1.21.1 NeoForge + Create 6.0+ + Sable (Create: Aeronautics)** mod layer (`mod/`) with a **native Rust SIMD simulation engine** (`sim/`) shipped as bundled cross-platform binaries inside the mod JAR. The Rust engine eliminates JVM GC pauses on fluid, thermal, beam, shield, and ballistic workloads while keeping deterministic server-authoritative multiplayer.

## Target Stack

- **Minecraft / Loader:** Minecraft 1.21.1, NeoForge (ModDevGradle), Java 21 toolchain.
- **Create & Physics Ecosystem:** Create 6.0+, **Sable** (`ryanhcode/sable`, Rapier-backed sub-levels), **Sable Companion** (`ryanhcode/sable-companion`), and **Create: Simulated / Create: Aeronautics** (`Creators-of-Aeronautics/Simulated-Project`) · D-001.
- **Simulation Core:** Rust (`sim/neutron-sim`, `sim/neutron-ffi`) compiled as a `cdylib` and loaded via JNI with zero-copy batched direct `ByteBuffer` slabs · D-002.

## Native Rust Simulation Engine (`sim/`)

### Why Rust + SIMD (and How GPU Fits)
- **Zero JVM GC pressure:** Fluid cells, thermal nodes, shield impact ripples, EMP propagation fields, and sub-stepped ballistic/beam raycasts run in flat **Struct-of-Arrays (SoA)** buffers in Rust.
- **CPU SIMD as Server Authority:** Hot loops use explicit SIMD (`wide` / `glam` / target-feature vectorization) with deterministic fixed-timestep stepping so dedicated headless servers (which rarely have GPUs) stay fast, reproducible, and desync-free · D-003.
- **Optional GPU Acceleration (`wgpu`):** Structured behind a compute backend trait (`SimBackend`). CPU SIMD is always the default authoritative path; `wgpu` compute shaders can accelerate opt-in dense fluid/particle grids on GPU-equipped hosts and power client-side visual fluid splashes, shield hex-ripple shaders, and beam volumetrics · D-003.

### Simulation Modules (`neutron-sim`)
1. **Fluid & Thermal Solver:**
   - **Pipe/Vessel Network Solver:** Pressure, viscosity (honey vs water vs cryo vs steam), flow rate, head pressure, heat transport, and phase change (liquid ↔ gas).
   - **Vessel Sloshing & Local Grid Solver:** Compact 3D/2.5D cell grids for reactor coolant channels and open/sloshing tanks, exporting live center-of-mass offsets and impulse vectors back to Sable rigid bodies · D-005.
2. **Energy Shield & EMP Solver:**
   - Analytical & mesh-bounded shield volumes (spheres, ellipsoids, oriented panels) in local sub-level coordinates, ray-shield intersection, integrity drain, overload/cooldown state machines, and EMP disruption radius/falloff.
3. **AC6 Missiles, Ballistics, Interception & Beam Raycasting:**
   - All active missiles, split sub-munitions, flak shells, counter-missiles, flares, and chaff live in Rust SoA slots (**never** vanilla Minecraft `Entity` objects) · D-007.
   - Multi-phase guidance (cold-launch ejection, lofting/splitting, G-limited Proportional Navigation), seeker-cone decoy/EMP logic, coordinated multi-turret CIWS/PD threat assignment by Time-to-Impact (TTI), continuous sub-stepped ballistic integration, recoil impulses, and multi-bounce optical beam routing across world + sub-level transforms.
4. **Mirrored Voxel Occupancy Cache (Shared Native Collision):**
   - Java streams compact dirty `16×16×16` sub-chunk occupancy bitmasks (~512 bytes/section) and Sable ship hull bitmasks into Rust on load/change · D-007.
   - Rust runs native SIMD DDA ray/swept-sphere collision against terrain and rotated ship hulls with **zero per-projectile JNI callbacks**, shared across missiles, beams, explosion occlusion, and fluid hull breaches.
5. **Modular Big Cannons, Naval Multi-Barrel Turrets, Kinetic Weapons & Reactor/Flux Solver:**
   - Models multi-block modular cannons & customizable kinetic guns across **caliber tiers & physical voxel bore cross-sections** (`100mm` `<1×1` Light → `203mm` `1×1` Cruiser → `380mm` `2×2` Battleship → `460mm` `3×3` Dreadnought → `800mm+` `3×3`+ ultra-long `24–48+`-block **Leviathan Super-Cannons**, packed tightly without inter-barrel spacer blocks), **barrel counts** (Single, Twin `2×`, Triple `3×`, Quad `4×`, Quintuple `5×`, Sextuple+ `6×+`, and `1..8` rotary clusters), and **barrel lengths** (short howitzers to comically long rifled, railgun, particle-accelerator, and energy-beam barrels) · D-010, D-012, D-013.
   - Supports **Synchronized Full-Broadside** vs **Staggered Ripple-Fire** salvos, length-and-caliber-scaled muzzle velocity & penetration, per-barrel thermal distribution, custom shell modifiers (AP, HE, Flak, EMP, Crystal Sabot, Honey Incendiary), summed recoil impulse & torque vectors (fed back to Sable), and coupled convective cooling against `FluidVessel` loops.
   - **Zero-Entity Rail Logistics:** Brass ammo-loading rails, heavy barbette hoists, and shipboard munitions workshops route caliber-matched shells along sub-level-anchored graph splines (never spawning vanilla item entities on moving ships); clients render traveling shells, recoiling naval barrels, and spinning rotary clusters via Flywheel instancing.
   - Coupled neutron-flux / temperature / coolant-heat-exchange ODE steps for reactors with stability/meltdown thresholds.
6. **Economy, Faction & AI Fleet Command Core (`economy.rs`, `fleet.rs`):**
   - Deterministic supply-and-demand regional market pricing, EMP-aware derelict salvage valuation, faction reputation & hostility tracking, and multi-ship AI fleet steering / formation / target-priority orders run in Rust (`neutron-sim`) so large multiplayer empires with dozens of NPC escorts and trade convoys add negligible JVM overhead · D-014.

### Zero-Copy Batched JNI Boundary (`neutron-ffi`)
- Never call JNI per block, per fluid cell, or per projectile.
- Each simulation tick (20 Hz fixed, with internal Rust sub-steps as needed):
  1. Java writes dirty inputs (craft poses from Sable, new shots, valve/pump RPM changes, shield power budgets) into a pre-allocated direct `ByteBuffer`.
  2. One JNI call: `stepWorld(worldHandle, inputBuf, inputLen, outputBuf, outputCap)`.
  3. Rust steps all solvers in parallel (Rayon / SIMD) and writes compact binary delta events (shield hits, recoil impulses, fluid mass shifts, reactor telemetry, beam endpoints, EMP triggers) into `outputBuf`.
  4. Java applies deltas to NeoForge/Sable entities and broadcasts chunk/sub-level-scoped network packets.

### Cross-Platform Native Binary Packaging (Rapier / Sable Model)
- Mirror Sable's native distribution pattern: bundle compiled libraries inside the mod JAR under `META-INF/natives/<os>-<arch>/`:
  - `linux-x86_64/libneutron_ffi.so`
  - `linux-aarch64/libneutron_ffi.so`
  - `windows-x86_64/neutron_ffi.dll`
  - `macos-aarch64/libneutron_ffi.dylib`
  - `macos-x86_64/libneutron_ffi.dylib`
- On mod startup, a tiny loader verifies OS/arch, extracts the matching library into a content-hashed cache directory, and calls `System.load(...)`.
- CI builds all targets via a GitHub Actions matrix (or `cargo-zigbuild` for Linux cross-builds) and packages a single universal JAR.

## Create: Aeronautics / Sable Integration

- All spatial queries, beam rays, shield volumes, and fluid-tank mass offsets pass through a thin **Sub-Level Adapter** backed by `SableCompanion`.
- Weapons, shields, and fluid tanks mounted on a Sable ship transform seamlessly between ship-local space and world space; recoil, explosions, and liquid sloshing apply forces/torques back to the Sable rigid body · D-001.

### Sable-Native Diegetic Interaction Layer (`D-016`)
- Built directly inside `mod/` on top of `SubLevelAdapter` with **zero external UI-scene mod dependency** (keeping the required runtime stack strictly NeoForge + Create + Sable):
  - **Data-driven 3D interactive sub-parts:** Workstations and combat blocks declare ship-local sub-part hitboxes (levers, rotary dials, crystal sockets, fluid pour targets, ammo slots) and Blockbench/Flywheel animation transforms in JSON so new stations stay declarative and hot-reloadable.
  - **Tier 1 (Walk-Up Combat Controls):** Raycasts resolve in sub-level local coordinates via `SubLevelAdapter` with zero camera lock, enabling instant first-person shell loading, valve cranking, and breaker toggling under fire on pitching craft.
  - **Tier 2 (Sub-Level Focus Stations):** Camera glide poses and pointer raycasts are computed continuously in the host block's ship-local frame (tracking Sable pitch/roll/translation cleanly) with instant `Esc`, movement, or incoming-damage auto-abort.
  - **Server-authoritative multiplayer sync:** Client manipulation sends compact `CustomPacketPayload` intents (validated by server reach, sub-level ownership, and inventory/slot checks); accepted actions update simulation/block state and broadcast lightweight part-pose deltas so crewmates watch every lever pull, crystal insertion, and shell press live.

## Multiplayer Stability & Networking Architecture

- **Server-authoritative with client Rust prediction:** Rust sim runs authoritatively on the server; clients run the same bundled native library for smooth local missile/beam interpolation and VFX, smoothly reconciling when server drift exceeds threshold (e.g. >0.25 blocks) · D-004, D-008.
- **Ship-local anchoring:** Shields, turrets, fluid vessels, and missile launch origins anchor to Sable sub-level local coordinates + sub-level ID so ship systems never visually trail behind moving craft under latency · D-008.
- **Prioritized per-player bandwidth budgets:** NeoForge `CustomPacketPayload` sync uses a 4-tier per-tick byte budget so massive AC6 salvos never trigger Netty overflows or client disconnects:
  - **P0 (Immediate reliable):** Shield breaks, EMP triggers, interceptions, detonations, meltdowns.
  - **P1 (Reliable):** Compact salvo spawn descriptors (one packet spawns an entire staggered salvo via deterministic seed/params), lock-on updates, fluid breaches.
  - **P2 (Coalesced 2–5 Hz):** Quantized drift corrections for live missiles.
  - **P3 (Best-effort, shed first):** Cosmetic fluid sloshing ripples and distant VFX.
- **Generational handles & clean lifecycle:** Every Rust sim slot uses `(index, generation)` handles to reject stale packets. Players joining or entering range receive a compact active-battle snapshot; chunk unloads, disconnects, and Sable ship disassembly deterministically free Rust handles · D-008.
- **FFI crash isolation & tick watchdog:** Every `neutron-ffi` entry wraps in `std::panic::catch_unwind` with `NaN`/`Inf` output guards so a solver fault quarantines cleanly instead of crashing the JVM server. Configurable per-craft/chunk/world caps and tick-budget shedding protect server TPS · D-008.

### Automated Multiplayer Stability Tooling
- **Rust battle soak (`just sim-soak`):** Headless multi-ship stress test (hundreds of AC6 missiles, CIWS, PD beams, shields, EMP, breaching fluid reactors) asserting p99 step budget, zero heap growth after warmup, zero `NaN`/`Inf`, and deterministic replay hashes.
- **Netcode chaos harness (`just mod-nettest`):** Headless multi-client suite injecting packet loss, jitter, mid-salvo join/rejoin, chunk unloads, and Sable ship disassembly to prove zero ghost state and bounded per-player KB/s.
- **In-game server diagnostics:** `/neutron perf`, `/neutron status`, and `/neutron stress` for live Rust `us/tick`, slot counts, per-player bandwidth, and synthetic staging stress runs.

## Build & Verification Environment

- **Local-first execution:** All `just` build, test, and soak recipes run locally by default (`cargo`, ModDevGradle with JDK 21 toolchain) · D-009.
- **Future dev-farm readiness:** Keep build/test commands encapsulated behind `just` recipes with no host-specific paths so remote dev-farm offload can plug in cleanly once farm capacity is available · D-009.
- **Selective Git LFS & Private Infrastructure (`scripts/lfs/`, D-017):** Pulumi IaC (Backblaze B2 bucket, scoped dev keys, and future staging servers) lives in a separate private repository (`project-neutron-infra`). The public repo's `.gitattributes` routes only heavy 3D/cinema/audio authoring binaries (`.blend`, `.fbx`, `.glb`, `.mp4`, `.exr`, `.hdr`, `.wav`, `.psd`) to B2 via `scripts/lfs/lfs-s3-b2` (with local `scripts/lfs/b2.env` gitignored and populated via `just lfs-credentials` / `just lfs-setup`), while public `README.md` stills, tiny 16×16 mod textures, and JSON `.bbmodel` files stay in plain Git so public clones and CI stay credential-free.

## 2D & 3D Asset Generation Pipeline

Minecraft + Create assets have strict visual conventions (16x/32x pixel-art textures, brass/andesite/copper/crystal palette, Blockbench cube-based models with Flywheel partials for spinning parts) · D-006:

1. **3D Models (Primary — Blockbench + Programmatic JSON):**
   - Author blocks, turrets, shield projectors, gears, and Flywheel rotating partials in **Blockbench** (`.bbmodel` → Minecraft JSON / OBJ) using **Blockbench MCP** (`sosadly/blockbench-mcp`) for AI-assisted modeling + live viewport screenshot inspection.
   - Generate parametric/repetitive parts (gears, lenses, crystal clusters, pipes) via deterministic scripts emitting clean Minecraft JSON models and blockstates.
   - Optional AI text-to-3D concept/mesh generators (e.g., Tripo 3D / Meshy) can produce high-detail references or voxelized meshes for organic crystals or exo-armor silhouettes before final Blockbench cleanup.
2. **2D Textures & Pixel Art:**
   - Use concept generation (built-in `image-generator`) followed by a deterministic Python/Pillow post-processing script: palette quantization to Create's material ramps (brass, zinc, andesite, honey amber, neutron cyan/violet), nearest-neighbor downscaling to 16×16 / 32×32, seamless tiling verification, and emissive/glow mask generation.
3. **Three-Tier Real Rendering Architecture (D-015):**
   - **In-Game Minecraft (Rust-Packed GPU Buffers → Single-Draw OpenGL / Flywheel):** Avoid brittle Vulkan↔OpenGL cross-API compositing. Instead, `neutron-sim` packs GPU-ready flat binary arrays (`MissileInstance`, pre-triangulated AC6 ribbon vertices, crystal beam quads, shield impact uniforms, brass rail shells) directly into a reusable direct `ByteBuffer` so Java issues **1 instanced draw call per layer** (<0.1 ms, zero JVM GC, native Z-buffer occlusion, full Iris/Sodium/Flywheel shader compatibility).
   - **Standalone Live Sim & Debug Renderer (`sim/neutron-render`, Rust `wgpu`):** Renders live `neutron-sim` battles (AC6 missile trails, shields, broadsides, fleet formations) directly on the host GPU via `wgpu` without launching Minecraft, supporting instant headless PNG/MP4 visual debugging (`just render-sim`).
   - **Hero Stills & Cinematics (Headless Blender Cycles OptiX, `scripts/render_blender.py`):** Imports our real Minecraft JSON models & nearest-neighbor 16×16 textures with exact mathematical 3D aim vectors (`aim_dir = normalize(target - muzzle)`) and raytraces studio block showcases & battle cinematics (`just render-blender`).

## Invariants

- `neutron-sim` compiles and passes `cargo test` with zero JVM or Minecraft dependencies.
- FFI buffer structs share a single versioned binary layout tested by automated Rust + Java round-trip tests.
- Headless server mode runs with zero GPU requirements.
