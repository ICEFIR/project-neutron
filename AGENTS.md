# Project Neutron — Agent Guide

Binding for every agent working in this repository; linked docs hold the detail.
Decisions: [docs/decisions](docs/decisions/index.md). Doc format: [docs-format](docs/agents/docs-format.md).

## Read first

1. [docs/agents/worker.md](docs/agents/worker.md): how every agent works here.
2. [docs/design/vision.md](docs/design/vision.md): gameplay pillars, systems, and fluid/energy loops.
3. [docs/design/architecture.md](docs/design/architecture.md): Rust SIMD simulation, JNI/FFI boundary, Sable/Create Aeronautics integration, and asset pipeline.

## Never

- **No competing rigid-body engines.** Never add Valkyrien Skies or a custom rigid-body world grid; Project Neutron integrates with Create: Aeronautics via Sable (`SableCompanion` + `Create: Simulated` API) · D-001.
- **No JVM hot-loop simulation or vanilla missile entities.** Never put fluid, thermal, missile/interception, beam-raycast, ballistic, or shield-field solvers on the JVM heap, and never spawn vanilla Minecraft `Entity` objects for AC6 missile salvos; all high-frequency simulation lives in Rust SoA buffers (`neutron-sim`) with zero per-tick JNI allocations · D-002, D-007.
- **No panics across FFI.** Every `neutron-ffi` entry point must wrap in `catch_unwind` and sanitize `NaN`/`Inf` outputs so a solver bug never crashes the JVM server · D-008.
- **No non-deterministic server state.** Never depend on client GPU compute for authoritative simulation; CPU SIMD in Rust is the server authority, and GPU compute (`wgpu`) is strictly an optional accelerator/client visual path · D-003.
- **No raw world coordinates across sub-levels.** Never call raw `Level#getBlockState` or world-space raycasts in gameplay code without going through the Sable sub-level adapter so contraptions and flying craft behave identically to terrain · D-001.
- **No shims before release.** Never leave parallel old/new code paths, stopgaps, or "delete later" compatibility layers; delete what a change replaces in the same commit.
- **No per-tool rule copies.** Never create root `CLAUDE.md` or `GEMINI.md`; every tool reads this file.
- **Scratch and safety.** Put scratch, handoffs, and review records under `.agent-tmp/` (never `/tmp`). Stop only processes you started, by exact PID. Never force-reset or discard someone else's work.

## Core invariants

- **Server authority & multiplayer stability first.** Every shield hit, EMP disruption, missile/interception outcome, fluid/reactor tick, beam hit, and recoil impulse is decided on the server with ship-local anchoring, generational handles, and prioritized per-player bandwidth budgets · D-004, D-008.
- **Local-first builds (farm-ready).** Run all builds and tests locally through `just` recipes; never hardcode host-specific paths so dev-farm offload can attach later without changing workflows · D-009.
- **Zero-copy batched FFI.** Cross the Java ↔ Rust boundary once per tick per world/sim step via reusable direct `ByteBuffer` slabs—never per-block or per-particle JNI calls · D-002.
- **Cross-platform native parity.** Every native library change must build cleanly for `linux-x86_64`, `linux-aarch64`, `windows-x86_64`, and `macos-aarch64` (and `macos-x86_64` while supported) · D-002.
- **Cheapest tests first.** Put math, fluid, thermal, shield, EMP, and wire-format tests in Rust (`cargo test`), world/block/contraption sync in NeoForge GameTests, and shader/visual checks in live client runs.
- **Enforce recurring rules in code.** When a bug pattern repeats, turn the rule into an automated test or lint and add it to [enforcement.md](docs/agents/enforcement.md).

## Commands

| Task | Command |
|---|---|
| Validate docs, assets & workflow tooling | `just docs-check` / `just assets-check` / `just workflow-test` |
| Generate 16×16 textures, 3D models & `.bbmodel` | `just assets-gen` |
| Run parallel verification gates (`.rc` + `.log`) | `just gates docs-check workflow-test assets-check sim-test sim-soak mod-build` |
| Patch-ID & pre-push review verification | `just review-id` / `just verify-patch` |
| Rust sim unit, SIMD & soak tests | `just sim-test` / `just sim-soak` |
| Build native library for host | `just sim-build` |
| Java/NeoForge build, FFI/netcode tests & GameTests | `just mod-build` / `just mod-nettest` / `just mod-gametest` |
| Full local verification gate | `just check` |
| Launch dev client / server | `just run-client` / `just run-server` |

## Where details live

| Task touches | Read first |
|---|---|
| Gameplay ideas, crystals, shields, fluids, weapons | [vision.md](docs/design/vision.md), [world-and-gameloop.md](docs/design/world-and-gameloop.md) |
| Rust SIMD/GPU sim, JNI FFI, Sable, multiplayer, assets | [architecture.md](docs/design/architecture.md), [assets-and-models.md](docs/design/assets-and-models.md) |
| Agent process, loop, reviews, handoffs | [worker.md](docs/agents/worker.md), [coordinator.md](docs/agents/coordinator.md), [handoff.md](docs/agents/handoff.md) |
| Testing layers & verification loop | [testing-strategy.md](docs/testing-strategy.md) |
| Doc rules, size caps, frontmatter | [docs-format.md](docs/agents/docs-format.md), [enforcement.md](docs/agents/enforcement.md) |
| Architectural & design decisions | [docs/decisions/index.md](docs/decisions/index.md) |
| Active milestone plan | [m0-foundation.md](docs/plans/m0-foundation.md) |
| Concept art to 3D, detailed render comparisons and mechanical plausibility | [concept-art-to-3d](.agents/skills/concept-art-to-3d/SKILL.md) and [component comparison](docs/design/ship-comparison.md) |
| Domain & loop skills | `.agents/skills/neutron-loop`, `neutron-sim-review`, `neutron-sable-compat`, `neutron-netcode-review` |
