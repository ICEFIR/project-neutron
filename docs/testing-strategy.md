---
kind: rule
area: platform
last_verified: 2026-12-18
---

# Testing strategy

Binding for every change in Project Neutron (adapted from `platinumlogic`, D-011). Every test belongs in the cheapest layer that can catch the bug, runs deterministically without wall-clock flakiness, and produces auditable `.rc` + `.log` evidence via `just gates`.

## The layers, cheapest first

| Layer | Command | Typical time | Proves |
|---|---|---|---|
| 0. Docs & workflow | `just docs-check`, `just workflow-test` | <1s | Doc caps, frontmatter, links, decision IDs, gates/review tooling |
| 1. Rust sim & FFI unit | `just sim-test` | <1s | Missile PN guidance, shield/EMP math, viscous fluid/thermal solver, modular cannon scaling, 1-bit voxel DDA, ABI encoding, FFI panic/NaN isolation |
| 2. Rust battle & balance soak | `just sim-soak`, `just sim-arena`, `just sim-econ-soak` | <3s | 500+ AC6 missiles & deterministic hash (`sim-soak`); cost-normalized doctrine win-rate/TTK/EMP-triangularity matrix (`sim-arena`); 100h 3-empire economy/inflation/milestone soak (`sim-econ-soak`, [balance-and-simulation.md](design/balance-and-simulation.md)) |
| 3. Java FFI & netcode | `just mod-nettest` | ~2–4s | Live Java ↔ Rust direct `ByteBuffer` JNI round-trip, ABI version check, 4-tier P0–P3 per-player bandwidth budgeting, cosmetic shedding, and netcode chaos cases |
| 4. NeoForge GameTests | `just mod-gametest` | ~20–45s | Block entities, Create kinetic SU/RPM hooks, Sable sub-level anchoring, server → client delta & late-join snapshots |
| 5. Live client / server | `just run-client` / `just run-server` | manual | Energy shield hex shaders, crystal beam rendering, AC6 missile trails, Create: Aeronautics flight & multiplayer feel |

## Rules for every test

- **Put new tests at the lowest layer that catches the bug.** Never write a slow GameTest to prove math that belongs in `neutron-sim` (`cargo test`). If a bug escapes to a GameTest or live run, add a regression test at the lowest layer that would have caught it.
- **No wall-clock timing dependence.** Step simulation ticks explicitly (`dt = 0.05`); never use `Thread.sleep` or loose timers to synchronize assertions.
- **Zero-warning tolerance.** Rust `cargo test` and Java `compileJava` must stay warning-free.
- **Deterministic replay invariant.** Any simulation change must keep `just sim-soak` bit-deterministic across repeated runs.

## What runs when

- **While iterating:** Run the narrowest target that owns your change (`just sim-test`, `just mod-nettest`, or a single Cargo/JUnit test).
- **Before every push to `main`:**
  1. Run `just gates docs-check workflow-test sim-test sim-soak mod-build` so every gate produces a `.rc` and `.log` under `.agent-tmp/gates/<head>/`.
  2. For non-doc changes, get a fresh-agent deep review of every changed line against the matching `.agents/skills/` checklist and record `Verdict: ready` in `.agent-tmp/reviews/<patch-id>.md` (max 3 rounds).
  3. Run `just verify-patch` (pass `--docs-only` if only markdown changed), then push `main`.
- **On `main` CI (`.github/workflows/ci.yml`):** Never poll CI after your last push; check `gh run list -L 5` on the next loop iteration and fix a red `main` immediately before starting new feature work.
