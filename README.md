# Project Neutron

> **Create 6.0+ & Create: Aeronautics expansion powered by a deterministic Rust SIMD simulation engine.**
>
> *AC6-style missile salvos & layered interception · Trailmakers-inspired energy shields & EMP warfare · Viscous fluid (honey/coolant/steam) energy & cooling · Crystal beams, reactors, recoil-coupled guns, bombs, exo-armor & blueprints — engineered for rock-solid multiplayer on moving physics airships.*

---

## Vision & Systems

Project Neutron connects **Create's kinetic engineering** and **Create: Aeronautics (Sable)** moving rigid-body contraptions through one unified resource loop:

**Create SU / RPM + Simulated Fluids → Resonant Crystal Energy (Neutron Flux) → Shields, Beams, Weapons, Interception, Reactors & Exo-Gear**

- **Energy Shields & EMP Warfare** — Directional panels and bubble shield projectors anchored to moving Aeronautics airships and bases. Absorb ballistic, explosive, and beam fire with finite integrity and overload cooldowns; countered by **EMP launchers and EMP bombs** that strip shields and scramble unshielded contraption controls.
- **AC6-Style Missiles & Layered Interception** — Multi-lock ripple-fire salvos (VLS vertical loft, split carriers, curving plasma/energy missiles, EMP missiles) guided by G-limited **Proportional Navigation** so agile craft can dodge while dreadnoughts rely on **CIWS flak, Point-Defense crystal beams, counter-missiles (ABM), flares, chaff, and shields**.
- **Physical Liquid & Thermal Simulation** — Viscosity, pressure, heat capacity, boiling/condensing, and dynamic tank sloshing (feeding live center-of-mass shifts into Sable airships). Drive high-torque **viscous turbines with honey**, cool reactors with water/cryo/molten moderators, and vent pressurized leaks on hull breaches.
- **Modular Big Cannons & Particle Accelerators** — Multi-block railguns, spinal/turret particle accelerators (linear coils or hull-embedded cyclotron rings), and modular energy beam cannons where physical **barrel length, coil/lens count, capacitor charge, and liquid cooling jackets** (water/steam, cryo, honey recoil dampers) govern velocity, wattage, heat quench, and recoil impulses on Sable craft.
- **Crystal Beams & Reactors** — Continuous multi-bounce beams routed via lenses, mirrors, prisms, and splitters across moving sub-levels for wireless power or siege cutting; compact ship reactors up to multi-block base cores.
- **Guns, Bombs, Gears, Exo-Armor & Blueprints** — Recoil-coupled turrets, momentum-inheriting ordnance, high-torque magnetic couplings, crystal-weave boarding exosuits, and schematic-compatible Neutron Blueprints.

---

## Architecture & Engineering Promises

Project Neutron is built around hard engineering invariants enforced by automated tests and CI ([`AGENTS.md`](AGENTS.md), [`docs/design/architecture.md`](docs/design/architecture.md)):

| Pillar | Guarantee |
| :--- | :--- |
| **Native Rust SIMD Core (`sim/`)** | Fluid, thermal, missile, interception, beam, and shield solvers run in flat Struct-of-Arrays (SoA) Rust buffers—**zero JVM GC pauses** and **zero vanilla `Entity` objects for missile salvos**. Shipped as cross-platform native binaries (`linux`/`windows`/`macos`, `x86_64`/`aarch64`) inside the mod JAR. |
| **Zero-Copy Batched JNI (`neutron-ffi`)** | Crosses Java ↔ Rust once per tick via reusable direct `ByteBuffer` slabs with a versioned ABI, wrapped in `std::panic::catch_unwind` + `NaN`/`Inf` guards so a solver fault never crashes a dedicated server. |
| **Native Collision Cache** | Mirrors compact 1-bit `16×16×16` sub-chunk and Sable ship hull occupancy masks (512 bytes/section) into Rust for zero-callback DDA collision across missiles, beams, blast occlusion, and fluid leaks. |
| **Create: Aeronautics / Sable Native** | Integrates cleanly with **Minecraft 1.21.1 + NeoForge + Create 6.0+ + Sable** via `SubLevelAdapter`—no competing rigid-body engine. All ship systems anchor in ship-local space so shields, turrets, and fluid levels stay locked to moving craft even at high ping. |
| **Multiplayer Stability First** | Server-authoritative deterministic CPU SIMD core (optional `wgpu` GPU compute strictly non-authoritative), generational handles, 4-tier P0–P3 per-player bandwidth budgets, late-join snapshots, plus automated **Rust battle soak** (`just sim-soak`) and **netcode stability tests** (`just mod-nettest`). |

---

## Repository Layout

```text
sim/
  neutron-sim/     # Pure Rust SIMD simulation core (missiles, shields, fluids, voxel DDA, soak tests)
  neutron-ffi/     # Zero-copy batched ByteBuffer JNI cdylib with panic/NaN isolation
mod/               # Minecraft 1.21.1 NeoForge + Create 6.0+ + Sable mod & FFI/netcode tests
docs/
  design/          # Current vision & technical architecture
  decisions/       # Sequential ADR log (D-001+) & generated index
  agents/          # Agent workflow, doc rules, handoffs, enforcement matrix
  plans/           # Active milestone plans (with expiry dates)
.agents/skills/    # Domain review skills (sim, Sable compat, netcode stability)
scripts/           # Automated docs & workflow checks (`docs-check.py`)
```

---

## Quick Start (Local-First)

Prerequisites: **Rust toolchain (`cargo`)**, **JDK 21**, **Python 3.11+**, and **[`just`](https://github.com/casey/just)**.

```bash
# Validate documentation, caps, links, and decision indexes
just docs-check

# Run Rust simulation unit tests, battle soak (500 missiles x 2000 ticks), and release build
just sim-test
just sim-soak
just sim-build

# Run NeoForge mod build + live Java <-> Rust JNI round-trip & netcode stability tests
just mod-build
just mod-nettest
```

---

## Roadmap

- **M0 — Foundation & Skeletons *(active)*:** Repo workflow, `docs-check`, Rust SIMD `neutron-sim` + `neutron-ffi` cdylib, live Java ↔ Rust `ByteBuffer` JNI round-trip, 4-tier network budgeter, Sable adapter boundary, and CI.
- **M1 — Energy Core, Shields & EMP:** Resonant crystals, kinetic flux generator, ship-anchored bubble/panel shields, and EMP launcher working on moving Aeronautics craft in multiplayer.
- **M2 — AC6 Missiles, Interception & Recoil Guns:** Multi-lock ripple-fire salvos, Proportional Navigation, CIWS/PD beams/counter-missiles, countermeasures, and recoil-coupled turrets/bombs.
- **M3 — Viscous Fluids, Beams & Reactors:** Honey viscous turbines, pressurized cooling loops, sloshing CoM integration, multi-bounce crystal beams, and modular reactors.
- **M4 — Exo-Armor, Gears & Blueprints:** Crystal-weave exosuits, high-torque magnetic couplings, and Neutron Blueprint holographic fabrication.

---

## Documentation & Decisions

- [Vision & Gameplay Systems](docs/design/vision.md)
- [Technical Architecture](docs/design/architecture.md)
- [Architectural Decisions Index](docs/decisions/index.md)
- [Docs Map](docs/README.md)

## License

[MIT](LICENSE)
