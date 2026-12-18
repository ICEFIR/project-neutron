---
kind: plan
area: platform
status: current
last_verified: 2026-12-18
expires: 2027-03-01
---

# M0 & M1 Execution Plan

## Goal

Stand up Project Neutron's verified Rust + NeoForge foundation (M0) and deliver the first playable multiplayer vertical slice (M1: Resonant Crystal + Kinetic Generator + Ship-Anchored Energy Shield + EMP Launcher on Create: Aeronautics craft).

## Scope and non-goals

- **In scope (M0 — complete):** Workflow docs + `just docs-check`, parallel `just gates` + `just verify-patch`, Rust `neutron-sim` + `neutron-ffi` crates, live Java ↔ Rust `ByteBuffer` JNI round-trip, `SubLevelAdapter` & `NetworkBudgetManager` skeletons, concept renders + procedural 16×16 textures + 3D models + Blockbench `.bbmodel` mockups, soak & netcode unit tests, GitHub Actions CI.
- **In scope (M1):** Create 6.0+ & Sable dependency wiring, server tick integration calling `NativeSimBridge`, Energy Shield block + shader + EMP launcher with Tier-1 diegetic crystal socket & frequency dial (`D-016`), multiplayer late-join snapshot sync, and `/neutron perf` command.
- **Non-goals (deferred to M2–M4):** Full AC6 multi-lock HUD & split-missile VFX, customizable kinetic guns (modular railguns, rotary multi-barrel autocannons, carriable ammo crates, on-the-fly munitions workshops, and brass ammo-loading rails), Tier-2 Sable-anchored 3D focus stations (Munitions Workbench, Reactor Console, Fleet Holo-Table, Trade Board · `D-016`), multi-bounce optical beams, multi-block reactor meltdowns, exo-armor, and blueprints.

The [cannon assembly prototype](cannon-assembly.md) belongs to the deferred weapons work. It adds no M1 requirements.

## Steps

| Step | Area | Done when |
|---|---|---|
| M1.1 Create & Sable Maven wiring | `mod` | Create 6.0+ and `SableCompanion` compile against `SubLevelAdapter` with a passing GameTest on a moving sub-level |
| M1.2 Native binary staging | `sim` | Release workflow bundles `linux-x86_64`, `linux-aarch64`, `windows-x86_64`, and `macos-aarch64` libs under `META-INF/natives/` |
| M1.3 Energy Shield + EMP slice | `gameplay` | Bubble shield absorbs projectiles/drains flux, EMP overloads shield into cooldown, and both stay hull-locked on a flying Aeronautics ship in multiplayer |
| M1.4 Server diagnostics & chaos pass | `multiplayer` | `/neutron perf` reports Rust `us/tick` and per-player KB/s; `just mod-nettest` passes mid-combat rejoin and ship-disassembly cases |

## Exit criteria

M0 and M1 rows are complete, lasting architecture notes are folded into [architecture.md](../design/architecture.md), and this plan file is deleted.
