---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — Empire Signatures, Cities, Buildings & NPC Jobs

## Summary

This catalog defines the architectural landmarks, **30 Empire-Unique Buildings** (10 per empire), **20 Shared Common Buildings**, and **NPC Civic & Ship Crew Jobs** powering Project Neutron's three-altitude world ([level-design-and-lore.md](level-design-and-lore.md), [empires-politics-and-trade.md](empires-politics-and-trade.md), [world-and-gameloop.md](world-and-gameloop.md)). Every structure is authored as a functional gameplay pattern under [level-design-architecture](../../.agents/skills/level-design-architecture/SKILL.md) and [game-design-lenses](../../.agents/skills/game-design-lenses/SKILL.md).

## Empire Signatures & Ordnance Specialization

| Empire | Altitude & Aesthetic | Hero Centerpieces (*Architectural Weenies*) | Signature Ordnance & Tech |
|---|---|---|---|
| **Karaz-Grom Confederation** *(Dwarven Forge-Holds)* | Mountains & Depths (`Y = -64–140`) · Subterranean stone/brass cathedrals, magma channels, giant Create gear-shafts | **Colossal Underground Mega-Drill**, **Great Magma Cannon-Forge**, **Cliffside Dreadnought Blast-Hangars** | `380mm–800mm+` **Multi-Barrel & Leviathan Super-Cannons**, heavy armor belts, honey-viscous recoil dampers, Neutron Gears, rotary flak |
| **Imperium of Solis-Ferrum** *(Human — 40K Gothic-Industrial)* | Overworld Surface (`Y = 63–130`) · **40K Gothic-Industrial** cathedral-fortress hive cities, flying buttresses, smoking Manufactorums, Mooring Spires, brass-caged Arcane Cloisters | **Schola Navalis (Imperial Fleet Academy)**, **Sovereign Drydock Basilica**, **Scholastica Arcana (Human Magic Academy)**, **Syndicate Charter Exchange** | **Physical AC6 Missile Salvos** (rocket-propelled kinetic, HE, VLS, split-cluster & bunker-buster pods), railguns, rail-fed autocannons, CIWS, **On-The-Fly Munitions Workshops**, sanctioned brass-bound crystal magic |
| **Aethel-Vael Dominion** *(High Elven Arcane)* | High Sky (`Y = 180–320`) · Radiant white marble/gold floating cities, glowing cyan runic lift-rings, hanging gardens | **Grand Arcane Collegium (Sky-University)**, **Ley-Spire Lift-Core Sanctum**, **Astral Prism Observatory** | **Arcane / Magical Energy Missiles** (crystal-cast curving plasma & harmonic bolts), overlapping **Arcane Hex-Shields**, spell-prism continuous **Crystal Beams**, precision EMP |

---

## 10 Unique Signature Buildings per Empire (30 Total)

### A. Dwarven Forge-Holds (10 Unique)
1. **Colossal Underground Mega-Drill Rig:** Multi-story spinning Create bore-shaft descending through the cavern city into tungsten and deep Neutron Veins, ringed by service catwalks and vertical ore hoists.
2. **Great Magma Cannon-Forge:** Volcanic foundry casting `380mm–800mm+` multi-barrel & Leviathan super-cannon segments in molten alloy troughs.
3. **Cliffside Dreadnought Blast-Hangar:** Armored tunnel carved through sheer alpine rock with geared blast-doors launching heavy dreadnoughts directly into mountain skies.
4. **Mead-Honey Hydraulic Vatworks:** Pressurized amber cistern halls refining viscous industrial honey for recoil dampers and hydraulic torque converters.
5. **Hall of Master Gears (Torque Citadel):** Monumental clockwork transmission spire distributing high-torque Create SU/RPM down vertical shafts across the hold.
6. **Deep-Core Seismograph & Veins Watch:** Subterranean monitoring chamber tracking Ley-Vein pressure, harmonic tremors, and deep Ancient Vault breakthroughs.
7. **Rune-Iron Armor Mill:** Heavy rolling presses forging layered composite hull plates and EMP-hardened Exo-Armor chassis.
8. **Grand Subterranean Rail & Hoist Terminus:** Chain-lift and deep-earth Create train hub hauling bulk ore from lower drill shafts up to cliffside loading bays.
9. **Oath-Vault & Ancestor Hall:** Stone sanctuary storing clan ledgers, grudge-bounties, heirloom Leviathan Blueprints, and empire treaties.
10. **Flak Bastion Watch-Crown:** Mountain-crest outer battery bristling with rotary CIWS/flak curtains protecting cliff hangar approaches.

