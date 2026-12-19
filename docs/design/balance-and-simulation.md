---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — Balance, Headless Simulation & Iteration Playbook

## Summary

Project Neutron treats game balance as a **fast, deterministic engineering loop** powered by data-driven configs (`config/balance/*.toml`), two headless Rust verification harnesses (`just sim-arena`, `just sim-econ-soak`), standalone `wgpu` outlier replays (`just render-sim`), and structured human playtesting ([game-design-lenses](../../.agents/skills/game-design-lenses/SKILL.md)). Automated sweeps flag broken outliers and math exploits in seconds while humans protect faction flavor and tactile fun.

## 1. Data-Driven Balance Specs (`config/balance/`)

All numerical balance levers live outside compiled code in seven schema-validated TOML files (also embedded in `neutron-sim` as fallback defaults for zero-path JNI bundles):
- `config/balance/factions.toml` — 3 Great Empires, 12 Power Blocs, 5 Minor Branches, starting hostility pairs, and *Harmonic Strain* parameters.
- `config/balance/economy.toml` — 10 commodities, base Credit prices, city production/consumption rates, tariffs, crew wages, Shipyard costs, and Hour 0→100 Credit progression targets.
- `config/balance/weapons.toml` — Dwarven multi-barrel & `800mm` Leviathan cannons, Human **physical AC6 missiles** & railguns, High Elven **magical/energy missiles**, spell-prism beams, Corsair EMP pods, dedicated **AA batteries** (`CIWS`, `127mm HE-VT Flak`, `Radar SAM`), and **Carrier Strike Wings** (`Torpedo Bombers`, `Crystal-Lance Interceptors`, `Steam-Gyro Bombers`).
- `config/balance/materials.toml` — 6 hull/armor material tiers (`light_timber_brass`, `solid_runic_steel`, `spaced_honey_composite`, `ablative_crystal_ceramic`, `faraday_copper_weave`, `imperial_composite_plate`) with mass, sloping/ricochet, overmatch, and resistance matrices.
- `config/balance/shields.toml` — 5 crystal-tuned Energy Field types (`balanced_hex`, `kinetic_deflector`, `prism_refractor`, `blast_dampener`, `faraday_ward`).
- `config/balance/munitions.toml` — 9 modular cannon shell types (AP, APHE Base-Fuse, Sabot, HE, HE-VT Close-Fuse, HESH/Honey-Gel, Timed Flak, EMP Canister, Crystal Plasma), 5 missile warhead/flight profiles (including Tandem Bunker-Busters and ABMs), and 6 armored sky-torpedo classes (`300mm` → `2000mm` GIGANTUAN, Boarding Pods, Magma-Bore, Astral Rift).
- `config/balance/ships.toml` — 8 cost-normalized `65k Cr` cruiser-tier doctrines (including Escort Sky-Carriers & AA Flak Destroyer screens) plus 6 explicit **Class-Tiered TTK Benchmarks** (`Strike Craft` → `Destroyer` → `Cruiser` → `Sky-Carrier` → `Battleship` → `Leviathan`).

## 2. Two Headless Rust Simulation Harnesses

