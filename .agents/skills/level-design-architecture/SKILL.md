---
name: level-design-architecture
description: Architectural level-design, spatial composition, sandbox city-building, Prospect & Refuge combat geometry, onboarding, environmental storytelling, handmade+PCG pattern grammar, social-hub, and spatial-audio methodology distilled from Christopher W. Totten's An Architectural Approach to Level Design (2nd Ed., all 13 chapters). Use when designing or auditing Project Neutron Sky-Cities, Refuel Stations, Derelict Boarding Dungeons, sky-island regions, Level 1-1 onboarding, or ship interiors.
---

# Level Design Architecture (Christopher W. Totten — Full 13-Chapter Framework)

Use this skill to design, block out, and audit any playable 3D space in Project Neutron — from floating **Sky-Cities** and **Refuel/Rearm Stations** to **Derelict Boarding Dungeons**, **Sky-Island Biomes**, **Level 1–1 Onboarding Docks**, and **Create: Aeronautics warship interiors**. Keep this file as the operational router; read the targeted reference files below for full architectural theory and voxel metrics.

## When to use

- Designing **sandbox sky regions, trade corridors, altitude zones, or landmark placement**.
- Laying out **Sky-Cities, docking berths, markets, shipyards, or player outpost hubs** for multiplayer social flow.
- Authoring **Derelict Boarding Dungeons, fortress interiors, or procedural Jigsaw room sets**.
- Building **Level 1–1 onboarding / first sortie** experiences without text-wall tutorials.
- Auditing **sightlines, cover, verticality, rewards, environmental storytelling, or spatial audio**.
- Pair with [game-design-lenses](../game-design-lenses/SKILL.md) whenever game loops, economies, faction character webs, or balance tables are involved.

## Project Neutron Grounding

Anchor every spatial plan to:
- [vision.md](../../../docs/design/vision.md) — Exo-Armor boarding, directional/bubble shields, modular big cannons, ammo rails, and `D-016` diegetic workstations.
- [world-and-gameloop.md](../../../docs/design/world-and-gameloop.md) — Sky-Cities, Refuel Pylons, salvage derelicts, factions, and AI fleet engagements.
- [architecture.md](../../../docs/design/architecture.md) — Sable sub-level parity (`D-001`), server entity/derelict caps (`D-008`), and voxel/chunk sightline realities.

## Reference Library (All 13 Chapters + Minecraft/Sable Metrics)

Read only the slices relevant to the current spatial task (all capped under 15 KB):

| Focus Area | Chapters | Reference |
|---|---|---|
| Vitruvian Triad, Architectural History, Drawing/Maps, Metrics, Parti, Scaffolding, 4-Step Pacing, Modularity | Ch. 1–3 | [01-history-drawing-workflows.md](references/01-history-drawing-workflows.md) |
| Figure–Ground, Molecule/Hub/Sandbox, Lynch's 5 Elements, Environment Art Teaching, Prospect & Refuge, Shadow, Height | Ch. 4–6 | [02-gamespaces-art-danger.md](references/02-gamespaces-art-danger.md) |
| Reward Vaults/Vistas, Denial/Zen Views/Oku, Rod of Many Parts, Level 1–1 Onboarding, Jenkins's 4 Narrative Spaces | Ch. 7–9 | [03-rewards-onboarding-storytelling.md](references/03-rewards-onboarding-storytelling.md) |
| Possibility Spaces, Miniature/Japanese Gardens, Degenerative Design, Handmade+PCG Patterns, Jane Jacobs Hubs, Sound & Rhythm | Ch. 10–13 | [04-possibility-pcg-social-sound.md](references/04-possibility-pcg-social-sound.md) |
| Minecraft 1.21.1 + Create: Aeronautics / Sable Voxel Metrics, Clearances, Landmarks & Jigsaw Room Grammar | Project Neutron | [05-minecraft-sable-spatial-metrics.md](references/05-minecraft-sable-spatial-metrics.md) |

## Spatial Design & Audit Procedure

Execute these 6 passes when designing or reviewing any Project Neutron structure, biome, hub, or ship interior:

### 1. Define the Parti, Vitruvian Triad & Core-Mechanic Form (Ch. 1–3)
- Write a one-sentence **Level Design Parti** (central spatial thesis — e.g., *"A tiered brass drydock where arriving warships pass directly over an open trade square"*).
- Check the **Vitruvian Triad**: *Functional Requirements* (fits Create/Sable docking, ammo loading, and Exo-Armor clearances), *Usability* (effortless navigation under fire without waypoint spam), and *Delight* (dramatic silhouettes, framed vistas, tactile craft).
- Let **Form Follow Core Mechanics**: scale corridors, bays, and combat arenas directly from player speed, Exo-Armor thrust arcs, turret traverse sweeps, and cannon range ([05-minecraft-sable-spatial-metrics.md](references/05-minecraft-sable-spatial-metrics.md)).
- Pace encounters with the **4-Step Method (Nintendo Power)**: *Introduce Safely → Develop → Twist → Climax*.

### 2. Map Macro Topology & Kevin Lynch's 5 Sandbox Elements (Ch. 4)
- Classify the space's structural topology: *Molecule* (nodes & edges), *Hub*, *Rhizome* (multi-path tactical arena), or *Sandbox*.
- For any open sky sector or Sky-City, explicitly specify all five **Lynch Elements**:
  - **Landmarks (*Architectural Weenies*):** Distinct silhouettes legible at 300–500 blocks.
  - **Paths:** Buoy-lit trade lanes, cloud canyons, gantry walkways, and boarding ramps.
  - **Nodes:** Docking plazas, refuel pylons, crossroad intersections, salvage wrecks.
  - **Edges:** Altitude freeze ceiling, low Flux Storm valley floor, cliff/dome walls.
  - **Districts:** Unmistakable faction material/color vernaculars and risk bands.

