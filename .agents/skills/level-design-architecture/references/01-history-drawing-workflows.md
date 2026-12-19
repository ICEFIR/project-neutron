# Ch. 1–3: Architectural History, Drawing & Level Design Workflows

Distilled from Christopher W. Totten, *An Architectural Approach to Level Design (2nd Ed.)*, Chapters 1–3.

## Ch. 1 — A Brief History of Architecture and Level Design
- **Breaking the Rules Intelligently:** Know classical spatial principles deeply so every rule you bend serves deliberate player emotion.
- **The Vitruvian Triad (Elements of Architecture & Level Design):**
  1. **Functional Requirements (*Firmitas*):** Structural integrity and mechanical fitness — does the space physically support movement, docking, firing arcs, and simulation rules?
  2. **Usability (*Utilitas*):** Intuitive spatial flow — can players read affordances, exits, threats, and workstations effortlessly without fighting geometry?
  3. **Delight (*Venustas*):** Emotional awe, beauty, rhythm, and memorable atmosphere.
- **Architectural Sight Lines & Historical Spatial Archetypes:**
  - *Ancient Mesopotamia:* Ziggurats and monumental verticality representing cosmic hierarchy (great basis for towering Sky-City administrative spires).
  - *Ancient Egypt:* Axial processions, pylons, and dramatic light-to-dark compression leading to sacred inner chambers (great for High Elven arcane crystal sanctums & subterranean Dwarven vaults).
  - *Ancient Greece:* Spatial/symbolic acropolis siting — landmarks positioned along oblique walking approaches so monumental silhouettes reveal themselves in 3/4 view (ideal for Sky-Island approach arcs!).
  - *Indian, Southeast Asian & East Asian Architecture:* Representational cosmic mandalas, courtyard layering, borrowed scenery, and axial thresholds.
  - *Roman Architecture:* Engineered linear experiences, vaults, aqueducts, and grand public civic forums (ideal for gigantic Human surface cities, airship mooring plazas, and shipyards).
  - *Medieval & Islamic Architecture:* Symbolic verticality, defensive curtain walls, courtyard geometry, light filtering through screens, and labyrinthine craft quarters (ideal for Dwarven mountain-carved holds and Human walled trade quarters).
  - *Renaissance:* Return to human-centered proportions and geometric perspective framing.
  - *Material Revolutions & Modernism:* Exposed iron/steel trusses, cantilevered glass spans, and structural honesty where engineering *is* the ornament — the exact aesthetic DNA of Create + Project Neutron!
- **Ways of Seeing for Level Design:** Read every real building and game level for sightlines, threshold compression/expansion, material signals, and emotional pacing.

## Ch. 2 — Drawing for Level Designers
- **Three Core Level Design Goals:**
  1. **Adjusting Player Behavior:** Steer speed, gaze, combat distance, and risk-taking through geometry before scripts.
  2. **Transmitting Meaning:** Communicate faction identity, history, danger, and function visually.
  3. **Augmentation of Space:** Transform empty volume into emotionally charged gameplay arena.
- **Five Architectural Drawing Views (Use Before Building Voxels!):**
  1. **Plan:** Top-down horizontal slice (layout, circulation, flanking loops, docking berth spacing).
  2. **Section:** Vertical cutaway (crucial for Minecraft & airships! Reveals deck stacking, vertical ammo hoists, boarding heights, and altitude bands).
  3. **Elevation:** Flat exterior facade (verifies silhouette, landmark readability, and faction vernacular).
  4. **Axonometric / Isometric:** Scaled 3D diagram showing multi-level connections clearly.
  5. **Perspective:** Player-eye-level framing (verifies sightlines, Vista reveals, and focal hierarchy).
- **Level Design Notation Methods:**
  - **Proximity Diagrams (Bubble Diagrams):** Map which zones *must* touch (e.g., Drydock Berth ↔ Trade Plaza ↔ Mission Board ↔ Shipyard) before fixing block shapes.
  - **Concept Diagrams:** Sketch dramatic arcs, sun/light axes, and faction sightline hierarchy.
  - **Game-Mapping & Flow Charts:** Track critical path, optional side loops, stealth/boarding flanks, and chokepoints.
  - **Mark Brown's *Boss Keys* Dependency Graphs:** Map key/lock, tool/blueprint, and clearance progression cleanly so players never hit dead ends or meaningless backtracking.
- **Digital Grayboxing:** Block out spaces in coarse placeholder wool/stone primitives first to test sightlines, flight clearances, and pacing before spending hours detailing trim.

## Ch. 3 — Level Design Workflows
- **Form Follows Function — Form Follows Core Mechanics:**
  - Measure player movement speed, jump/Exo-Armor thrust height, turret depression/elevation limits, beam range, and Sable ship turning radii *first*, then derive room/bay dimensions mathematically from those metrics.
- **Level Progression with Scaffolding Mechanisms:**
  - Teach complex systems by stacking simple physical building blocks, gradually removing training wheels as players demonstrate competence.
- **The Level Design Parti:**
  - Borrowed from classical architecture: a single, crisp **organizing diagram or thesis sentence** governing the entire level's geometry, circulation, and theme. If a room or prop contradicts the Parti, cut it.
- **Grayboxing → Playtesting → Iteration Loop:**
  - Paper sketch / proximity graph → Non-digital or coarse voxel graybox → Playtest navigation, combat, and readability → Iterate layout → Only then apply final faction materials, lighting, and VFX.
- **Pacing Levels with the Four-Step Method (*Nintendo Power / Kishōtenketsu*):**
  1. **Introduce Safely:** Present one new mechanic or hazard in a low-stakes environment where failure is harmless.
  2. **Develop:** Escalate the mechanic with tighter margins, moving targets, or mild opposition.
  3. **Twist:** Combine the mechanic with a second system or invert expectations (e.g., an EMP strike kills power right as an enemy barrage arrives, forcing manual crate loading!).
  4. **Climax:** High-stakes culmination testing full mastery, followed by a brief decompression beat.
- **Modular Level Design:**
  - Author clean, snap-compatible voxel/Jigsaw kits (standardized door widths, bulkhead pitches, gantry heights, pipe/rail sockets) so both hand-crafted hubs and procedural derelicts assemble rapidly without visual seams.
- **Scheduling Strategies:**
  - **The Toy Box:** Build one rich test gym containing every core verb (ship, turret, shield, derelict room) to validate feel early.
  - **Building from the Middle:** Build a representative mid-game slice first to lock scale, difficulty, and art bar before designing Level 1–1 (onboarding) or endgame sieges.
  - **Building in Order:** Only after core mechanics and metrics are proven.
