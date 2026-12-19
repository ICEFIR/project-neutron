---
name: game-design-lenses
description: Comprehensive game-design, core-loop, balance, economy, story-machine, faction-web, and multiplayer-community methodology distilled from Jesse Schell's The Art of Game Design: A Book of Lenses (2nd Ed., all 33 chapters & all 113 lenses). Use when designing, auditing, or iterating Project Neutron game loops, mechanics, economies, contracts, diegetic interfaces, factions, or multiplayer systems.
---

# Game Design Lenses (Jesse Schell — Full 2nd Ed. Framework)

Use this skill to design, critique, and iterate any gameplay system, core loop, balance curve, economy, faction web, diegetic interface, or multiplayer feature in Project Neutron. Keep this file as the operational router; load the specific reference chapters below whenever you need deeper principles or exact Lens questions.

## When to use

- Designing or revising **Micro / Meso / Macro game loops**, progression tiers, or mission/contract loops.
- Balancing **weapons, shields, EMP, reactors, honey/cryo thermodynamics, AC6 missiles, salvage, or Credits economies**.
- Designing **story worlds, faction webs, NPC crews, or diegetic interactions** (`D-016`).
- Auditing **multiplayer cooperation, PvP fairness, social hubs, griefing vectors, or playtest plans**.
- Pair with [level-design-architecture](../level-design-architecture/SKILL.md) whenever spatial layout, Sky-Cities, derelicts, worldgen, or onboarding spaces are involved.

## Project Neutron Grounding

Before running a design pass, anchor every decision to:
- [vision.md](../../../docs/design/vision.md) — Core resource loop (`Create SU/RPM + Simulated Fluids -> Resonant Crystal Flux -> Shields, Weapons, Propulsion, Exo-Gear`) and `D-016` Two-Tier Diegetic Interaction.
- [world-and-gameloop.md](../../../docs/design/world-and-gameloop.md) — Sky-Empires macro loop (mining, physical salvage, `Neutron Credits`, factions, Sky-Cities, NPC crews, AI fleet command).
- [architecture.md](../../../docs/design/architecture.md) — Rust SIMD server authority (`neutron-sim`), Sable sub-level parity (`D-001`), and multiplayer bandwidth/stability caps (`D-004`, `D-008`).

## Reference Library (All 33 Chapters & All 113 Lenses)

Read only the reference slices needed for the active task (all capped under 15 KB):