### 3. Sculpt Danger, Sightlines & Rewards (Ch. 5–7)
- Teach mechanics silently via **Environment Art** (Montessori/Constructivist affordances, color contrast, framing, Rule of Thirds, and **Memory Palaces** balancing *Certainty, Uncertainty, and Risk*).
- Build thrilling combat spaces using **Prospect & Refuge**: alternate tight sheltered cover (*Refuge* — armored bulkheads, cloud cover, island arches) with sweeping exposed sightlines (*Prospect* — open flight decks, cannon fire lanes, abyssal drops) and clear **Secondary Refuges** so players keep pushing forward.
- Use **Loving & Hating Height** intentionally: verticality is Project Neutron's signature advantage (diving bombers, dorsal gun turrets, mid-air Exo-Armor boarding, abyssal dread below broken hulls).
- Amplify excitement through **Denial, Zen Views & Oku** (layered walls/glass revealing the glowing reactor or Blueprint Vault *before* players unlock the path inside). Mix **Reward Vaults**, **Rewarding Vistas**, **Meditative Spaces**, and **Narrative Stages**.

### 4. Engineer Level 1–1 Onboarding & Environmental Storytelling (Ch. 8–9)
- For starter zones and new-mechanic introductions, combine **Architectural Arrival** + **Interactive Arrival**, crisp **Portals/Thresholds**, and **Demonstrative / Illustrative / Associative Advertising** so players learn by doing in 4 steps with zero text walls.
- Apply **Henry Jenkins's Four Narrative Spaces**:
  - *Evocative* (evokes sky-naval craft immediately),
  - *Staging* (a theatre for player-created broadsides and rescues),
  - *Embedded* (scorch marks, spilled honey tanks, snapped chains, logbooks telling what happened),
  - *Resource-Providing* (props/blueprints/salvage feeding player-invented stories).
- Match **Materiality** to faction identity and dramatic progression (weathered timber/copper → riveted brass/steel → pristine cyan-lit limestone → scarred deepslate/obsidian).

### 5. Blend Handmade Craft with Procedural Generation (Ch. 10–11)
- Avoid **Degenerative Design** (dominant safe corners, uncontested spawn sniping, repetitive flat voxel cubes). Guarantee **Intelligible Choice** and clear **Overviews & Tours** (*Miniature Garden Aesthetic*).
- For Minecraft worldgen (derelicts, sky-islands, outposts, cities), apply **Christopher Alexander's Pattern Languages**: author **handmade spatial scenes as patterns** (Entry Breach, Conduit Refuge, Oku Bulkhead, Reactor Vault) and let Jigsaw/graph PCG stitch them with strict orientation, clearance, and pacing rules.

### 6. Design Social Hubs & Spatial Rhythm (Ch. 12–13)
- Build multiplayer Sky-Cities and stations as **Jane Jacobs Mixed-Use Emergent Neighborhoods**: interleave docking berths, markets, mission boards, foundries, and shipyards along overlapping pedestrian/flight sightlines so players cross paths organically and watch each other's ships arrive (*Spawn Points, Quest Hubs & Hometowns*).
- Layer **Structural Rhythm & Spatial Audio** (Ch. 13): alternate tight/wide architectural rhythms and pair spaces with distinct 2D ambient soundscapes and 3D localized audio cues (hissing coolant, turret gears, shield hum, distant flak) that act as gameplay feedback and narrative indicators.

## Problem-to-Chapter Quick Router

| Spatial Symptom | Primary Totten Chapters |
|---|---|
| Sky world feels empty or players get lost | Ch. 4 (Lynch 5 Elements, Weenies), Ch. 10 (Overviews & Tours) |
| Boarding combat feels flat or campy | Ch. 6 (Prospect & Refuge, Height, Shadow), Ch. 10 (Degenerative Design) |
| Rewards / loot rooms feel anti-climactic | Ch. 7 (Denial, Zen Views, Oku, Rewarding Vistas) |
| New players don't understand mechanics | Ch. 3 (4-Step Pacing), Ch. 5 (Montessori/Symbols), Ch. 8 (Level 1–1 & Advertising) |
| Derelicts / cities feel lifeless or generic | Ch. 1 (Vernacular), Ch. 9 (Jenkins 4 Narrative Spaces, Materiality), Ch. 11 (Handmade+PCG Patterns) |
| Multiplayer hubs feel dead or scattered | Ch. 4 (Hubs), Ch. 12 (Jane Jacobs Mixed-Use, Spawn & Quest Hubs, Hometowns) |
| Battles or spaces lack dramatic cadence | Ch. 3 (Pacing), Ch. 9 (Dramatic Arc), Ch. 13 (Rhythm, 2D/3D Sound) |

## Output Format for Spatial Reviews

When designing or auditing a space with this skill, deliver:
1. **Level Design Parti & Vitruvian Check** (function, usability, delight).
2. **Spatial Diagram / Topology** (ASCII plan/section or Molecule node-edge graph + Lynch 5 Elements).
3. **Prospect/Refuge, Pacing & Oku Beats** (4-step cadence + sightline/denial moments).
4. **Jenkins Narrative & Materiality Spec** (faction palette + embedded storytelling props).
5. **Voxel Metrics & PCG/Sable Constraints** (exact block clearances, Jigsaw pattern rules, server caps).
