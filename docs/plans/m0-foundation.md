---
kind: plan
area: platform
status: current
last_verified: 2026-12-17
expires: 2027-03-01
---

# M0 & M1 Execution Plan

## Goal

Stand up Project Neutron's verified Rust + NeoForge foundation (M0) and deliver the first playable multiplayer vertical slice (M1: Resonant Crystal + Kinetic Generator + Ship-Anchored Energy Shield + EMP Launcher on Create: Aeronautics craft).

## Scope and non-goals

- **In scope (M0):** Workflow docs + `just docs-check`, Rust `neutron-sim` + `neutron-ffi` crates, live Java ↔ Rust `ByteBuffer` JNI round-trip, `SubLevelAdapter` & `NetworkBudgetManager` skeletons, soak & netcode unit tests, GitHub Actions CI.
- **In scope (M1):** Create 6.0+ & Sable dependency wiring, server tick integration calling `NativeSimBridge`, Energy Shield block + shader + EMP launcher, multiplayer late-join snapshot sync, and `/neutron perf` command.
- **Non-goals (deferred to M2–M4):** Full AC6 multi-lock HUD & split-missile VFX, multi-bounce optical beams, multi-block reactor meltdowns, exo-armor, and blueprints.

## Steps

| Step | Area | Done when |
|---|---|---|
| M0 Foundation & CI | `platform` | `just docs-check`, `just sim-test`, `just sim-soak`, `just sim-build`, and `just mod-build` are green locally and on GitHub Actions |
| M1.1 Create & Sable Maven wiring | `mod` | Create 6.0+ and `SableCompanion` compile against `SubLevelAdapter` with a passing GameTest on a moving sub-level |
| M1.2 Native binary staging | `sim` | Release workflow bundles `linux-x86_64`, `linux-aarch64`, `windows-x86_64`, and `macos-aarch64` libs under `META-INF/natives/` |
| M1.3 Energy Shield + EMP slice | `gameplay` | Bubble shield absorbs projectiles/drains flux, EMP overloads shield into cooldown, and both stay hull-locked on a flying Aeronautics ship in multiplayer |
| M1.4 Server diagnostics & chaos pass | `multiplayer` | `/neutron perf` reports Rust `us/tick` and per-player KB/s; `just mod-nettest` passes mid-combat rejoin and ship-disassembly cases |

## Exit criteria

M0 and M1 rows are complete, lasting architecture notes are folded into [architecture.md](../design/architecture.md), and this plan file is deleted.
