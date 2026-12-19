---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — Gameplay Vision & Systems

## Summary

Project Neutron is a **Create 6.0+ / Create: Aeronautics** expansion for **Minecraft 1.21.1 (NeoForge)** combining kinetic engineering, resonant crystal energy, fluid thermodynamics, vehicle-mounted energy shields, EMP warfare, beams, reactors, heavy ordnance, exo-armor, and blueprint fabrication. Everything is built for multiplayer airship, vehicle, and fortress engineering on moving physics contraptions.

## Core Resource Loop

**Kinetic Power (Create SU/RPM) + Simulated Fluids (Honey, Water, Cryo, Molten) → Resonant Crystal Energy (Neutron Flux) → Shields, Beams, Weapons, Propulsion, and Exo-Gear.**

## Systems & Mod Ideas

### 1. Crystals & Resonance
- **Resonant Crystals** grown naturally or refined via Create sequenced assembly.
- Crystal cut, purity, and frequency tune subsystem behavior: higher flux storage, tighter beam focus, harder shield resonance, EMP resistance, or unstable high-yield payloads.

### 2. Liquid & Fluid Simulation (Energy Generation, Cooling & Sloshing)
- Physically simulated fluids powered by the native Rust solver (viscosity, pressure, flow rate, thermal capacity, boiling/condensing, and tank sloshing mass shift on Sable contraptions).
- **Viscous Bio-Fluid Energy (Honey & Dense Fluids):** Honey and high-viscosity fluids drive **Viscous Turbines / Hydraulic Torque Converters** (high torque, thermal buffering, viscous recoil/shock damping, and sticky bio-flux extraction).
- **Thermal Cooling & Power Cycles:** Water/steam loops, cryogenic coolants, molten metals, and liquid neutron moderators flow through radiators, heat exchangers, and reactor cores. Low-viscosity coolants circulate fast; dense fluids absorb massive heat spikes.
- **Breaches & Leaks:** Punctured pipes or tanks on a flying ship vent pressurized steam, leak coolant/honey, and shift center-of-mass dynamically.

### 3. Generators & Gears
- **Kinetic Flux Generators:** Convert Create SU/RPM into Neutron Flux; scale with resonant crystal cores and fluid cooling.
- **Neutron Gears & Magnetic Couplings:** High-torque, high-RPM transmission components, slip-clutches for rapid turret slewing, and hydraulic couplings driven by simulated fluid pressure.

### 4. Reactors
- Modular **Crystal / Neutron Reactors** ranging from compact airship cores to multi-block base reactors.
- Simulates neutron flux density, core temperature, coolant flow/phase change, and containment field load.
- Overdriving yields huge surge output for shields or siege beams; losing coolant or containment triggers localized EMP shockwaves or meltdowns.