### A. Combat Balance Arena (`just sim-arena`)
Runs deterministic, cost-normalized round-robin fleet battles across seeded Monte Carlo runs using `neutron-sim` combat solvers (hex-shield overload/recharge, armor penetration, CIWS missile interception, Spore Chaff soft-kill, EMP disruption, honey recoil/heat damping, and `FleetUnit` range maneuvering):
- **Intransitive Diversity Gate:** No single doctrine wins `> 62%` or `< 32%` overall across equal-Credit matchups (*Schell Lens #37 & #39*).
- **Class-Tiered Time-to-Kill (TTK) Hierarchy Gate:** Enforces monotonic class survivability so strike craft and escorts die swiftly while capital flagships anchor epic fleet battles:
  - **Strike Craft (`6×` Planes vs AA Picket):** `4–14s`
  - **Destroyer (`DD` vs Cruiser):** `20–42s`
  - **Cruiser (`CA` vs Cruiser):** `45–78s`
  - **Sky-Carrier (`CV` caught unescorted vs Cruiser):** `50–90s` (high strike punch, lighter armor than Cruisers/Battleships)
  - **Battleship (`BB` vs Cruiser):** `95–155s`
  - **Leviathan Flagship (`LEV` vs Battleship):** `160–260s`
- **EMP-Capture Triangularity Gate (*Schell Lens #40*):** EMP-capture doctrines earn `1.45×–2.4×` net profit per sortie vs. blind kinetic obliteration, balanced by higher close-range hull damage taken.
- **Outlier Replay:** Every unexpected matchup logs its exact PRNG `seed` for visual inspection.

### B. 100-Hour Macro Economy & Empire War Soak (`just sim-econ-soak`)
Ticks the full 3-altitude geopolitical world (`politics.rs`, `economy.rs`, `world_graph.rs`) — 12 named empire capitals + minor hubs, vertical trade corridors, off-screen convoys, Corsair raids, war-sink military consumption, and 5 synthetic player bot profiles (*TraderBot*, *CreateFactoryBot*, *EmpBountyBot*, *CorsairPirateBot*, *FleetAdmiralBot*) for `100+` virtual hours in `< 3` seconds:
- **Faucet / Sink Ratio:** Verifies consumable ammo/missiles, honey/cryo burn, Shipyard builds, crew wages, and tariffs prevent Credit hyperinflation or deflationary stalls.
- ***X4*-Style War-Sink Liveness:** Confirms active combat attrition keeps Manufactorums, Forge-Holds, and Apiaries demanding raw materials without warehouse deadlocks.
- **Hour 0→100 Milestone Parity:** Validates that trading, Create manufacturing, EMP bounties, piracy, and fleet command all reach target progression tiers within healthy spreads (`Skiff ~2–4h`, `Corvette ~8–15h`, `Cruiser ~18–35h`, `Dreadnought ~45–75h`, `Leviathan ~80–120h`).
- **Zero-Arbitrage Fuzzing:** Verifies exact scarcity integration blocks single-station bulk/split and cooperative Allied+Hostile round-trip Credit printing.

## 3. Four-Loop Iteration Cadence

| Loop | Speed | Command / Venue | Purpose |
|---|---|---|---|
| **1. Unit Invariants** | `< 2s` | `just sim-test` | Zero arbitrage, zero `NaN`/panics, bit-deterministic replay hashes |
| **2. Headless Balance Sweep** | `5–30s` | `just sim-arena`, `just sim-econ-soak` | Matchup matrix, TTK, EMP triangularity, 100h economy & milestone curves |
| **3. In-Game "Toy Box" Gym** | `Minutes` | Local Minecraft + Create + Sable world | Pitching-deck `D-016` feel, recoil shudder, audio punch (*Schell Lens #17 & #64*) |
| **4. Live SMP Playtest** | `Days` | Dedicated server (`/neutron perf`) | Real build diversity, Credit velocity, griefing audits (*Schell Lens #103*) |

## 4. Incremental Builds, Caching & Local Disk Hygiene

- **Incremental Reuse:** All Rust crates (`neutron-sim`, `neutron-ffi`, `neutron-render`, `neutron-balance`) share one `sim/target/` workspace. Debug test runs use `CARGO_INCREMENTAL=1`; release builds automatically wrap with `sccache` when installed on `PATH` (no hardcoded host paths, `D-009`).
- **Bounded Scratch:** Ephemeral gate logs and balance reports live under `.agent-tmp/` (gitignored). Run `just disk-status` to inspect workspace & cache footprints and `just disk-clean-scratch` to prune stale gate logs (`> 7` days) without nuking warm incremental build caches.