### B. High Elven Arcane Dominion (10 Unique)
1. **Grand Arcane Collegium (Sky-University):** Tiered white-marble university with lecture rotunda, harmonic labs, and floating outdoor spell-ring test arenas unlocking advanced arcane crystal tiers.
2. **Ley-Spire Lift-Core Sanctum:** Sacred *Oku* inner chamber housing the colossal spinning runic crystal rings sustaining the floating city's buoyancy.
3. **Astral Prism Observatory:** Domed crystal telescope & lens spire calibrating long-range wireless power beams and scanning high-sky derelicts.
4. **Resonant Crystal Conservatory:** Sunlit hanging-garden greenhouses cultivating high-purity, frequency-tuned Resonant Crystals from raw geodes.
5. **Aegis Spire (Civic Hex-Dome Generator):** Towering runic pylon projecting the shimmering city-wide arcane energy shield dome over the floating archipelago.
6. **Spell-Lens & Beam Calibration Cloister:** Precision optical sanctum cutting focusing lenses, prisms, splitters, and continuous Crystal Beam emitters.
7. **Arcane Missile & Plasma Atelier:** Spell-forging studio binding volatile crystal resonance into curving **Magical / Energy Missiles** and arcane EMP surges.
8. **Cryo-Cloud Condenser Spire:** High-altitude tower condensing sub-zero cloud vapor into ultra-pure cryogenic coolant for beams and reactors.
9. **Sun-Petal Airship Pavilion:** Sculpted cantilevered marble docking petals jutting over the cloud deck for sleek Elven cruisers and envoy ships.
10. **Hall of Harmonic Concord (Archon Spire):** Council spire where rival Arcane Schools debate ley-vein quotas, Dwarven drill sanctions, and relic recovery quests.

### C. Human Imperium — 40K Gothic-Industrial (10 Unique)
1. **The Schola Navalis (Imperial Fleet & War Academy):** Monumental gothic cloister-fortress with holographic war-tables and proving grounds; trains officers and unlocks higher **AI Fleet Command** tiers, formations, and Imperial Commissions.
2. **The Scholastica Arcana (Imperial Arcane & Crystal Academy):** Brass-ribbed gothic spire wrapped in heavy Faraday grounding cages where **Sanctioned Human Battle-Mages & Crystal-Binders** reverse-engineer High Elven arcane magic into rugged, regulated shipboard shields, flux cores, and runic wards.
3. **The Grand Manufactorum Basilica (Munitions Cathedral):** Vaulted smoke-crowned assembly hall packed with Create presses, overhead brass ammo-rails, and automated shell & **physical missile** warhead lines.
4. **The Sovereign Drydock Basilica (Blueprint Shipyard):** Colossal gothic-arched open-air gantry cathedral projecting full-scale holographic **Neutron Blueprints** to fabricate armored Imperial cruisers and battleships.
5. **The Sky-Spire Bastion & Freight Concourse (Airship Mooring Citadel):** Soaring buttressed stone-and-brass spires rising above the ground metropolis, linking overland Create freight rail viaducts directly to mid-air capital-ship mooring berths and cargo lifts.
6. **The Syndicate Charter Exchange (Trade Guilds & Merchant Cartel Hall):** Colossal domed trading floor and shadow-contract bourse run by rival **Merchant Syndicates & Trade Guilds** — governing `Neutron Credits`, trade charters, convoy insurance, honey/alloy arbitrage, and lucrative gray-market commissions.
7. **The Collegia Ballistica (Physical Missile & Railgun Foundry):** Sanctified Imperial weapons institute advancing multi-lock **physical AC6 missile pods** (VLS, split-cluster, HE, kinetic, bunker-buster), electromagnetic railguns, and automated CIWS fire-control.
8. **The High Admiralty Strategium (Sector War-Room):** Stained-glass fortress spire displaying live sector maps of empire wars, Corsair raids, and derelict drifts — issuing high-tier Bounty, Siege, and Escort Crusades.
9. **The Imperial Apiary Conservatories (Bio-Fluid Tithe Estates):** Vast iron-and-glass gothic domed estates producing and refining industrial honey at continental scale for Imperial dampers and Dwarven trade pacts.
10. **The Basilica of Charters & Envoys:** Monumental diplomatic court hosting rival Human Merchant Syndicates, Dwarven Forge-Ambassadors, and High Elven Arcane Legates for treaties, tariffs, and cross-empire exploration charters.

