---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — World Bible, Three-Altitude Geography & Level Design

## Summary

This document defines Project Neutron's macro world mythos, **3-altitude architectural geography**, environmental storytelling, onboarding arc, and handmade+procedural level-design rules—grounded in [game-design-lenses](../../.agents/skills/game-design-lenses/SKILL.md) and [level-design-architecture](../../.agents/skills/level-design-architecture/SKILL.md). Detailed per-empire cities, domains, internal sub-factions, wars, and trade treaties will be expanded in dedicated follow-up sections.

## World Premise: The Harmonic Strain

Every core mechanic—floating warships, arcane crystal shields, honey-damped Leviathan cannons, and subterranean mega-drills—traces to **one unifying world premise** (*Schell Lens #77 — The Weirdest Thing*):

- Deep beneath the world's crust run planetary **Neutron Ley-Veins**—dense seams of harmonic energy that naturally lift crystal-bearing strata into the upper sky.
- **High Elven Floating Cities** ride those ley-veins from above, weaving **arcane crystal magic** (runic frequency rings, shimmering hex-domes, spell-prism beam lances) to keep their soaring archipelagos suspended in balance.
- **Dwarven Underground Sanctuary Cities** tunnel deep inside jagged alpine ranges, running **colossal subterranean mega-drills** and magma forges directly into those exact same deep veins to extract heavy alloys and power their `800mm+` siege batteries.
- **Gigantic Human Imperial Cities (40K Gothic-Industrial)** anchor the Overworld plains, rivers, and coasts directly *between* the mountains and the clouds—supplying the food, industrial **honey** (the premier viscous bio-fluid that dampens both raw crystal surges and mega-cannon recoil), **physical AC6 missile arsenals**, armored cathedral-warships, and vertical trade fleets connecting all three altitudes.
- **The Central Tension (*Story Machine*, Lens #73):** Every deeper Dwarven mega-drill bore sends subtle harmonic tremors upward into High Elven floating cities; Elven arcane quarantines throttle crystal supply down to surface factories; and Human surface metropolises sit literally *beneath* drifting spires—fearful of a fall yet thriving off the booming trade, shipyards, and arms race. Beneath and above them all lie **Ancient Pre-Fracture Vaults**, uncovered both in deepest Dwarven shafts and as drifting high-sky derelicts.

## Three-Altitude Geography & Kevin Lynch's 5 Sandbox Elements

Every Minecraft `Y`-band serves a distinct architectural, narrative, and gameplay role (*Totten Ch. 4 & Ch. 6*; concrete block metrics live in [05-minecraft-sable-spatial-metrics.md](../../.agents/skills/level-design-architecture/references/05-minecraft-sable-spatial-metrics.md)):

| Altitude Band | Realm & District | Architectural Vernacular (*Materiality*) | Landmarks (*Architectural Weenies*) |
|---|---|---|---|
| **High Sky (`Y = 180–320`)** | **High Elven Arcane Dominion** | White quartz/calcite spires, gold filigree, glowing cyan arcane runes, terraced hanging gardens, layered *Oku* hex-shield domes | Spinning cyan **Resonant Lift-Rings** and soaring crystal spires visible from the Overworld ground below |
| **Contested Mid-Sky (`Y = 120–190`)** | **Cloud-Canyons, Trade Lanes & Corsair Frontier** | Welded scrap-hull outlaw nests inside hollowed cloud-rocks, buoy-lit sky-lanes, drifting broken warships | Illuminated trade-lane beacon chains, Corsair smoke-braziers, drifting tilted derelict silhouettes |
| **Overworld Surface (`Y = 63–130`)** | **Human Imperium (40K Gothic-Industrial Cities)** | Monumental walled gothic cathedral-fortresses, flying buttresses, smoking Manufactorum basilicas, iron-and-glass apiary domes, armored rail viaducts | Towering gothic **Sky-Mooring Spires**, **Drydock Basilicas**, stained-glass Strategium towers, and vast fortified city walls |
| **Mountains & Depths (`Y = -64–140`)** | **Dwarven Forge-Holds & Underground Sanctuary Cities** | Monumental carved deepslate/granite caverns, riveted brass trusses, molten forge rivers, amber honey-damping vats | **Armored Cliffside Hangar Blast-Doors** set into alpine peaks & **Colossal Underground Mega-Drills** |

### Lynch Elements Across the Sandbox
- **Paths (*Indirect Control*, Lens #81):** Vertical ascent corridors linking Human surface mooring spires to High Elven floating gates, alpine valley lanes emerging from Dwarven cliff hangars, and surface rail/road trunks.
- **Nodes:** Open-air Human trade plazas, Dwarven subterranean forge-halls, Elven arcane lift-concourses, mid-sky Refuel/Rearm Pylons, and battle derelict graveyards.
- **Edges:** High-altitude cryo ceiling (`Y ≈ 300+`), sheer mountain walls, bedrock deep-core radiation anomalies, and civic shield domes.

## Level 1–1 Onboarding: Regular Overworld Start → First Ascent

Follows Totten's **4-Step Tutorial Design (Ch. 8)** with zero modal text walls:
1. **Grounded Overworld Arrival:** Players start normally in the living Minecraft Overworld (wood, stone, iron, Create basics, apiaries) with **zen-view glimpses** of High Elven floating cities drifting high above and Dwarven mountain blast-gates smoking across the range.
2. **First Frontier Port & Skiff (Safe Introduction):** An early exploration quest guides the player into a nearby Human town/shipyard where they assemble or refit their first modest Create: Aeronautics skiff, pipe a honey/coolant line, and test a light turret & panel shield on tethered target buoys.
3. **First Vertical Sortie (Twist):** A mid-sky delivery or distress signal triggers a live skirmish with a Corsair scout—teaching pitching-deck crate loading (`D-016`), EMP capture, and salvage recovery.
4. **Cross-Empire Horizons (Climax & Opening of the Sandbox):** Completing the sortie opens three branching **Exploration Questlines** inviting the captain to descend into a **Dwarven Underground Sanctuary & Mega-Drill**, enter a **Gigantic Human Imperial Metropolis**, and climb above the clouds to a **High Elven Arcane Floating City**.

## Architectural Blueprints for Key Spaces

### 1. Gigantic Human Imperial Cities (*40K Gothic-Industrial Mixed-Use Hubs*, Totten Ch. 12)
- Interleave **Sky-Spire Bastions, Sovereign Drydock Basilicas, the Administratum Charter Exchange, the Schola Navalis, Physical Mission Boards, and Grand Manufactorums** around continuous gothic concourses so arriving cathedral-battleships become live public spectacle (*Schell Lens #95*; full 30-unique / 20-common building & job catalog in [cities-buildings-and-jobs.md](cities-buildings-and-jobs.md)).
- Assemble gigantic footprints cleanly via **handmade hero districts** (Basilica Plaza, Drydock Quarter, Mooring Citadel) stitched with **modular Jigsaw residential/manufactorum/apiary wards** so chunk generation stays fast on multiplayer servers.

### 2. Dwarven Underground Sanctuary Cities & Mega-Drills (*Compression & Release*, Totten Ch. 7)
- Approach via armored cliffside hangar tunnels (*Narrow Compression*) opening suddenly into cavernous lava-lit vaulted halls (*Grand Prospect Release*) where colossal spinning Create **Mega-Drills** plunge down through terraced forge decks.
- Vertical shaft elevators, overhead brass ammo hoists, and multi-tiered gun foundry galleries celebrate industrial scale and structural rhythm (*Totten Ch. 13*).

### 3. High Elven Arcane Floating Cities (*Layered Oku & Hanging Gardens*, Totten Ch. 7 & Ch. 10)
- Designed as concentric **Layered Walls & *Oku***: outer illuminated docking petals → hanging botanical promenades with *borrowed scenery* (*shakkei*) over the clouds → inner runic crystal prisms → central harmonic lift-core sanctum protected by translucent hex-domes.

### 4. Derelict Boarding Dungeons & Subterranean Ancient Vaults (*Handmade + PCG*, Totten Ch. 11)
- Both drifting sky-wrecks and deep bedrock vaults uncovered by Dwarven drills use a **5-stage Jigsaw Pattern Grammar** (`ENTRY_BREACH` → `TRANSIT_SPINE` with multi-loop *Rhizome* flanks → `HAZARD_NODE` systemic pipe/EMP/turret puzzle → `OKU_THRESHOLD` glass/shield denial reveal → `REWARD_VAULT` Blueprint/crystal core + rapid escape breach).
- Uses **Henry Jenkins's Four Narrative Spaces** (*Evocative* silhouettes, *Staging* arenas, *Embedded* scorch marks/broken drills/frozen escape logs, and *Resource-Providing* salvage).

## Geopolitics, Minor Factions & Named Domains

All three great empires (**The Imperium of Solis-Ferrum**, **The Karaz-Grom Confederation**, and **The Aethel-Vael Dominion**) split into four competing internal power blocs with named capitals, supported by minor regional factions (**Sylvanari Wood Elves**, **Free Human Baronies**, **Dwarven Hill-Holds**, **Cloud-Reaver Corsairs**, and **Stratos-Caravans**) across a three-tier settlement spacing hierarchy—detailed in [empires-politics-and-trade.md](empires-politics-and-trade.md).
