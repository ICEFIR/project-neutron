---
kind: design
area: sim
status: draft
last_verified: 2026-12-18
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
6. **Macro ↔ Micro Living-World, Empire, Economy & AI Fleet Core (`politics.rs`, `economy.rs`, `world_graph.rs`, `contracts.rs`, `fleet.rs`):**
   - **Thick Rust Brain, Thin Java Shell (`D-002`, `D-014`):** Offload virtually all empire, geopolitical, economic, contract, and AI fleet/crew logic into flat deterministic Rust SoA structures inside `neutron-sim` (`< 0.2 ms/tick`, zero JVM GC churn). Java/NeoForge stays a thin I/O, block, Sable-control, and rendering shell.
   - **Macro Off-Screen Layer (Zero Loaded Chunks Required):** Continuously ticks all three Great Empires, 12 internal power blocs, minor factions, inter-bloc hostility & per-player reputation matrices (`politics.rs`), regional city/outpost supply-and-demand pricing, Credit ledgers & salvage valuation (`economy.rs`), off-screen trade convoys, patrols & border skirmishes along 3D corridor graphs (`world_graph.rs`), and state-driven dynamic contract/quest generation (`contracts.rs`) even when no player is nearby.
   - **Seamless Macro ↔ Micro Bubble Hydration (`fleet.rs`):** When a player enters simulation range of an off-screen convoy, patrol, or siege, Rust emits a `HydrateFleetActor` delta over the single per-tick batched direct `ByteBuffer` slab so Java materializes the Sable contraption + NPC visual entities while Rust continues driving formation steering, broadside angle solving, turret lead, missile lock, CIWS threat assignment, and crew task scheduling. When players depart, Java despawns heavy entities and Rust folds surviving hull/cargo/crew state back into lightweight Macro sim.
   - **Atomic Snapshot Persistence & 100-Hour Soak Verification:** On Minecraft world save, Java pulls a single versioned binary world-sim snapshot from Rust into Minecraft `SavedData`. Pure-Rust `just sim-soak` runs multi-hundred-hour accelerated economy, convoy, and war-front soak tests in seconds to catch Credit inflation, city starvation, or AI deadlocks without booting Minecraft.

7. **Partial Failure, Subsystem Connectivity & Animated Blueprint Drydock Repair (`ship_graph.rs`):**
   - **Why Rust Owns Live Damage (Coalesced Create Bridge):** Vanilla Create `KineticNetwork` rebuilds and Java fluid pipe ticks are too heavy to run synchronously per shell impact across multiplayer fleets. Instead, Java uploads each ship's compact **Subsystem Topology Graph** (~50–200 nodes: reactors, honey/cryo tanks, kinetic generators, shield projectors, turrets, ammo rails, thrusters, isolation valves) into Rust on assembly/repair.
   - **Microsecond Partial Disconnects:** Localized hits run zero-allocation `O(V + E)` connectivity checks in Rust (`< 5 us`), immediately degrading only affected branches—severed coolant pipes overheat downstream turrets while venting steam/honey and shifting Sable mass; snapped ammo rails halt automated feed (forcing hands-on `D-016` crate hauling); cut conduits drop one flank's hex-shield; snapped shafts throttle turret slew while Java coalesces actual Create block-entity updates at a bounded 4–5 Hz window.
   - **Tiered Structural Failure & Derelict State:** Ships transition cleanly from localized walkable breaches → **Disabled Sable Derelict** (one intact listing physics body ready for Exo-Armor boarding) → optional server-capped breakup into at most 2–3 large pre-clustered sections (never hundreds of loose falling blocks).
   - **Animated Blueprint Drydock Repair & Rust-Packed VFX (`D-015`):** Drydock repair sessions deterministically order restoration (spine → tanks/reactors → pipes/conduits/shafts → armor → turrets), throttling block placement (`8–16` blocks/tick) while streaming compact GPU VFX instances (`WeldingArc`, `BlueprintScanWave`, `BlockMaterialize`, `SteamVent`, `HoneyLeak`, `EmpSpark`, `BarrelThermalGlow`) styled per empire (*Dwarven molten forge arcs*, *40K Human gantry cranes & arc-welders*, *High Elven cyan crystal-weaving ribbons*).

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

- **Interpolation + Selective Prediction + Bounded Server Lag Comp (No Full-World Rollback):**
  - *Client Interpolation (`ClientTrajectoryInterpolator`):* 20 Hz server ticks and 2–5 Hz quantized `P2` drift corrections interpolate smoothly at 60–240 FPS with exponential drift decay (`120 ms` time constant) and generational handle stale-packet rejection · D-007, D-008.
  - *Selective Client Prediction (`PredictionReconciler`):* Instant local feedback for `D-016` walk-up controls (valves, levers, breech lock, recoil, lead reticle) reconciled cleanly on server rejection without predicting authoritative combat outcomes · D-004.
  - *Bounded Server-Side Lag Compensation (`PoseHistoryRing`, `lag_comp.rs`):* Zero-GC 16-tick ship pose ring buffer evaluates hitscan beams, railguns, and cannons against what a `100–200 ms` gunner aimed at (**hard-capped at `200 ms` / 4 ticks** against lag-switchers) and applies hits immediately in present-tick ship-local coordinates—avoiding full-world rollback jitter on moving Create/Sable airships.