---

## 20 Common Buildings (Shared Urban Backbone)

Every capital and provincial city across all three empires draws from these **20 functional civic patterns**, automatically styled in each empire's architectural vernacular via Jigsaw PCG (*Totten Ch. 11–12*):

### Commerce, Docks & Logistics (1–7)
1. **Docking Berth / Landing Apron:** Standardized skiff, cruiser, and freighter pads with cargo cranes.
2. **Refuel & Rearm Pylon Station:** Pressurized hoses pumping honey/cryo coolant, charging flux banks, and restocking ammo/missile magazines directly into docked craft.
3. **Commodity Market Plaza / Bazaar:** Open-air Jane Jacobs square with diegetic 3D **Trade Ledgers** (`D-016`) and live regional supply/demand stalls.
4. **Contract & Bounty Board Pavilion:** Physical pinned-parchment board for escort, salvage, mining, and bounty contracts.
5. **Cargo Warehouse & Freight Vault:** Create-integrated storage silos and crate-loading bays for bulk haulers.
6. **Drydock Repair Slipway:** Scaffolding and mechanical repair arms patching hull breaches and replacing blown barrels/pipes.
7. **Customs & Tariff Gatehouse:** Checkpoints scanning cargo manifests (creating smuggling risk/reward for Corsairs).

### Industry, Crafting & Power (8–13)
8. **Local Munitions Press & Shell Shop:** Walk-up Tier 2 **Munitions Workbench** (`D-016`) for forging custom shell and rocket batches on demand.
9. **Local Crystal & Flux Substation:** Town-level generator and capacitor bank recharging Exo-Armor backtanks and docked ships.
10. **Blacksmith / Mechanical Parts Workshop:** Forges Create gears, shafts, brass casings, and replacement turret bearings.
11. **Fluid Cistern & Pump House:** Stores and pumps water, steam, honey, and cryo coolants across city districts.
12. **Reactor Inspection & Safety Shed:** Diegetic **Reactor Console** maintenance station stocking control rods and bypass valves.
13. **Salvage Scrapyard & Disassembly Yard:** Buys battle-damaged wrecks and stripped components for alloys and Credits.

### Social, Crew & Civic Life (14–20)
14. **Crew Tavern / Skyfarer's Hall:** Social hub where captains hire NPC **Gunners, Engineers, Pilots, and Boarders** and hear derelict rumors.
15. **Exo-Armor & Personal Armory Outfitter:** Sells and upgrades Crystal-Weave Exo-Armor, thruster packs, and boarding tools.
16. **Garrison Barracks & City Watch Post:** Houses defense patrols, flak crews, and bounty officers.
17. **Domain Seat / Governor's Hall:** Local lord/thane/archon seat governing domain standing, taxes, and provincial quests.
18. **Mixed-Use Craft & Residential Quarters:** Multi-story housing above ground-floor shops giving cities warm human/dwarven/elven scale.
19. **Medicae / Crew Recovery Hall:** Respawn rally point and crew recovery post after rough sorties.
20. **Navigation Beacon / Signal Spire:** Tall luminous landmark guiding ships safely through clouds, fog, or mountain passes.

