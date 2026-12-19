---
kind: design
area: gameplay
status: current
last_verified: 2026-12-19
---

# Project Neutron — Create-Style Ship Building, Skybattle Polish & Playtest Labs

## Summary

Building a 48-block warship in Survival should feel as joyful and intuitive as assembling a **Create** train or factory—never tedious micro-sculpting. This spec locks:
1. **Create-Native Modular Ship Building** (wrench-drag kits, real SU/fluid plumbing, three frictionless entry paths, and real-time clearance/engineering overlays).
2. **Skybattle Visual Upgrade Targets** (how to push our 3D Blender/in-game renders beyond [banner-skybattle.jpg](../assets/concept/banner-skybattle.jpg) while preserving 16×16 Minecraft readability).
3. **Two-Tier Playtest Lab & Automated Player Journey** (in-game Minecraft Lab UI + standalone Rust `egui` Fleet Sandbox + automated headless sea-trial & Survival `GameTest` journey).

---

## 1. Making Ship Building Feel Like Create Mod

### A. Wrench-Drag Modular Kits (Zero Tedious Micro-Sculpting)
Extending the cannon-assembly design (`docs/plans/cannon-assembly.md` on `art/kinetic-battle`):
- **Modular Big Cannons & Accelerators:** Place one **Breech**, wrench-drag **Barrel / Accelerator Coil** segments out (`4–16` blocks), cap with a **Muzzle**. Connected multiblock rendering supplies brass collars, copper ribs, and cyan conductor inlays automatically—while every segment physically scales muzzle velocity, heat load, recoil torque, and caliber overmatch inside Rust `neutron-sim`.
- **Drag-Line Armor & Ordnance:** Place full structural hull blocks (`Runic Steel`, `Honey Composite`, `Crystal-Ceramic`), then drag-apply **Quarter/Half Copycat Armor Plates**, **ERA Bricks**, **4-Cell Open VLS Racks**, and **Brass Ammo Rails** just like Create Train Tracks and Mechanical Belts.

### B. Every Visible Pipe, Gear & Shaft Works
- **Create Rotational Power (SU / RPM):** Drives **Propeller Pods**, **Turret Traverse Bearings**, **Rotary CIWS Spin-Up**, and **Chain Shell-Hoists**. Higher RPM yields snappier turret tracking and denser CIWS fire at higher SU/heat cost.
- **Create Fluid Plumbing:** Transparent **Honey-Coolant Pipes** (glowing amber) and **Steam / Cryo Lines** feed breeches and reactors. A severed line visibly leaks particles & sound until crew cranks a red **Emergency Isolation Valve** (`D-016`).

### C. Three Frictionless Entry Paths + Real-Time Engineering HUD
1. **Starter Blueprints & Drydock Slipways:** Drop a free starter Skiff/Destroyer/Cruiser blueprint onto a **Drydock Slipway**, feed materials via hoppers or Create belts, pull the lever, and watch gantry cranes assemble it layer-by-layer.
2. **Modular In-Place Refit:** Swap weapon/shield/armor modules directly in a Drydock with a live **Create-style Ponder & Hologram Overlay** displaying Center-of-Mass, Thrust-to-Weight, SU Load, Coolant Margin, **green/red bore & rotor clearance checks** (live rules from `scripts/inspect_ships.py`), and predicted **Class TTK & Combat Rating** from `neutron-sim`.
3. **Scratch Sandbox Engineering:** Symmetry Wands + Create Schematics for bespoke Dreadnoughts and Leviathans.

---

## 2. Skybattle Visual Upgrade Brief (Pushing Beyond Concept Art)

Codex's `skybattle-15.png` and `skybattle-deck.png` renders (iterating on `art/kinetic-battle`) already establish strong blocky massing, mirrored boilers, and open 16-cell VLS racks. To surpass [banner-skybattle.jpg](../assets/concept/banner-skybattle.jpg) while keeping pure 16×16 Minecraft clarity:

