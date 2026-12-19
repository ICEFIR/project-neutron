---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — Sky-Empires Game Loop, Economy & Fleet Command

## Summary

Project Neutron pairs Create: Aeronautics engineering & Rust combat simulation with a **3-altitude sandbox Sky-Empires macro game loop** (D-014) set across **Dwarven Mountain & Underground Sanctuary Holds**, **Gigantic Human Surface Cities**, and **High Elven Arcane Floating Sky-Cities** (full spatial & world lore in [level-design-and-lore.md](level-design-and-lore.md)). Players begin through a **regular Minecraft Overworld start** and follow exploration quests, trade routes, salvage sorties, and faction politics across all three empires—built for solo captains, multi-crew warships, and persistent multiplayer servers.

## Three-Scale Game Loop

Anchored to our [game-design-lenses](../../.agents/skills/game-design-lenses/SKILL.md) framework (nested Interest Curves, Head vs. Hands, Triangularity, and Economy Faucets/Sinks):

- **Micro Loop (30 sec – 5 min · Hands-On Warship Ops):** Aim, feel recoil torque rock the Sable hull, haul shells/ammo crates across pitching decks, crank honey/cryo coolant valves, angle hex-shields, intercept AC6 missile salvos, and fire broadsides (`D-016`).
- **Meso Loop (15 – 45 min · The Sortie):** Fit & load at a city drydock → cross vertical trade lanes & cloud canyons → make high-stakes risk/reward calls (safe trade haul vs. EMP-capture & Exo-Armor boarding vs. derelict/vault raid) → return to port to cash `Neutron Credits`, salvage intact parts/Blueprints, and refit.
- **Macro Loop (Multi-Session / Server Season · Sky-Empires):** Follow cross-empire exploration quests → build standing across internal empire domains, houses, and orders → unlock **Blueprint Shipyards**, arcane crystal cuts, `460mm–800mm+` Leviathan tiers, hireable NPC crews, and AI Fleet Command → build player outposts, contest trade lanes, and command sieges.

## Pillars

### 1. Mining, Extraction & Vertical Industrial Supply
- **Three-Altitude Resource Geography:**
  - *Underground & Mountains (Dwarven Holds):* Deep tungsten/iron veins, molten forge alloys, and bedrock **Neutron Veins** tapped by colossal subterranean mega-drills.
  - *Overworld Surface (Human Heartlands):* Industrial **Honey Apiaries**, timber, crops, propellant feedstocks, and mass-manufactured brass casings.
  - *High Sky (High Elven Domains & Cloud Strata):* High-purity **Resonant Crystal Geodes**, arcane harmonic lenses, and high-altitude cryo-ice glaciers.
- **Contraption Harvesting:** Continuous **Crystal Beams** double as high-speed mining & salvage cutters; Create drill arrays and vacuum chutes pipe raw ores straight into shipboard processing lines and **On-The-Fly Munitions Workshops**.

### 2. Physical Salvage & Intact Capture (Triangularity)
- Disabled ships (stripped by EMP or stripped of propulsion/reactors) and drifting battle wrecks persist as physical **Sable derelicts**.
- Crews board wrecks in **Exo-Armor** or slice hulls with salvage beams to recover high-purity resonant crystals, intact naval gun barrels, ammo crates, reactor cores, and rare **Neutron Blueprints**.
- **Tactical Incentive:** Capturing or disabling a ship cleanly with **EMP warfare** preserves far more intact components and pays far higher salvage/bounty rewards than vaporizing it from afar with an 800mm Leviathan volley.

### 3. Money (`Neutron Credits`), Markets & Economy Sinks
- Server-authoritative currency (`Neutron Credits`) backed by **regional supply-and-demand markets** connecting Dwarven underground holds, gigantic Human surface metropolises, High Elven floating spires, and frontier outposts.
- Cargo moves physically inside Create vaults, crates, and fluid tanks—making vertical trade routes real sky-logistics puzzles (hauling surface honey into mountain forges, Dwarven steel up to floating spires, Elven crystals down to Human shipyards) and creating organic **convoy escort & sky-piracy** gameplay in multiplayer.
- **Recurring Sinks:** Combat and expansion physically consume brass casings, propellant, honey/cryo coolant, crystal focal lenses, Shipyard fabrication fees, NPC crew wages, and docking tariffs so late-game servers resist Credit inflation.