- **Ship-local anchoring:** Shields, turrets, fluid vessels, and missile launch origins anchor to Sable sub-level local coordinates + sub-level ID so ship systems never visually trail behind moving craft under latency · D-008.
- **Prioritized per-player bandwidth budgets:** NeoForge `CustomPacketPayload` sync uses a 4-tier per-tick byte budget so massive AC6 salvos never trigger Netty overflows or client disconnects:
  - **P0 (Immediate reliable):** Shield breaks, EMP triggers, interceptions, detonations, meltdowns.
  - **P1 (Reliable):** Compact salvo spawn descriptors (one packet spawns an entire staggered salvo via deterministic seed/params), lock-on updates, fluid breaches.
  - **P2 (Coalesced 2–5 Hz):** Quantized drift corrections for live missiles.
  - **P3 (Best-effort, shed first):** Cosmetic fluid sloshing ripples and distant VFX.
- **Generational handles & clean lifecycle:** Every Rust sim slot uses `(index, generation)` handles to reject stale packets. Players joining or changing dimensions receive a compact `NeutronBattleSnapshotPayload` of active shields and drydocks; chunk unloads, disconnects, block removals, and Sable ship disassembly deterministically free Rust/Java state · D-008.
- **FFI crash isolation & tick watchdog:** Every `neutron-ffi` entry wraps in `std::panic::catch_unwind` with `NaN`/`Inf` output guards so a solver fault quarantines cleanly instead of crashing the JVM server. Configurable per-craft/chunk/world caps and tick-budget shedding protect server TPS · D-008.

### Automated Multiplayer Stability Tooling
- **Rust battle soak (`just sim-soak`):** Headless multi-ship stress test (hundreds of AC6 missiles, CIWS, PD beams, shields, EMP, breaching fluid reactors) asserting p99 step budget, zero heap growth after warmup, zero `NaN`/`Inf`, and deterministic replay hashes.
- **Netcode chaos harness (`just mod-nettest`):** Headless multi-client suite injecting packet loss, jitter, mid-salvo join/rejoin, chunk unloads, and Sable ship disassembly to prove zero ghost state and bounded per-player KB/s.
- **In-game server diagnostics:** `/neutron perf`, `/neutron status`, and `/neutron stress` for live Rust `us/tick`, slot counts, per-player bandwidth, and synthetic staging stress runs.

## Build & Verification Environment

- **Local-first execution:** All `just` build, test, and soak recipes run locally by default (`cargo`, ModDevGradle with JDK 21 toolchain) · D-009.
- **Future dev-farm readiness:** Keep build/test commands encapsulated behind `just` recipes with no host-specific paths so remote dev-farm offload can plug in cleanly once farm capacity is available · D-009.
- **Selective Git LFS & Private Infrastructure (`scripts/lfs/`, D-017):** Pulumi IaC (Cloudflare R2 bucket, public-read/auth-write Git LFS Worker, and future staging servers) lives in a separate private repository (`project-neutron-infra`). The public repo's `.gitattributes` routes only heavy 3D/cinema/audio authoring binaries (`.blend`, `.fbx`, `.glb`, `.mp4`, `.exr`, `.hdr`, `.wav`, `.psd`) to standard `git-lfs` via `.lfsconfig` (anonymous public downloads at \$0 egress; upload auth populated via `just lfs-credentials` into mode-`0600` `~/.netrc`), while `README.md` stills, tiny 16×16 mod textures, and JSON `.bbmodel` files stay in plain Git.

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
7. **Rust-Driven Spatial Audio (`EVT_AUDIO_EMIT`, [sound-and-audio.md](sound-and-audio.md)):**
   - `neutron-sim` (`audio.rs`) emits zero-GC, priority-budgeted (`P0–P3`) and spatially coalesced `EVT_AUDIO_EMIT` cues anchored in Sable ship-local space with packed gain, pitch, occlusion muffle, and speed-of-sound delay—preventing OpenAL voice starvation during AC6 salvos and broadsides. Offline DSP synthesis (`scripts/generate_audio.py`, `just audio-gen`) generates deterministic mono/stereo `.ogg` assets and `sounds.json`.

## Invariants

- `neutron-sim` compiles and passes `cargo test` with zero JVM or Minecraft dependencies.
- FFI buffer structs share a single versioned binary layout tested by automated Rust + Java round-trip tests.
- Headless server mode runs with zero GPU requirements.
