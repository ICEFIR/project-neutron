---
name: neutron-sable-compat
description: Review and implementation guide for Create: Aeronautics and Sable sub-level compatibility in Project Neutron. Use when touching world queries, raycasts, shields, weapons, fluid tanks, or contraption forces.
---

# Neutron Sable & Create: Aeronautics Compatibility

## When to use

Load whenever gameplay or rendering code reads blocks, performs raycasts, anchors visual effects, or applies physical impulses.

## Procedure

1. Read [architecture.md](../../../docs/design/architecture.md) (Create: Aeronautics / Sable Integration).
2. Route all world/contraption lookups and forces through `SubLevelAdapter` (`mod/src/main/java/dev/projectneutron/neutron/compat/SubLevelAdapter.java`).

## Checklist

- **No competing rigid-body engines:** Never introduce Valkyrien Skies or custom rigid-body grids (D-001).
- **No raw world coordinates for mounted systems:** Shields, turrets, beams, missile launchers, and fluid vessels store `(subLevelId, localPos)` rather than world coordinates so they stay locked to moving ships under latency (D-008).
- **Symmetric physics feedback:** Gun recoil, bomb release, blast waves, and fluid tank sloshing apply forces/torques back to the host Sable rigid body via `SubLevelAdapter#applyImpulse`.
- **Clean teardown on disassembly:** When a Sable contraption disassembles or unloads, release all associated Rust simulation handles immediately to prevent native memory leaks (D-008).