### 4. Three Great Empires, Internal Power Blocs & Minor Factions
Every player starts naturally in the Overworld with **zero hard faction lock**; exploration quests and trade invite players to visit, maneuver between internal power blocs, or hybridize tech across all three empires and five minor branches (full named capitals, internal rivalries, flashpoint wars & vertical trade corridors in [empires-politics-and-trade.md](empires-politics-and-trade.md)):

- **The Karaz-Grom Confederation (Dwarven Mountains & Underground Sanctuary Cities):**
  - Hollowed alpine citadels (*Karaz-Brimm*, *Khaz-Vorgrim*, *Barak-Gildur*, *Karak-Thrund*), colossal subterranean mega-drills, magma forges, and armored cliffside dreadnought hangar blast-doors.
  - *Doctrine:* Heavy armor belts, honey-viscous recoil dampers, Neutron Gears, flak curtains, and `380mm–800mm+` **Multi-Barrel & Leviathan Super-Cannons**.
- **The Imperium of Solis-Ferrum (Gigantic 40K Gothic-Industrial Human Ground Cities):**
  - Sprawling walled cathedral-fortress metropolises (*Civitas Bastionis*, *Ferrum-Sanctum*, *Vespera-Claustrum*, *Portus Aurelia*), open-air Blueprint Shipyards (*Drydock Basilicas*), towering gothic **Sky-Mooring Spires**, brass-caged *Scholastica Arcana* cloisters, and rival **Gilded Syndicates**.
  - *Doctrine:* Adaptable combined arms specializing in **physical AC6 missile salvos** (rocket-propelled kinetic, HE, VLS, split-cluster & bunker-buster pods), rail-fed autocannons, electromagnetic railguns, CIWS, **On-The-Fly Munitions Workshops**, and sanctioned brass-bound crystal magic.
- **The Aethel-Vael Dominion (High Elven Arcane Floating Sky-Cities):**
  - Soaring white-stone and gold-inlaid floating islands (*Selen-Aethelis*, *Lumen-Thaloria*, *Vael-Sorya*, *Cael-Miriel*) held aloft by glowing runic **Resonant Crystal Rings**, hanging sky-gardens, Arcane Collegiums, and layered hex-shield domes.
  - *Doctrine:* **Arcane Crystal Magic** channeled through harmonic physics—**magical / energy missiles** (crystal-cast curving plasma & harmonic bolts), overlapping energy shields, spell-prism continuous **Crystal Beams**, and precision EMP.
- **Minor Factions & Frontier Wildcards:**
  - *Sylvanari Wood Elves:* Canopy villages (*Thal-Veyra*, *Elen-Bough*) crafting ultra-light timber-weave airframes, Wild Blossom Honey, and Spore Soft-Kill Chaff.
  - *Free Human Baronies & Small Dwarven Hill-Holds:* Regional Overworld/foothill stepping stones (*Valkenmark*, *Oakhaven Charter*, *Grim-Delve*, *Copper-Crag*) anchoring Level 1–1 onboarding, field repairs, and tax-free frontier trade.
  - *Cloud-Reaver Corsairs & Stratos-Caravans:* Mixed-race mid-sky outlaws (EMP ambushers, black markets) and wandering salvage flotillas.
  - *Ancient Pre-Fracture Vaults:* Non-playable subterranean ruins (uncovered by Dwarven mega-drills) and drifting high-sky derelicts guarded by autonomous sentinels, holding endgame **Neutron Blueprints** and world lore.
- **Player Factions & Alliances:** Claim frontier sectors, build fortified sky- or mountain-outposts, set docking tariffs/treaties, and contest vertical trade corridors.

### 5. Cities, Buildings, Docking Stations & Player Outposts
- **Capital & Provincial Cities:** Each empire hosts multiple distinct cities, domains, and internal factions—combining **10 Empire-Unique Signature Buildings** with **20 Shared Common Buildings** reskinned to each empire's vernacular (full catalog & NPC jobs in [cities-buildings-and-jobs.md](cities-buildings-and-jobs.md)). Cities feature docking berths/mooring spires, **Blueprint Shipyards**, Commodity Exchanges, diegetic 3D **Trade Ledgers & Mission Boards** (`D-016`), and protective civic shield domes or bastion defenses.
- **Refuel & Rearm Stations:** Automated docking pylons along vertical and mid-sky trade corridors that pump honey/cryo coolant, recharge flux capacitor banks, and restock brass ammo-rail magazines directly into docked Aeronautics craft.
- **Player Outposts:** Deploy shield projectors, automated munitions presses, and trade beacons to establish custom faction ports.

