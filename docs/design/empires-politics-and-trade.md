---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — Empires, Minor Factions, Politics, Wars & Trade

## Summary

This document maps Project Neutron's living geopolitical sandbox across **three Great Empires** (each split into **four competing internal power blocs & named capitals**), **five minor regional/frontier branches** (Wood Elves, Free Human Baronies, Small Dwarven Hill-Dwellings, Cloud-Reaver Corsairs, and Stratos-Caravans), a **three-tier settlement spacing hierarchy**, and the **active flashpoint conflicts, trade routes, and Overworld-start exploration quests** binding them together. Designed using [game-design-lenses](../../.agents/skills/game-design-lenses/SKILL.md) (Character Web, Inner Contradiction, Economy, Story Machine) and [level-design-architecture](../../.agents/skills/level-design-architecture/SKILL.md) (Levels of Scale, Lynch Districts, PCG Spacing).

---

## 1. The Three Great Empires & Internal Power Blocs

### A. The Imperium of Solis-Ferrum *(Human — 40K Gothic-Industrial Ground Metropolises, `Y = 63–130`)*
- **Naming Vernacular:** High Gothic & Latinate-Imperial.
- **Core Internal Tension (*The Tithe & Spire Fracture*):** Holding billions safe on the surface requires colossal shipyards, **physical AC6 missile** arsenals, and iron discipline — yet rival power blocs fight fiercely over war-tithes, Syndicate smuggling, and how tightly to shackle sanctioned human crystal magic.

| Power Bloc | Named Capital / Seat | Agenda & Gameplay Role | Internal Friction |
|---|---|---|---|
| **The High Admiralty & *Schola Navalis*** | ***Civitas Bastionis*** *(The Iron-Spire Capital)* | Commands cathedral-battleship fleets, officer academy, Fleet Command commissions, and Strategium war crusades | Clashes with **Gilded Syndicates** over war-tithes; watches **Scholastica Arcana** with militant suspicion |
| **The *Ordo Manufactorum* & *Collegia Ballistica*** | ***Ferrum-Sanctum*** *(Vaulted Munitions Hive-City)* | Runs Grand Manufactorum Basilicas, **physical AC6 missile** & railgun arsenals, and Sovereign Drydock Basilicas | Natural industrial allies with Dwarven Anvil-Lords; resents Admiralty bureaucracy throttling factory quotas |
| **The *Scholastica Arcana*** | ***Vespera-Claustrum*** *(Brass-Caged Arcane Cloister)* | Trains Sanctioned Battle-Mages & Crystal-Binders reverse-engineering Elven magic into rugged shipboard shields & flux cores | Secretly swaps forbidden crystal research with **Lumen-Thaloria** radicals while dodging Admiralty inquisitors |
| **The *Gilded Syndicates*** *(Trade Guilds & Shadow Cartels)* | ***Portus Aurelia*** *(Grand Trade & Apiary Metropolis)* | Controls `Neutron Credits` exchanges, Imperial Honey Apiaries, overland rail-to-sky freight, and rogue charter houses | Rival Syndicates secretly contract **Cloud-Reaver Corsairs** to EMP-raid competitors' convoys |

### B. The Karaz-Grom Confederation *(Dwarven — Runic-Brass Underground Sanctuary Holds, `Y = -64–140`)*
- **Naming Vernacular:** Heavy, anvil-struck runic/Norse mountain craft.
- **Core Internal Tension (*The Great Vein Schism*):** How deep is too deep to bore the colossal underground mega-drills — and should Dwarven holds cling to ancient clan isolation or embrace modern sky-warfare and foreign trade?