### 5. Typed Energy Fields, Shields & EMP Counterplay
- Inspired by *Trailmakers: Spacebound* vehicle combat ([ScrapMan showcase](https://www.youtube.com/watch?v=s7872bEwJMQ)):
  - **Directional Panel Projectors** and **Bubble Shield Projectors** mountable on both bases and moving Aeronautics craft.
  - **Crystal-Tuned Energy Field Types (`config/balance/shields.toml`):** Seating different Resonant Crystals tunes each projector's specialty and visual hex color: **Balanced Hex-Aegis** (cyan, fast recharge), **Kinetic Deflector Field** (golden-amber, resists AP/railguns and ricochets grazing kinetic shells), **Prism Refractor Field** (iridescent violet, reflects/mitigates Spell-Prism beams and arcane energy), **Blast Dampener Barrier** (warm amber-orange, snuffs HE/AC6 shockwaves), and **Faraday Aegis Ward** (emerald-copper, blocks EMP instant-overloads). Large ships combine zoned Directional Panels around prows, dorsal domes, and reactors.
  - Sustained fire overloads and shatters shields into a recharge cooldown; multiple emitters can overlap or pool capacity at high flux draw.
- **EMP Weapons & Counterplay:**
  - **EMP Launchers, Canister Shells & EMP Seekers** deal heavy overload damage to unhardened shields (`2.2–2.6×`).
  - Direct EMP hits on unshielded craft temporarily scramble Create/Aeronautics controls, thrusters, turrets, and redstone logic.
  - Counterplay rewards Faraday Wards, Faraday Copper-Weave inner cages, and mechanical/control redundancy.

### 6. Modular Big Cannons, Customizable Kinetic Weapons, Ammo Logistics, AC6 Missiles & Interception
- **Modular Big Cannons & Naval Multi-Barrel Turrets (All Calibers, Lengths & Multi-Mounts):**
  - Built block-by-block on both ground fortresses and flying Create: Aeronautics dreadnoughts (heavy naval barbettes driven by Neutron Gears, broadside casemates, or fixed spinal/axial mounts).
  - **Assembly proposal (M2–M4).** Place a turret bed and breech, then aim a wrench at a barrel socket. A ghost shows the next compatible segment, its material cost, and the clearance needed for elevation and recoil. Drag along the bore to preview a run of identical segments. Confirm once to place the run from inventory. Fit coils, cooling lines, and a muzzle as functional parts. Copy the finished barrel to another compatible socket for the same material cost. Replace a damaged section with a matching spare. [Sub-block detailing](assets-and-models.md#sub-block-detailing) supplies the fittings automatically.
  - **Multi-Barrel Naval Mounts (`1×`, `2×` Twin, `3×` Triple, `4×` Quad, `5×` Quintuple, `6×+` Sextuple+):** Mount parallel big cannon barrels inside armored naval gunhouses with independent barrel elevation, **Synchronized Full-Broadside** alpha-strike mode (massive recoil torque into Sable!) or **Staggered Ripple-Fire** mode to keep sustained pressure and manage heat/ammo-rail throughput.
  - **Caliber Tiers, Physical Bore Thickness & Ultra-Long Leviathan Barrels:** Caliber isn't just a stat—barrels scale physically in voxel cross-section and absurdly long structural length: **Light Naval (`100mm`, `<1×1` slim barrels)** → **Heavy Cruiser (`203mm`, `1×1` full-block barrels)** → **Battleship Main (`380mm`, thick `2×2` multi-block barrels)** → **Super-Dreadnought (`460mm`, `3×3` hollow-bore)** → **Leviathan Super-Cannon (`800mm+`, comically large `3×3`+ ultra-long `24–48+`-block barrels** braced by brass truss girders, giant elevation gears, and bus-sized shell hoists, mountable in single or fearsome multi-barrel `2×–5×` arrays). Removing inter-barrel separator walls lets wide armored gunhouses pack ultra-thick barrels tightly shoulder-to-shoulder. Stacking **Rifled Barrel Segments**, **Electromagnetic Rail Segments**, **Accelerator Coil Rings**, **Beam Amplifier Chambers**, and **Focusing Lenses** physically scales muzzle velocity, armor penetration, particle energy, beam coherence, and range—at the cost of mass/inertia on Sable craft, flux/capacitor draw, recoil, and heat.
  - **Particle Accelerator Cores:** Linear barrels or hull-embedded compact cyclotron/synchrotron rings that spin up charged particles over a charge cycle before firing hyper-velocity piercing particle lances.
  - **Active Liquid Cooling & Recoil Buffering:** Breech and barrel segments connect to **Coolant Jackets** driven by the Rust fluid solver—water/steam (reclaimable steam), cryo coolant (sustained high-energy overdrive), or **honey viscous recoil dampers** (absorbing massive broadside heat spikes and damping multi-barrel naval recoil). Overheating triggers coil quench, beam divergence, or breech failure.
- **Customizable Kinetic Weapons (Multi-Barrel Autocannons, Railguns & Turrets):**
  - **Modular Gun Anatomy:** Combine a **Receiver/Breech** + interchangeable **Barrel Assembly** (`Single Heavy Rifled`, `Multi-Barrel Rotary/Gatling` clusters of 3–8 barrels spun by Create RPM/SU to spread heat across barrels, or `Twin-Rail Electromagnetic`) + **Recoil System** (mechanical springs or **Honey Viscous Dampers**) + **Feed Adapter** (`Manual Breech`, `Carriable Drum/Box`, or `Rail-Fed Autoloader`) + optics/muzzle brakes.
  - Every shot feeds real **recoil impulse and torque** back into the host Sable physics body and ejects physical spent brass casings.
- **Carriable Ammunition, On-The-Fly Munitions Workshops & Rail Loading:**
  - **Carriable Shells & Ammo Crates:** Players can physically carry heavy single shells or modular wooden-and-brass **Ammo Crates** across ship decks to reload turrets manually during emergencies, power failures, or boarding fights.
  - **On-The-Fly Ammunition Workshop:** Shipboard Create-integrated **Munitions Presses & Sequenced Assembly Lines** forge custom rounds mid-battle by combining `Brass Casing` + `Propellant / Capacitor Sabot` + `Payload Core` (**Tungsten AP**, **HE**, **Flak Airburst**, **EMP Canister**, **Resonant Crystal Sabot**, **Honey-Gel Incendiary**).
  - **Automated Ammunition Loading Rails:** Overhead and deck-mounted **Brass Ammo Rails**, vertical **Chain Shell-Hoists**, and **Create Mechanical Loader Arms** route freshly forged shells directly from shipboard workshops and magazines into spinning multi-barrel breeches and railgun autoloaders—anchored in Sable sub-level space so loading never breaks while the airship pitches and banks.
- **AC6-Style Missiles & Energy Missiles:**
  - Multi-lock targeting (both whole-craft lock and subsystem lock on large ships) with staggered **ripple-fire salvos** that cold-launch cleanly off moving Sable ships into blooming arcs.
  - Distinct flight profiles: **Direct High-G**, **Vertical Lofting (VLS)**, **Split Missiles** (bursting mid-flight into micro-munition rings), **Energy / Plasma Missiles** (capacitor-powered curving arcs leaving lingering thermal/shield-drain clouds), and **EMP Missiles**.
  - **Proportional Navigation (PN)** clamped by lateral G-limits so nimble fighters and Exo-Armor players can dodge heavy salvos with sharp maneuvers while large ships must rely on layered defenses.
- **Layered Interception, Proximity Close Fuses, Radars & Fire Control:**
  - **Hard-Kill & Close-Fuse Artillery (`fire_control.rs`):** Cannons and flak turrets load selectable **Impact**, **Proximity Close-Fuse Airburst** (detonating within `4–12m` of nimble skiffs, AC6 salvos, or armored torpedoes with directional shrapnel cones!), or **Radar-Timed Delay Fuses** (exploding at exact computed flight time or post-penetration inside citadels). Paired with CIWS rotary flak, Point-Defense crystal beams, and Counter-Missiles (ABM).
  - **Rotating Radars, Stealth RCS & Ballistic Fire-Control Computers:** Mast-mounted rotating Create-driven **Auspex / Acoustic / Astral Radar Arrays** detect enemy fleets based on Radar Cross-Section (Sylvanari Timber-Weave stealth hulls + Spore Chaff slash lock range!), then feed our Rust **Ballistic Fire-Control Solver** (`solve_ballistic_intercept`)—computing exact gravity drop, muzzle velocity, moving-ship momentum inheritance, target lead, low-arc vs. high-arc plunging fire solutions, and exact Close-Fuse timing in `< 1 µs`.
  - **Soft-Kill:** Thermal flares, resonant crystal chaff, and EMP jammers that blind or decoy seekers and degrade radar fire-control locks.
- **Armored Sky-Torpedoes (Light Antiship → GIGANTUAN Siege & Boarding Pods):**
  - Distinct from agile AC6 swarms: **Sky-Torpedoes** (`config/balance/munitions.toml`, `torpedo.rs`) are heavy, low-G **armored warheads** with their own nose armor AC and HP pool (`35–480 HP`) so light CIWS cannot trivially swat them! Scale spans **Light Antiship (`300mm`, `1×1×3`)** → **Imperial Heavy Prow (`600mm`, `1×1×5`)** → **GIGANTUAN "Sanctus-Bane" Siege Torpedoes (`2000mm`, `3×3×12` skiff-sized!)** winched via giant prow hoists (`D-016`), plus 40K-style **Boarding Assault Torpedoes** (delivering player/NPC Exo-Armor squads straight through enemy hulls!), Dwarven **Magma-Drill Tunnel-Bore Torpedoes**, and High Elven **Astral Rift Torpedoes**.
- **Sky-Carriers, Strike Wings & Dedicated Anti-Air (`carrier.rs`):**
  - **Sky-Carriers (`CV` / `CVL`)** launch zero-GC Rust SoA **Strike Squadrons** (never vanilla Minecraft entities, `D-007`): **Solis-Ferrum Armored Torpedo Bombers**, **Aethel-Vael Crystal-Lance Interceptors**, and **Karaz-Grom Twin-Rotor Steam-Gyro Bombers**. Carriers punish unscreened heavy cruisers/battleships at standoff range, yet are lighter-armored and vulnerable if caught without destroyer escorts.
  - **Layered Fleet AA Screen (Multi-Ring Onion):** Dedicated **Quad Rotary CIWS**, **127mm Dual-Purpose HE-VT Proximity Flak**, **Radar-Guided Fleet SAM Pods**, **Carrier CAP Interceptors**, **Aethel-Vael Point-Defense Spell-Prism Lasers** (instant hitscan vs fast interceptors, scattered by Spore/Steam mist), **EMP Arc-Flak** (downs bombers intact for salvage), **Create Pressurized Honey-Web Flak Mortars** (gums wings, slashing evasion `-50%`), and **Heavy Main-Gun "Beehive" Shrapnel Flak** integrate with `fire_control.rs` radar-lock math so AA Destroyers (`DD`) shred incoming planes (`4–14s` TTK) and screen capital ships.
- **Ballistic Shell & Energy Beam Counterplay (`fire_control.rs`):**
  - **Shell Counterplay:** Active evasive rolls during `2–6s` flight time break quartic lead solutions; ECM/Spore chaff spoils fire-control dispersion; angled steel/Kinetic Deflector shields trigger ricochets; outer Quarter-Plates/ERA detonate APHE/HE early; and high-grade Point-Defense Prism/Flak batteries can **intercept slow `300mm–800mm` siege shells mid-air** (mitigating direct citadel hits into `25%` distant airbursts, while hyper-velocity railguns remain un-interceptable).
  - **Beam Counterplay:** Continuous Spell-Prism and Particle beams need **thermal dwell time** (`1.0× → 1.85×` over `3s`)—**rolling the hull** breaks dwell lock; popping **Refractive Spore Mist or Superheated Steam Curtains** scatters beam intensity by up to **`-70%`**; oblique **Prism Refractor Shields** & **Crystal-Ceramic** plates reflect beam power; and beams lose focus beyond optimal focal range.
- **Full Arsenals with True Best-In-Class Empire Specialties:** Every major empire constructs cannons, missiles, torpedoes, beams, carriers, AA, shields, and armor, while its signature mastery is genuinely #1 in class: **Karaz-Grom** (`800mm+` Leviathan cannons, Runic-Steel & Honey-Composite armor, Blast Dampeners, AA Flak Destroyers), **Imperium of Solis-Ferrum** (Physical AC6 swarms, **Armored Prow / GIGANTUAN / Boarding Torpedoes**, Fleet Sky-Carriers, **Faraday EMP Wards & Copper Cages**), and **Aethel-Vael** (Arcane Energy Missiles, long-range **Spell-Prism Beams**, **Prism Refractor Shields** & Ablative Crystal).
- **Physics Ordnance & Bombs:** Dropped from Aeronautics bays inheriting craft momentum—HE/bunker-buster, EMP, implosion/gravity, and configurable high-tier Neutron warheads (with server-configurable blast/grief caps).

### 7. Beams
- Continuous **Crystal Beams** routed through **Focusing Lenses, Mirrors, Prisms, and Splitters** across both static terrain and moving Sable sub-levels.
- Dual-purpose: long-range **wireless power transfer** between ships/bases and **continuous thermal/siege weapons** that carve armor or burn down shields.

### 8. Material-Based Ship Armor, Sub-Block Plates, Reactive ERA, Durability & Exosuits
- **Sloped Armor, Sub-Block Plates & Live Ricochets (`config/balance/materials.toml`):** Kinetic hits evaluate true 3D ship-local impact angle $\theta$ against hull/wedge normals ($T_{\text{eff}} = T_{\text{nominal}} / \cos\theta$). NeoForge 1/16th geometry provides **Quarter Plates (`1/4` thick, `0.25×` mass)** for sleek exterior cladding and standoff screens, **Half Vertical/Horizontal Plates (`1/2` thick, `0.50×` mass)** for cruiser belts, **Full Blocks**, and `45°/60°` wedges—zero extra rigid bodies. Grazing shots above a material's ricochet threshold bounce off as live deflected tracers with spark showers and metallic *PING!* audio—unless high-caliber ordnance (`380mm–800mm+`) triggers **caliber overmatch**.
- **Explosive Reactive Armor (ERA) & Live Per-Voxel Durability:** Packed into a `2-byte` (`8 KiB`/chunk) Rust 3D-DDA voxel cache (`armor.rs`), every armor cell tracks live `0..=15` structural durability (cracked steel loses kinetic AC and breaches at `0`!) plus a live **ERA / Crystal-Reactive tile** bit. Armed ERA bricks detonate outward on impact—slashing kinetic penetration (`-48%`), HE/Arcane blast (`-58%`), and spall multiplier (`-70%`) while flipping visually to a scorched spent bracket until re-armed by crew or at an Animated Blueprint Drydock. **Tandem Warheads** (`config/balance/munitions.toml`) pop ERA bricks with a precursor charge so the main penetrator strikes bare backing steel.
- **Material-Based Resistance & Mass Triangularity:** Every armor block trades **Sable mass (`kg/m³`)** against specialized resistances so layered shipbuilding beats any single material: **Light Timber-Weave / Riveted Brass** (agile, non-conductive vs. EMP), **Solid Runic-Steel** (heavy kinetic & ricochet king, soaks thermal beams), **Spaced Honey-Composite Bulkheads** (fluid-filled double hulls crushing HE/HESH blast & spall), **Ablative Crystal-Ceramic** (reflects/ablates Spell-Prism beams, brittle against `800mm` AP), and **Faraday Copper-Weave** (EMP-hardened inner reactor/rail cages), all topped by crystal-tuned **Energy Fields**.
- **Modular Crystal-Weave Exo-Armor:** Fueled by backtank/crystal cells—personal micro-shield, thruster assist for mid-air boarding of Aeronautics ships, EMP/radiation hardening, and HUD goggles for flux, thermal, and shield telemetry.

### 9. Contraptions, Blueprints, Partial Battle Damage, Drydock Repair & Spatial Audio
- **Neutron Blueprints** extending Create Schematics: capture and project full weaponized ships/installations—preserving frequency channels, shield projector configs, and fluid/reactor plumbing—for holographic construction previews and automated fabrication.
- **Surgical Partial Failure & Field Heroics:** Combat damage never acts as a flat binary HP bar—severed honey/cryo pipes leak and overheat only downstream turrets until a crewmate cranks a red **Emergency Isolation Valve** (`D-016`); broken brass ammo rails force hands-on shell-crate hauling; cut crystal conduits drop a single flank's shield; crippled propulsion turns ships into listing, smoking **Sable derelicts** ready for boarding.
- **Animated Blueprint Drydock Repair, VFX & Spatial Audio:** Pulling the lever at a **Drydock Repair Slipway** or **Blueprint Shipyard** projects a shimmering 3D holographic wireframe over every missing block while overhead gantry cranes and articulated welder arms sweep across the hull—materializing armor, Create gears, pipes, and gun barrels layer-by-layer amid empire-themed VFX (*Dwarven molten forge sparks*, *40K Human arc-welders & steam bursts*, *High Elven cyan harmonic weaving ribbons*). Paired with Rust-budgeted 3D Sable-local audio ([sound-and-audio.md](sound-and-audio.md)), players diagnose screaming steam lines, glugging honey leaks, rising shield strain, distant Leviathan thunder, and empire drydock completion horns by ear (`D-015`). See [ship-building-and-kits.md](ship-building-and-kits.md) for Create-style modular ship kits, Skybattle visual targets, and the dual playtesting loop (in-game Test Lab + standalone Rust Fleet Sandbox).

### 10. Sky-Empires Game Loop (Economy, Trade, Salvage, Factions, Cities, NPCs & Fleet Command)
- Connects engineering directly to a living sandbox world (full spec in [world-and-gameloop.md](world-and-gameloop.md), D-014):
  - **Mining & Salvage:** Harvest crystal geodes/ores with drill rigs & beams; board or strip disabled Sable derelicts (with EMP intact-capture bonuses).
  - **Economy, Money & Trade:** Server-authoritative `Neutron Credits` and regional supply/demand markets across floating **Sky-Cities, Docking Stations, and Outposts** moving real physical Create cargo.
  - **Factions, Missions, NPCs & AI Fleet Command:** Align with or battle NPC & player factions, complete escort/bounty/salvage/siege contracts, hire NPC gunners/engineers, and issue live tactical fleet formations and focus-fire orders from a Command Bridge.

### 11. Two-Tier Diegetic ("Hands-On") Interaction
- Replaces flat 2D Minecraft inventory menus with physical, in-world 3D controls observable live by crewmates in multiplayer, engineered natively for pitching/rolling Create: Aeronautics ships (D-016):
  - **Tier 1 — Direct Walk-Up Combat Controls (No Camera Lock, Instant Under Fire):** Physically carry and slam heavy shells or ammo crates into gun breeches and brass rail feeders; crank honey/cryo coolant valves; pull firing/safety levers; wrench-tune Create scroll dials on shields and turrets; and flip EMP/redstone breakers directly in first person while sprinting across a pitching deck.
  - **Tier 2 — Sable-Anchored 3D Focus Stations (Instant `Esc` / Damage Abort):** Smoothly glides the camera in ship-local space into tactile 3D workstations while crewmates watch every move live:
    - **On-The-Fly Munitions Workbench:** Place brass casings on the jig, pour propellant or honey-gel, seat Tungsten AP / HE / Flak / EMP / Resonant Crystal warheads, and pull the press lever.
    - **Reactor & Thermal Console:** Manipulate physical control-rod sliders, coolant bypass valves, emergency scram switches, and live analog pressure/temperature needle gauges.
    - **Shield & Crystal Tuning Pedestal:** Drop faceted Resonant Crystals into brass sockets and twist frequency rings to tune dome radius, panel angle, and beam frequency.
    - **Tactical Fleet Command Holo-Table & Blueprint Table:** Grab glowing 3D wireframe ship tokens on the table to drag formations, assign broadside/PD-screen focus, and queue Shipyard Blueprints.
    - **Sky-City Trade & Mission Board:** Flip a physical station ledger, drop brass credit tubes, and pull pinned bounty/escort contracts straight off the board.

## Invariants

- Every block, weapon, shield, pipe, reactor, and diegetic workstation must work identically on static world grids and moving Create: Aeronautics / Sable sub-levels.
- Destructive mechanics (meltdowns, neutron bombs, siege beams) expose server-side config caps for multiplayer balance.