---

## NPC Jobs & Hireable Ship Crew Roles

### City & Civic Professions (12 Core Roles)
- **Arch-Shipwright / Blueprint Master:** Operates Blueprint Shipyards, prices ship assembly, and offers structural upgrade quests.
- **Syndicate Broker & Trade-Guild Factor:** Runs the **Syndicate Charter Exchange** & market plazas, manipulates regional price spreads, issues high-risk merchant charters, and quietly brokers gray-market smuggling or rival-convoy sabotage.
- **Manufactorum Artificer / Munitions Smith:** Runs shell/missile presses and Exo-Armor outfitters; unlocks custom warhead recipes.
- **Harbormaster & Dockhand:** Guides craft onto berths, runs refuel/rearm lines, collects docking tariffs, and alerts captains to nearby raids.
- **Empire Resource Specialists:** *Dwarven Mega-Drill Operator & Ore-Master*, *Human Imperial Apiarist & Honey-Refiner*, *High Elven Arcane Crystal Cultivator*.
- **Institution Mentors:** *Dwarven Forge-Master*, *Human Schola Commandant*, *Imperial Scholastica Magister* (sanctioned human crystal magic), and *High Elven Collegium Arch-Mage* — unlock higher tech tiers and exploration quests.
- **Salvage Appraiser & Cartographer:** Buys wrecks/relics and sells charts to drifting derelicts and deep Ancient Vaults.
- **Customs Marshal / City Guard:** Patrols docks, mans civic flak/shield pylons, and flags contraband or unlicensed arcane smuggling.
- **Black-Market Fence (Corsair Underworld):** Buys stolen empire goods, fences hybrid blueprints, and clears bounties for a steep cut.

### Hireable Ship & Fleet Crew Roles (6 Core Roles + Empire Elite Specialists)

| Core Crew Role | Shipboard Function (Rust AI + Physical Deck Action) | Empire Elite Specialist |
|---|---|---|
| **Turret Gunner** | Slews naval cannons, railguns, and CIWS; leads moving craft; executes synchronized or ripple volleys | **Dwarven Siege-Gunner** (faster `380mm–800mm+` reload & recoil recovery) / **Human Ordnance Master** (tighter synchronized broadsides & physical missile salvo timing) |
| **Deck Engineer** | Hauls ammo crates & missile reloads to breeches, cranks honey/cryo valves, patches pipe leaks & hull breaches | **Dwarven Forge-Wright** (rapid emergency armor & pipe repair under fire) |
| **Munitions Operator** | Runs shipboard Create **Munitions Workshops**, switching shell & physical rocket warhead types mid-battle | **Human Manufactorum Artificer** (higher press speed & lower brass/propellant waste) |
| **Shield & Flux Resonator** | Balances reactor output, angles hex-shield panels toward incoming fire, guides arcane energy missiles & EMP recovery | **High Elven Arcane Weaver** (peak arcane shield recharge, Crystal Beam focus & magical missiles) / **Human Sanctioned Crystal-Binder** (rugged brass-bound shield overdrive & faster EMP reboot) |
| **Helmsman / Pilot** | Flies escorts, freighters, or flagships in formation, broadside orbit, or evasive maneuvers | **Human Imperial Fleet Ace** (tighter multi-ship formation discipline & salvo evasion) |
| **Marine / Boarder** | Equips Crystal-Weave Exo-Armor to defend decks or assault EMP-disabled derelicts | **Human Exo-Vanguard** (heavy breach defense) / **Frontier Corsair Raider** (faster salvage extraction) |

## Invariants

- Every city hubs its primary docking berths, Market Plaza, Mission Board, and Shipyard along continuous **Jane Jacobs sightlines** (`30–60` block core concourse loop) so arriving ships stay live public spectacle.
- Major capitals combine handmade hero landmarks with modular Jigsaw common districts and enforce server-configurable entity/NPC caps (`D-008`).