### 6. NPCs, Ship Crews & AI Fleet Command
- **Hireable Crew NPCs:** Assign NPCs to shipboard roles—**Gunners** (man naval turrets, railguns, and CIWS), **Deck Engineers** (operate munitions presses, haul ammo crates, repair hull/pipe breaches), and **Pilots/Helmsmen**.
- **Tactical Fleet Command:** Issue live fleet orders from a ship's diegetic **Command Bridge / Tactical Holo-Table** (grabbing glowing 3D wireframe ship tokens in ship-local space, `D-016`) to allied NPC escorts, cargo haulers, mining barges, and capital ships:
  - `Escort / Follow Formation` (wedge, broadside line-of-battle, defensive screen)
  - `Engage / Focus-Fire Target` (broadside orbit, long-range bombardment, AC6 missile standoff)
  - `Point-Defense Screen` (prioritize CIWS/PD interception around flagships or cargo ships)
  - `Salvage & Loot` / `Auto-Trade Route` / `Dock & Rearm`
- **Rust Fleet Brain (`neutron-sim`):** Steering, broadside angle calculation, threat prioritization, and regional market simulation tick deterministically in Rust so dozens of active NPC ships stay lightweight on dedicated servers.

### 7. Exploration Quests & Dynamic Contracts
- **Cross-Empire Exploration Quests:** Guide Overworld starters naturally toward their first Human Imperial Shipyard, first Dwarven mountain blast-gate & mega-drill sanctuary, and first ascent above the clouds to a High Elven floating city.
- **Dynamic Contracts:** Convoy escort across contested mid-sky lanes, bounty & EMP intact-capture hunts, derelict & subterranean vault salvage expeditions, custom munitions logistics orders, and empire border skirmishes/sieges.

## Layered Mod Architecture & Minecraft + Create Progression

Project Neutron is structured as **two cleanly layered modules** so the core sandbox is fun standalone while the full Sky-Empires world scales cleanly like a flagship expansion:
- **Layer 1 — Core Engineering & Combat Mod:** Works standalone in any vanilla + Create world (Create SU, honey/cryo fluids, Resonant Crystals, shields/EMP, modular cannons, physical & magical missiles, diegetic `D-016` controls, Rust SIMD sim).
- **Layer 2 — Living Sky-Empires Expansion (Server-Configurable):** Adds the 3-altitude world, Tier 1–3 settlements, dynamic markets, NPC crews, exploration quests, and empire wars powered by Rust's Macro ↔ Micro off-screen simulation (`architecture.md`).

### Hour 0 → Hour 100 Overworld-to-Empire Flow
1. **Vanilla & Early Create (`0–3h`):** Normal Overworld survival + Create waterwheels, presses, and bee/honey farms; discover Tier 1–2 frontier settlements (*Free Human Baronies*, *Dwarven Prospector Drill-Camps*, *Sylvanari* canopy perches) while spotting floating Elven spires above; build your first starter skiff.
2. **Base = War Industry (`3–15h`):** Choose *Make vs. Buy* — automate brass casings, physical missiles, honey dampers, and crystal cuts with Create Sequenced Assembly, or trade surplus cargo vertically across altitudes while surviving mid-sky Corsair ambushes and EMP-capture boarding.
3. **Custom Flagships & Shipboard Automation (`15–50h`):** Build flying Create factories (ammo rails fed by On-The-Fly Munitions Workshops into Dwarven turrets, Human physical AC6 pods, and Elven shields), save **Neutron Blueprints** for fabrication at **Drydock Basilicas**, and hire NPC crews.
4. **Sky-Empires Endgame (`50h+`):** Build fortified player outposts, command AI fleets from the **Tactical Holo-Table** (`D-016`), intervene in **Harmonic Bore Crisis** sieges, and raid deep **Pre-Fracture Vaults**.

## Invariants

- All currency balances, market prices, empire/domain reputation, quest progression, and fleet orders are strictly **server-authoritative** (D-004, D-014).
- Active NPC ship counts, derelict lifetimes, and major city spacing expose server-side performance caps so persistent multiplayer worlds stay stable 24/7 (D-008).
- Civic trade sanctuaries (city shield domes / bastion safe zones) and server blast/meltdown caps prevent low-effort griefing while keeping frontier warfare high-stakes.