| Power Bloc | Named Capital / Seat | Agenda & Gameplay Role | Internal Friction |
|---|---|---|---|
| **The *Deep-Bore Delvers Guild*** | ***Khaz-Vorgrim*** *(The World-Bore Hold)* | Drives colossal underground mega-drills past `Y = -50` into bedrock **Neutron Veins** and cracks **Ancient Vaults** for super-alloys | Clashes fiercely with **Iron Oath-Keepers** over cavern stability; triggers harmonic tremors enraging Elven Ley-Wardens |
| **The *Anvil-Lords of the Great Forge*** | ***Karaz-Brimm*** *(The Magma Cannon-Citadel)* | Guards Dwarven smithing supremacy; casts `380mm–800mm+` multi-barrel & Leviathan cannons; launches dreadnoughts from cliffside blast-hangars | Condemns Delvers' recklessness yet secretly buys their deep tungsten; resents **Amber-Keg** leverage over recoil honey |
| **The *Amber-Keg Hydraulic Guild*** | ***Barak-Gildur*** *(The Cliff-Gate Trade Hold)* | Controls viscous honey-mead fermentation, hydraulic recoil dampers, and lower mountain-pass freight trade with Humans & Elven reformers | Accused by **Oath-Keepers** of selling clan heritage for Human Credits; battles Syndicate price squeezing |
| **The *Iron Oath-Keepers*** | ***Karak-Thrund*** *(The Crown-Peak Flak Bastion)* | Guards alpine skies with rotary flak crowns, keeps ancient blood-grudge ledgers against High Elves, and **halts reckless mega-drilling** | Blocks **Delvers** from unsealing bedrock vaults; heavily taxes **Amber-Keg** foreign caravans |

### C. The Aethel-Vael Dominion *(High Elven — Mystical Arcane Floating Sky-Cities, `Y = 180–320`)*
- **Naming Vernacular:** Flowing, celestial, star-and-aether mystical cadence.
- **Core Internal Tension (*The Sundering Debate*):** As Dwarven mega-drills strain the planetary ley-veins below and Human Manufactorums smoke beneath their clouds, should High Elves seal off the sky in militant purity, strike the surface, or open trade and arcane alliances?

| Power Bloc | Named Capital / Seat | Agenda & Gameplay Role | Internal Friction |
|---|---|---|---|
| **The *Astral Ley-Wardens*** | ***Selen-Aethelis*** *(The Sovereign Ring, `Y = 260–310`)* | Guards the spinning **Ley-Spire Lift-Cores**; enforces strict arcane quarantines; lobbies to **bombard Dwarven Mega-Drills** | Treats **Sylph-Veil Envoys** as traitors; polices the **Collegium** to suppress "forbidden" weapon spells |
| **The *Grand Arcane Collegium*** | ***Lumen-Thaloria*** *(Floating University Archipelago)* | Advances **Arcane Crystal Magic** across three rival schools (*Aegis* shields, *Prism* beams, *Comet* **magical/energy missiles** & EMP) and studies Ancient Derelicts | Radical scholars quietly trade crystal cuts & relic ciphers with **Vespera-Claustrum** (Human Scholastica) behind Ley-Warden backs |
| **The *Solariel Sky-Armada*** | ***Vael-Sorya*** *(Sun-Petal Military Citadel, `Y = 190–230`)* | Projects Elven dominance with sleek hex-shield cruisers & arcane missile wings; crushes Corsairs and deters Imperial fleets climbing above the clouds | Views Collegium mages as ivory-tower theorists, yet quietly depends on **Sylph-Veil** metal imports to keep cruisers flying |
| **The *Sylph-Veil Envoys*** | ***Cael-Miriel*** *(Lower-Cloud Free Spire, `Y = 175–200`)* | Operates the lowest open-docking floating trade port; sells certified Resonant Crystals & cryo-coolant down to Humans and Dwarves | Threatened by **Ley-Warden** lift-core sanctions; squeezed by **Gilded Syndicate** trade wars and targeted by Corsairs |

---

## 2. Minor Factions & Regional Settlements

Minor factions fill the living Overworld, forests, foothills, and mid-sky lanes *between* the great capitals—offering distinct biome aesthetics, specialized craft, and smooth early-to-mid progression:

### A. The *Sylvanari* of the Deep Canopy *(Wood Elves — Giant Forests, Dark Oak & Taiga)*
- **Identity:** Forest-bound kin who **refused to ascend** when the High Elven floating spires rose. They resent High Elven arrogance, Human smoking industry, and Dwarven strip-mining alike while fiercely guarding the Overworld canopy.
- **Iconic Settlements:** ***Thal-Veyra*** *(Great Root-Spire Sanctuary)*, ***Elen-Bough*** *(Hidden Canopy Airship Perch)*, camouflaged treetop watch-perches.
- **Unique Tech & Trade:** Ultra-light **Timber-Weave / Bio-Composite Airframes** (highest agility Sable scouts & boarding skiffs), **Wild Blossom Honey** (ultra-pure organic recoil fluid), **Spore/Pollen Soft-Kill Chaff** (blinds thermal & crystal seekers), and low-signature **Living Sap-Crystals**.

### B. Free Human Baronies & Frontier Charter-Towns *(Plains, Rivers, Coasts, Savanna)*
- **Identity:** Smaller semi-autonomous baronies, river shipyards, and independent agricultural/apiary holds outside the direct shadow of gigantic 40K Imperial Hive-Cathedrals (e.g., ***Valkenmark***, ***Oakhaven Charter***, ***Grimford Keep***).
- **Gameplay Role:** Primary **Level 1–1 Overworld onboarding grounds** (*Totten Ch. 8*) for starter skiffs, affordable rookie crew, and tax-free frontier trade bypassing **Administratum** war-tithes.

### C. Small Dwarven Hill-Holds & Prospector Dwellings *(Foothills, Stony Peaks, Ravines & Caves)*
- **Identity:** Minor surface-edge clan-halls, remote rotary drill-camps, cliff smithies, and alpine toll-keeps (e.g., ***Grim-Delve***, ***Copper-Crag***, ***Stout-Anvil Outpost***).
- **Gameplay Role:** Vital mountain **field-repair & emergency rearm stops**, starter `100mm–203mm` naval gun suppliers, and early defense/cave-in contracts hinting at deep Ancient Vaults.

### D. Frontier Sky-Wildcards *(Mid-Sky & Uncharted Horizons, `Y = 120–190`)*
- **The *Cloud-Reaver Corsairs*:** Mixed-race outlaws (exiled Dwarven gunsmiths, rogue Elven crystal-splicers, Human privateers) nested inside hollowed cloud-rocks (***Rust-Perch***, ***Drift-Cove***, ***Gale-Maw***) — specializing in EMP ambushers, black-market fences, and stolen hybrid blueprints.
- **The *Stratos-Caravans*:** Wandering neutral sky-nomad salvage barges and trade flotillas drifting between minor settlements and battle graveyards, selling **Ancient Vault charts**, odd hybrid fittings, and cross-empire rumors.

---

## 3. Three-Tier Settlement Spacing Hierarchy (*Totten Ch. 11 & `D-008`*)

| Tier | Typical Spacing | Settlement Types | Gameplay Function |
|---|---|---|---|
| **Tier 1 — Camps, Pylons & Hamlets** | `300–600` blocks | Dwarven Prospector Drill-Camps, Human Apiary Hamlets, Sylvanari Bough-Perches, Mid-Sky Refuel Pylons | Frequent early exploration discoveries, emergency refuel/repair, starter side jobs |
| **Tier 2 — Minor Domains & Provincial Towns** | `800–1,400` blocks | Sylvanari Canopy Sanctuaries, Free Human Baronies, Dwarven Hill-Holds, Cloud-Reaver Havens, Elven Outer Spires | Mid-game trade hubs, minor-faction specialties (stealth hulls, spore chaff, tax-free markets) |
| **Tier 3 — Great Empire Capitals** | `1,800–3,200` blocks | ***Civitas Bastionis***, ***Ferrum-Sanctum***, ***Portus Aurelia***, ***Karaz-Brimm***, ***Khaz-Vorgrim***, ***Selen-Aethelis***, ***Lumen-Thaloria*** | Horizon-defining *Architectural Weenies*, Academies/Collegiums, Great Forges, Drydock Basilicas, endgame politics |

---

## 4. Active Flashpoint Wars, Vertical Trade & Exploration Quests

