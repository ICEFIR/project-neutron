---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-17
---

# Project Neutron — Sky-Empires Game Loop, Economy & Fleet Command

## Summary

Project Neutron pairs its Create: Aeronautics engineering & Rust combat simulation with a full **sandbox Sky-Empires macro game loop** (D-014): mining & refining, dynamic trade & currency, physical ship salvage, NPC/player factions, floating cities & stations, procedural missions, hireable crews, and AI fleet command—built for both solo empires and persistent multiplayer servers.

## Core Sandbox Loop

**Mine & Refine → Build & Arm (Blueprints & Munitions Workshops) → Trade / Run Contracts / Salvage Wrecks → Earn Credits & Faction Reputation → Hire Crews, Command AI Fleets & Capture Sky-Stations → Escalate to Capital & Leviathan Fleet Warfare.**

## Pillars

### 1. Mining, Extraction & Industrial Supply
- **Resource Nodes:** Sky-island **Resonant Crystal Geodes**, tungsten/andesite ore veins, cryo-ice glaciers, and industrial honey apiaries.
- **Contraption Harvesting:** Continuous **Crystal Beams** double as high-speed mining & salvage cutters; Create drill arrays and vacuum chutes pipe raw ores straight into shipboard processing lines and **On-The-Fly Munitions Workshops**.

### 2. Physical Salvage & Intact Capture
- Disabled ships (stripped by EMP or stripped of propulsion/reactors) and drifting battle wrecks persist as physical **Sable derelicts**.
- Crews board wrecks in **Exo-Armor** or slice hulls with salvage beams to recover high-purity resonant crystals, intact naval gun barrels, ammo crates, reactor cores, and rare **Neutron Blueprints**.
- **Tactical Incentive:** Capturing or disabling a ship cleanly with **EMP warfare** preserves far more intact components and pays higher salvage/bounty rewards than vaporizing it with an 800mm Leviathan volley.

### 3. Money (`Neutron Credits`), Markets & Dynamic Trade
- Server-authoritative currency (`Credits`) backed by **regional supply-and-demand markets** at Sky-Cities, Mining Outposts, Foundry Stations, and Frontier Fortresses.
- Cargo moves physically inside Create vaults, crates, and fluid tanks—making trade routes real sky-logistics puzzles (moving honey, cryo coolant, resonant crystals, custom artillery shells, and blueprints) and creating organic **convoy escort & sky-piracy** gameplay in multiplayer.

### 4. Factions, Diplomacy & Territory
- **NPC Factions** with distinct ship doctrines, stations, blueprints, and patrol fleets:
  - **The Brass Guild:** Heavy industrial trade hubs, honey-damped naval dreadnoughts, and automated rail-fed broadsides.
  - **The Resonant Order:** High-purity crystal beam craft, overlapping energy shields, and plasma/energy missile swarms.
  - **Free Sky Corsairs:** Fast AC6 missile raiders, EMP ambushers, and salvage black-markets.
  - **The Iron Bastion:** Heavily fortified sky-citadels, flak curtains, and `800mm+` Leviathan siege batteries.
- **Player Factions & Alliances:** Claim sectors, build fortified sky-stations, set docking tariffs/treaties, and contest trade lanes.
- **Reputation Progression:** Higher standing unlocks shipyard drydocks, rare crystal frequencies, capital-ship blueprints, and fleet command commissions.

### 5. Sky-Cities, Docking Stations & Player Outposts
- **Sky-Cities:** Floating industrial metropolises with docking berths, **Blueprint Shipyards** (construct ships from blueprints for Credits + materials), Commodity Exchanges, diegetic 3D **Trade Ledgers & Mission Boards** (D-016), and city-wide Energy Shield domes.
- **Refuel & Rearm Stations:** Automated docking pylons that pump honey/cryo coolant, recharge flux capacitor banks, and restock brass ammo-rail magazines directly into docked Aeronautics craft.
- **Player Outposts:** Deploy shield projectors, automated munitions presses, and trade beacons to build custom faction bases.

### 6. NPCs, Ship Crews & AI Fleet Command
- **Hireable Crew NPCs:** Assign NPCs to shipboard roles—**Gunners** (man naval turrets, railguns, and CIWS), **Deck Engineers** (operate munitions presses, haul ammo crates, repair hull/pipe breaches), and **Pilots/Helmsmen**.
- **Tactical Fleet Command:** Issue live fleet orders from a ship's diegetic **Command Bridge / Tactical Holo-Table** (grabbing glowing 3D wireframe ship tokens in ship-local space, D-016) to allied NPC escorts, cargo haulers, mining barges, and capital ships:
  - `Escort / Follow Formation` (wedge, broadside line-of-battle, defensive screen)
  - `Engage / Focus-Fire Target` (broadside orbit, long-range bombardment, AC6 missile standoff)
  - `Point-Defense Screen` (prioritize CIWS/PD interception around flagships or cargo ships)
  - `Salvage & Loot` / `Auto-Trade Route` / `Dock & Rearm`
- **Rust Fleet Brain (`neutron-sim`):** Steering, broadside angle calculation, threat prioritization, and market simulation tick deterministically in Rust so dozens of active NPC ships stay lightweight on dedicated servers.

### 7. Missions & Dynamic Contracts
- **Trade & Convoy Escort:** Protect NPC or player haulers carrying volatile honey/crystals through Corsair sectors.
- **Bounty & EMP Capture:** Track down named pirate flagships—bonus Credits for disabling reactors/shields intact via EMP.
- **Salvage Expeditions:** Board high-radiation derelicts before rival scavengers strip the core.
- **Industrial Logistics:** Manufacture and deliver specific custom shell batches (e.g., Flak or Crystal Sabot crates) to besieged stations.
- **Station Siege & Defense:** Command an allied fleet to breach a fortress city's shield network—or hold a city against an incoming AC6 missile & dreadnought assault.

## Invariants

- All currency balances, market prices, faction reputation, mission completions, and fleet orders are strictly **server-authoritative** (D-004, D-014).
- Active NPC ship counts, derelict lifetimes, and world-gen city spacing expose server-side performance caps so persistent multiplayer worlds stay stable 24/7 (D-008).