| Priority | Target Upgrade | Visual Goal |
|---|---|---|
| **1. Atmosphere & Rim Light** | Volumetric golden sunset haze + sun-side rim bounce | Separate the hero warship silhouette from the valley; wrap warm golden rim light around the shield edge, bow plates, and brass trim. |
| **2. Curved Hex-Tile Shield Ripples** | Light up individual curved hex cells radially around each impact | Replace flat impact circles with physical hex tiles flashing hot-white → cyan → fading ripple across the dome, casting subtle bounce onto nearby deck armor. |
| **3. Billowing Plumes & Active AA** | Fuller volumetric AC6 smoke trails + 1–2 CIWS/Flak counterfire arcs | Give missile salvos dense smoky trails with hot plasma cores and visible point-defense flak bursts mid-air. |
| **4. Texture Alignment & Weathering** | Strict texel-aligned seams, crevice AO grime, chimney soot streaks | Preserve 16×16 matte block identity while giving riveted iron plates, sunlit oak planks, and gold accelerator collars lived-in contrast. |
| **5. Working Create Hull Mechanics** | Exposed meshed brass cogwheel trains, glowing amber honey glass pipes, visible ammo rails | Make the ship unmistakably *Create + Project Neutron* at a glance—connecting boilers, drives, coolant lines, and open VLS/chase mounts logically. |

### Pass 5 Showcase (Smooth Satin-Metallic Blend, Full-Height VLS Covers & Battleship Citadel)

Open the permanent bookmarked interactive Before / After wipe page at [latest-compare.html](../assets/concept/latest-compare.html) (refreshed automatically via `just compare-page` or `just render-skybattle-pass5`, driven by `docs/assets/concept/compare-manifest.json` and `scripts/upgrade_skybattle_pass5.py`):

| Beam Battlecruiser (`skybattle-13`, Pass 5) | Beam Battleship (`skybattle-15`, Pass 5 Citadel) |
|---|---|
| ![Beam Battlecruiser Pass 5](../assets/concept/skybattle-13-pass5.jpg) | ![Beam Battleship Pass 5](../assets/concept/skybattle-15-pass5.jpg) |

---

## 3. Two-Tier Playtest Lab & Automated Ship Journey

- **Tier 1 — In-Game Minecraft "Neutron Test Lab" (`/neutron lab`):** Native NeoForge 1.21.1 creative/dev screen (`NeutronLabScreen`, zero external UI mod dependencies) + live telemetry HUD (`NeutronLabHudOverlay`) + **one-click premade demo ships** (*Starter Gunboat Skiff*, *Karaz-Grom AA Flak Destroyer*, *Solis-Ferrum Beam Cruiser*, *Drydock Slipway*) and **one-click live scenarios** (*AC6 Salvo vs. Shield*, *Carrier vs. AA Flak*, *Pipe Breach → Valve → Drydock Repair*).
- **Tier 2 — Standalone Rust Fleet Battle Sandbox (`just render-lab`, `egui` + `wgpu`):** Native desktop app launching in `< 0.5s` directly atop `neutron-sim` (`egui` immediate-mode UI over real-time 60 FPS tactical fleet battles). Supports all 8 empire doctrines & 6 ship classes, AI fleet orders, time scale (`0.25×–8×`), live Spore Mist / GIGANTUAN Torpedo / Carrier Wing / Pipe Breach triggers, and deterministic Arena seed replay.
- **Automated Ship Journey & Regression Harness:**
  1. `just ship-trial` — Headless Rust sea-trial certifying mass, BOM, and 20-match Class-TTK rating for any archetype.
  2. `just mod-gametest` — End-to-end Survival player journey inside a real headless Minecraft 1.21.1 server (*verify all 10 recipes → spawn premade cruiser → tune Shield Projector → verify battle snapshot → take localized pipe breach → isolate valve → complete Drydock repair → persist `SavedData`*).