| Focus Area | Chapters & Lenses | Reference |
|---|---|---|
| Experience, Venue, Elemental Tetrad, Theme, Eight Filters, Iteration, Toys | Ch. 1–8 · Lenses #1–#18 | [01-experience-theme-iteration.md](references/01-experience-theme-iteration.md) |
| Player Mind, Demographics, Pleasures, Flow, 7 Core Mechanics, Probability | Ch. 9–12 · Lenses #19–#36 | [02-player-mind-mechanics.md](references/02-player-mind-mechanics.md) |
| 12 Balance Types, Triangularity, Economies, 10 Puzzle Rules, Interfaces & Juiciness | Ch. 13–15 · Lenses #37–#67 | [03-balance-puzzles-interface.md](references/03-balance-puzzles-interface.md) |
| Interest Curves, Story Machines, Hero's Journey, 6 Indirect Control Methods | Ch. 16–18 · Lenses #68–#82 | [04-interest-story-indirect-control.md](references/04-interest-story-indirect-control.md) |
| Transmedia Worlds, Character Webs, Spaces & Alexander's 15 Properties, Aesthetics | Ch. 19–22 · Lenses #83–#94 | [05-worlds-characters-spaces-aesthetics.md](references/05-worlds-characters-spaces-aesthetics.md) |
| Multiplayer, 10 Community Tips, Anti-Griefing, Teams, Docs, Playtesting, Pitch & Craft | Ch. 23–33 · Lenses #95–#112, #∞ | [06-community-team-playtest-craft.md](references/06-community-team-playtest-craft.md) |
| Complete Verbatim Lens Question Bank (#1–#38) | Lenses #1–#38 | [07a-lenses-001-038.md](references/07a-lenses-001-038.md) |
| Complete Verbatim Lens Question Bank (#39–#72) | Lenses #39–#72 | [07b-lenses-039-072.md](references/07b-lenses-039-072.md) |
| Complete Verbatim Lens Question Bank (#73–#112 + #∞) | Lenses #73–#∞ | [07c-lenses-073-inf.md](references/07c-lenses-073-inf.md) |

## Design & Audit Procedure

Run these 6 gates in order when authoring or reviewing a Project Neutron design:

### 1. Anchor the Essential Experience & Tetrad (Ch. 2, 5–6)
- State the **Essential Experience** (Lens #2) in one sentence: what should the player *feel* on a pitching warship deck, in a shipyard, or during a fleet sortie?
- Verify all four corners of the **Elemental Tetrad** (Lens #9): *Mechanics*, *Story*, *Aesthetics*, and *Technology* must reinforce the same theme (Lens #11 *Unification*).
- Pass the idea mentally through Schell's **Eight Filters** (Lens #15): Artistic Impulse, Demographics, Experience Design, Innovation, Business/Mod Appeal, Engineering (Rust/Sable feasibility), Social/Community, and Playtesting.

### 2. Map the 3-Scale Loop & Interest Curve (Ch. 12, 16)
- Place every feature on Project Neutron's nested cadence (Lens #69 *Interest Curve* — fractal *Patterns inside Patterns*):
  - **Micro (30s–5m):** Hands-on ship ops — aiming, recoil/heat spike, honey/cryo valve cranking, ammo-rail/crate loading, shield angling, CIWS interception.
  - **Meso (15–45m):** Full sortie — fit/load at Sky-City → traverse sky-lanes → risk/reward peak (trade haul, EMP-capture, derelict boarding, or bounty) → limp back to drydock → refit.
  - **Macro (multi-session):** Faction reputation → Blueprint Shipyards, rare crystal frequencies, capital/Leviathan calibers, NPC crews & AI Fleet Command → player outposts & Sky-City sieges.
- Check **Head vs. Hands** (Lens #42): engineering/loadout decisions reward *Head* before battle; pitching-deck combat and diegetic controls reward *Hands* under fire.

### 3. Enforce Meaningful Choices, Triangularity & Economy Health (Ch. 13)
- **Eliminate dominant strategies** (Lens #39 *Meaningful Choices*): every weapon, fluid, crystal cut, and ship class must have a real trade-off (mass/inertia on Sable, heat/coolant demand, flux draw, reload logistics, recoil torque).
- **Build Triangularity** (Lens #40): offer a safe low-reward route vs. a high-risk high-reward route (e.g., vaporizing a target from 400 blocks for scrap vs. closing to EMP-strip shields and board intact for rare crystals, turrets, and Blueprints).
- **Balance Faucets & Sinks** (Lens #52 *Economy* + Lens #7 *Endogenous Value*): pair every Credit/resource faucet with ongoing sinks (consumable brass casings, propellant, honey/cryo coolant, crystal focal lenses, NPC crew wages, Shipyard fabrication, docking tariffs).

### 4. Audit Diegetic Interface & Juiciness (Ch. 15)
- Apply **Loop of Interaction**, **Transparency** (Lens #62), **Feedback** (Lens #63), and **Juiciness** (Lens #64) to `D-016` Two-Tier Diegetic controls.
- Keep modes minimal and unmistakable (Lens #67 *Modes*): Tier 1 walk-up actions never lock camera under fire; Tier 2 focus stations visibly frame the workstation in ship-local space and abort instantly on `Esc` or damage.
- Map information cleanly across channels (Lens #66): gauge needles, steam vents, brass casing clatter, hex-shield color shifts, and hull creak carry state before any HUD text.

### 5. Build a Living Story Machine & Faction Web (Ch. 17–20)
- Prefer a **Story Machine** (Lens #73) over rigid branching cutscenes: give players verbs, conflicts, and physical stakes so every convoy ambush or reactor scram becomes a player-told war story.
- Limit strangeness with **The Weirdest Thing** (Lens #77): ground floating warships, Resonant Crystals, and honey damping in one coherent world rule so players accept everything built on top of it.
- Design factions and named NPCs via **Character Web** (Lens #89), **Interpersonal Circumplex** (Lens #88), **Status** (Lens #90), and **Inner Contradiction** (Lens #92): every faction needs an admirable strength, a genuine flaw, and asymmetric tensions with every other faction.
- Guide players through **Indirect Control** (Lens #81): constraints, goals, interface affordances, visual sightlines, characters, and music — never invisible walls or nag popups.

### 6. Harden Multiplayer Community, Anti-Griefing & Playtesting (Ch. 23–27)
- Support **Three Levels of Experience** (Lens #98 *Community*): solo tinkerer (skiff + NPC crew), small warship crew (3–5 friends), and multi-ship faction fleet.
- Make players genuinely need each other (specialists: shipwright, munitions press operator, gunner, fleet admiral, convoy escort) and build shared **Community Property** (faction drydocks, trade stations).
- Apply **Lens #99 (Griefing)**: identify every system vulnerable to low-effort destruction (spawn camping, drive-by TNT/Leviathan shelling of hubs, reactor meltdowns in cities) and make griefing *boring* and unprofitable (civic shield domes, server blast caps, physical salvage hauling).
- Define concrete **Playtest Hypotheses** (Lens #103: *Why, Who, Where, What, How*) and hand off testable invariants to `neutron-sim` (Rust server authority) and NeoForge GameTests.

## Problem-to-Lens Quick Router

| Design Symptom | Primary Lenses to Pull |
|---|---|
| Loop feels grindy or flat | #5 Fun, #6 Curiosity, #7 Endogenous Value, #21 Flow, #46 Reward, #69 Interest Curve |
| One weapon/ship dominates meta | #30 Emergence, #39 Meaningful Choices, #40 Triangularity, #48 Simplicity/Complexity, #53 Balance |
| Credits inflate / late game stalls | #7 Endogenous Value, #46 Reward, #52 Economy, #55 Visible Progress |
| Controls feel clunky under fire | #59 Control, #60 Physical Interface, #62 Transparency, #63 Feedback, #64 Juiciness, #67 Modes |
| World/factions feel generic | #11 Unification, #12 Resonance, #73 Story Machine, #77 Weirdest Thing, #84 World, #89 Character Web, #92 Inner Contradiction |
| Players get lost in sandbox | #32 Goals, #55 Visible Progress, #79 Freedom, #80 Help, #81 Indirect Control |
| Multiplayer turns toxic or lonely | #44 Cooperation, #45 Comp vs. Coop, #95 Spectation, #96 Friendship, #98 Community, #99 Griefing |

## Output Format for Design Reviews

When reviewing or authoring a system with this skill, deliver:
1. **Essential Experience & Loop Placement** (Micro / Meso / Macro + Interest Curve beat).
2. **Applied Lenses** (cite exact `#N` lenses that exposed risks or improvements).
3. **Economy & Balance Table** (faucets, sinks, risk/reward triangularity, counterplay).
4. **Multiplayer & Griefing Audit** (solo/crew/fleet scaling + abuse mitigations).
5. **Engineering & Data Invariants** (what goes to Rust `neutron-sim` vs. NeoForge datapacks/configs, plus concrete playtest metrics).
