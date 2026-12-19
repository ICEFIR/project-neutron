# Project Neutron: Minecraft 1.21.1 + Create: Aeronautics (Sable) Spatial Metrics

Concrete voxel measurements translating Totten's architectural principles into Minecraft 1.21.1 + Create 6.0+ + Create: Aeronautics (Sable) geometry.

## 1. Player, Exo-Armor & Deck Clearances

| Feature | Recommended Blocks | Why (Usability & Sable Parity) |
|---|---|---|
| Player eye height / hitbox | `1.62m` eye / `0.6 × 1.8` blocks | Standard reference scale for sightlines, windows, and railings |
| Standard ship corridor (calm/intimate) | `3 wide × 3 tall` | Lets two crewmates pass carrying heavy shells/ammo crates without snagging on pitching decks |
| Narrow tension corridor (derelict conduit) | `2 wide × 3 tall` (avoid `1×2`) | Preserves Totten *Narrow Space* claustrophobia while staying navigable in Exo-Armor |
| Active combat / ammo-rail gallery | `4–5 wide × 4 tall` | Fits overhead **Brass Ammo Rails**, Create loader arms, and sprint clearance under fire |
| Bulkhead / airlock doorway | `3 wide × 3 tall` (personnel) / `5×5` (cargo) | Accommodates crate haulers, Exo-Armor thrusters, and Create belt/rail pass-throughs |
| Tier 2 Diegetic Workstation bay (`D-016`) | `3×3` clear apron in front | Guarantees unobstructed ship-local focus camera glide + crewmate sightline visibility |
| Stair / deck ladder pitch | 45° stairs (`2–3` wide) or vertical hoist shaft | Never force jump-parkour during live combat on a rolling Sable ship |

## 2. Weapon, Turret & Ship Envelope Ratios

- **Swept Clearance Rule:** Always reserve full 360° (or arc-limited) barrel sweep + recoil travel + elevation swing in Sable local space before placing superstructures or masts nearby.
- **Caliber-to-Mount Footprint Guidelines:**
  - *Light Naval (`100mm`)* / *CIWS Rotary:* `3×3` barbette, `3–5` block barrel length.
  - *Heavy Cruiser (`203mm`)* (`1×1` barrels): `5×5` to `7×7` gunhouse, `7–12` block barrels.
  - *Battleship Main (`380mm`)* (`2×2` thick barrels): `9×9` to `13×13` gunhouse, `12–20` block barrels.
  - *Super-Dreadnought (`460mm`, `3×3` hollow bore) & Leviathan (`800mm+`):* `13×13+` reinforced barbette or spinal axial frame, `24–48+` block truss-braced barrels requiring multi-deck shell hoists and viscous honey recoil dampers.
- **Boarding Deck Sightlines:** Keep central main decks readable (*Prospect*) flanked by armored casemate/bridge bulkheads (*Refuge*) spaced every `8–14` blocks so boarding firefights flow dynamically instead of becoming instant cross-deck snipes.

## 3. Sky-World Lynch Distances & Altitude Bands

| Layer / Element | Block Metric | Design Rationale |
|---|---|---|
| Standard client render distance | `12–20 chunks` (`192–320` blocks) | Place primary **Landmarks / Weenies** (`40–100+` blocks tall) so at least one silhouette or glowing beacon is legible on the horizon along trade paths |
| Refuel / Rearm Pylon spacing | `350–650` blocks along trade paths | Matches safe fuel/coolant hop for starter skiffs while giving Corsairs ambush gaps between nodes |
| Sky-City major hub spacing | `1,500–3,000` blocks (`100–190` chunks) | Creates genuine regional market price deltas, convoy escort journeys, and distinct faction Districts while respecting server entity caps (`D-008`) |
| **High Sky (High Elven Floating Cities)** | `Y = 180–320` | Sunlit arcane floating islands, crystal ring-spires, layered hex-shield domes, high-altitude wind & cryo zones |
| **Contested Mid-Sky (Trade Lanes & Corsairs)** | `Y = 120–190` | Cloud canyons (natural aerial *Refuge*), buoy-lit vertical trade lanes, Corsair scrap-nests, drifting derelicts |
| **Overworld Surface (Human Imperial Cities)** | `Y = 63–130` | Gigantic walled Human surface metropolises, Blueprint Shipyards, sky-mooring spires, farmland & honey apiaries |
| **Mountains & Depths (Dwarven Holds & Mega-Drills)** | `Y = -64–140` | Hollowed alpine sanctuary cities, cliffside dreadnought hangar blast-doors, colossal underground drills & deep Neutron Veins |

## 4. Sky-City Docking & Jane Jacobs Mixed-Use Layout

- **Berth Sizing Tiers:**
  - *Small Skiff / Fighter Pad:* `15 × 25` blocks (`12` vertical clearance).
  - *Cruiser / Freighter Berth:* `25 × 55` blocks (`20` vertical clearance, side refuel/ammo gantries).
  - *Capital / Dreadnought Drydock:* `45 × 110+` blocks (`35+` vertical clearance, Blueprint Shipyard projector frame).
- **Mixed-Use Concourse Rule (Totten Ch. 12):** Keep **Landing Pad Exit → Trade Plaza / Mission Board → Munitions Foundry → Shipyard Overlook** within a `30–60` block continuous sightline loop. No buried underground basements hiding key vendors; players docking a fresh flagship should be visible from the market square (*Spectation*, Schell Lens #95).
- **Civic Shield Dome Clearance:** Position dome radius at least `40` blocks clear of outermost docking berths with clearly marked illuminated approach gates (*Portals & Thresholds*) so inbound haulers never clip the shield shell.

## 5. Derelict Boarding Dungeon Jigsaw Grammar (Handmade + PCG)

Every procedurally assembled Sable derelict must obey this pattern graph (minimum 5 rooms, maximum 12 rooms for server budget):
1. **`ENTRY_BREACH` (1 per wreck):** Torn hull opening (`5×5+`), visible debris trail, *Prospect* reveal + safe exterior *Refuge* lip for Exo-Armor landing.
2. **`TRANSIT_SPINE` (2–4 rooms):** Alternating *Narrow* sparking conduit halls and *Intimate* gun/crew bays with 2+ flanking loops (*Rhizome*, never single death-funnel).
3. **`HAZARD_NODE` (1–2 rooms):** Active systemic puzzle — ruptured honey/steam pipe, live EMP arc corridor, or automated internal turret requiring cover/bypass.
4. **`OKU_THRESHOLD` (1 room):** Reinforced windowed bulkhead or flickering mini-shield letting players *see* the glowing Reactor/Blueprint Core (*Denial / Zen View*) before solving the bypass valve or blast charge.
5. **`REWARD_VAULT` (1 room):** Intact high-purity crystal socket, salvageable turret breech, or **Neutron Blueprint Core** — wired to a fast **Escape Breach** shortcut back to the player's waiting ship!

## 6. Sable Sub-Level Invariants (`D-001`)

- Every interactable prop, door, ladder, shield emitter, ammo rail, and workstation in a ship or derelict **must** use ship-local coordinates via `SubLevelAdapter` — never raw world `BlockPos`.
- Keep all dynamic derelict interiors lightweight (culled solid hulls, capped tile-entity counts, despawn/salvage timers configurable per server) so persistent multiplayer worlds hold steady 20 TPS (`D-008`).