### Three Active Cross-Empire Flashpoints
1. **The Harmonic Bore Crisis *(Hot Border Conflict)*:** ***Khaz-Vorgrim*** mega-drills shake the ley-veins → ***Selen-Aethelis*** Ley-Wardens & ***Vael-Sorya*** sky-lancers launch surgical **magical-missile** strikes on cliffside drill-heads → ***Karak-Thrund*** Oath-Keepers answer with `800mm` flak & Leviathan sieges.
2. **The Forbidden Crystal Circuit *(Espionage & Smuggling)*:** ***Vespera-Claustrum*** (Human Scholastica) + ***Lumen-Thaloria*** radicals + ***Portus Aurelia*** Syndicates run covert mid-sky swaps of high-purity crystal cuts and Ancient Vault cipher-plates while **Ley-Warden** patrols and **Imperial Customs Marshals** hunt smugglers.
3. **The Cloud-Lane Trade Wars *(Convoy Escort & Piracy)*:** Rival ***Portus Aurelia*** Syndicates quietly bankroll **Cloud-Reaver Corsairs** to EMP-cripple competitors' bulk freighters hauling honey, steel, and crystals between ***Barak-Gildur***, ***Cael-Miriel***, and Human ports.

### Four Major Vertical Trade Corridors (Physical Create Cargo)
- **The Amber-Iron Spine:** *Portus Aurelia* / Free Baronies (Industrial Honey & Grain) ↔ *Barak-Gildur* & *Karaz-Brimm* (Tungsten, Neutron Gears & Heavy Cannon Barrels).
- **The Cloud-Ascent Stair:** *Portus Aurelia* & *Ferrum-Sanctum* (Refined Metals, Supplies & Charter Credits) ↕ *Cael-Miriel* (Certified Resonant Crystals, Focusing Lenses & Cryo-Coolant).
- **The Canopy Run:** *Thal-Veyra* (Sylvanari Timber-Weave Frames, Wild Blossom Honey & Spore Chaff) ↔ Free Human Baronies & Border Outposts (Quiet, low-tariff frontier smuggling).
- **The Deep-Core & Graveyard Salvage Loop:** Mid-sky Battle Derelicts & Bedrock Ancient Vaults → *Imperial Cartography Bureau*, *Lumen-Thaloria*, *Khaz-Vorgrim*, or *Cloud-Reaver* black markets.

### Regular Overworld Start → Cross-Empire Exploration Questlines
Players spawn normally in the Overworld with **zero forced faction lock**. After repairing/launching their first skiff at a nearby Free Human Barony or Frontier Port, three open **Exploration Questlines** unlock in parallel:
1. **Call of the Iron Spires *(Imperium)*:** Escort a honey rail-convoy into ***Portus Aurelia*** or ***Civitas Bastionis***, earn a Charter License, and choose whether to climb the ranks of the *Schola Navalis*, *Ordo Manufactorum*, *Scholastica Arcana*, or *Gilded Syndicates*.
2. **Echoes Beneath the Peaks *(Karaz-Grom)*:** Rescue a besieged Dwarven Prospector Drill-Camp, win safe passage through the armored cliffside blast-gates of ***Barak-Gildur*** / ***Karaz-Brimm***, and witness the colossal ***Khaz-Vorgrim*** mega-drill firsthand.
3. **Ascent Above the Clouds *(Aethel-Vael & Sylvanari)*:** Trade with a hidden **Sylvanari** canopy village for lightweight airframes or cryo-insulated seals, pierce the cloud ceiling to dock at ***Cael-Miriel***, and earn scholarly patronage at ***Lumen-Thaloria*** (while navigating Ley-Warden suspicion).

## Invariants

- Players can hold independent **per-bloc reputation** (not just one monolithic empire score), enabling internal political maneuvering, double-agent smuggling, and hybrid flagship builds combining Dwarven cannons, Human physical AC6 missiles, Wood Elf stealth frames, and High Elven arcane shields.
- All dynamic border skirmishes, regional market swings, and Tier 1–3 settlement caps remain **server-authoritative and configurable** (`D-004`, `D-008`).
