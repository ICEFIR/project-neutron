# Ch. 13–15: Balance, Economies, Puzzles & Interfaces

Distilled from Jesse Schell, *The Art of Game Design: A Book of Lenses (2nd Ed.)*, Chapters 13–15 (Lenses #37–#67).

## Ch. 13 — Game Mechanics Must Be in Balance (Lenses #37–#53)

### Schell's Twelve Types of Game Balance
1. **Fairness (Lens #37):**
   - *Symmetrical* (identical starting resources/rules) vs. *Asymmetrical* (distinct empire doctrines: Dwarven honey-damped heavy cannons & armor vs. High Elven arcane crystal shields/beams vs. Human combined-arms missiles/railguns & mobile logistics vs. Corsair EMP raiders).
   - Use **Rock-Paper-Scissors** triangles with soft counters (never instant hard-locks): e.g., *Heavy Shields* resist *Ballistics*, *EMP* strips *Shields*, *Fast Kinetic/CIWS* shreds *EMP/Missile raiders*, *Armor Belts* shrug off *Light Kinetics*.
2. **Challenge vs. Success (Lens #38):** Escalate difficulty with skill; let players pick risk tier (Inner Trade Belt vs. Frontier vs. Deep Anomaly); award visible mastery milestones.
3. **Meaningful Choices (Lens #39) & Triangularity (Lens #40):**
   - A choice is meaningless if one option strictly dominates (degenerate strategy).
   - **Triangularity:** Always offer **Safe / Low Reward** vs. **Risky / High Reward** (e.g., long-range Leviathan destruction = safe scrap vs. close-range EMP disable + Exo-Armor boarding = intact rare Blueprints & turrets).
4. **Skill vs. Chance (Lens #41):** High-skill competitive combat should feel earned; controlled variance (salvage loot tables, weather/flux gusts, ambush spawns) keeps outings fresh.
5. **Head vs. Hands (Lens #42):** Balance *strategic thinking* (ship blueprint design, coolant routing, fleet formation, trade arbitrage) with *physical dexterity* (manual shell loading, valve cranking, piloting, dodging).
6. **Competition vs. Cooperation (Lenses #43–#45):** Mix pure coop (crewing one warship), team-vs-team (faction fleet battles), and coop-under-pressure (convoy escort against raiders).
7. **Short vs. Long (Session Pacing):** Ensure rewarding beats occur within 5 minutes (craft/fire a round), 30 minutes (complete a sortie), and multi-week arcs (build a Leviathan flagship & outpost).
8. **Rewards (Lens #46):** Use diverse reward types — *Praise*, *Points/Credits*, *Prolonged Play*, *Gateway* (unlocking new sectors/blueprints), *Spectacle* (dramatic explosions/vistas), *Expression* (cosmetics/custom ship banners), *Powers* (new weapon/shield tiers), *Resources*, *Completion*. Vary reward schedules (fixed for steady trade/mining; variable for salvage/bounties).
9. **Punishment (Lens #47):** Punishment creates **endogenous value** and real tension, but must feel *fair, legible, and recoverable* (e.g., ship disabled into salvageable derelict with Blueprint repair at drydock rather than permanent soul-crushing wipe).
10. **Freedom vs. Controlled Experience:** Open sandbox world guided by faction hubs, trade corridors, and contract boards rather than linear rails.
11. **Simple vs. Complex — Elegance vs. Character (Lenses #48–#50):**
    - *Innate complexity* (bloated rules) is bad; *Emergent complexity* (simple physical rules combining richly) is gold.
    - Balance **Elegance** (one fluid solver driving power, cooling, recoil damping, and hull-breach mass shift) with **Character** (lovable quirky touches like honey turbines and bus-sized naval shell hoists).
12. **Detail vs. Imagination (Lens #51):** Show tactile voxel craft and crisp telemetry; leave mythic room for player imagination in derelict logs and crew stories.

### Balancing Game Economies (Lens #52)
Audit four questions continuously:
- **Faucets (How do players earn?):** Mining geodes, refining fluids, trading cargo across regional price deltas, completing contracts, EMP-capture salvage.
- **Sinks (What do players spend on?):** Shipyard fabrication, consumable brass casings/propellant/coolant/crystal lenses, NPC crew wages, docking/rearm fees, faction territory upkeep.
- **Velocity & Inflation Control:** If late-game players accumulate infinite Credits, add meaningful **recurring operational sinks** and high-tier voluntary sinks (flagship maintenance, outpost shield upkeep, faction war contracts).
- **Natural vs. Artificial Balancing:** Prefer physical constraints (mass/inertia on Sable, heat/coolant volume, physical cargo slots, ammo-rail throughput) over arbitrary cooldown timers.

## Ch. 14 — Game Mechanics Support Puzzles (Lenses #54–#58)
Engineering a ship, plumbing a reactor, or breaching a derelict is an active **spatial/systems puzzle**. Apply Schell's **10 Puzzle Principles**:
1. **Make the goal easily understood** (visible glowing reactor vault or empty ammo breech).
2. **Make it easy to get started** (snap-fit wrench ghosts, clear first action).
3. **Give a sense of progress** (Lens #55: filling pressure gauges, rising shield charge, unlocked bulkheads).
4. **Give a sense of solvability** (consistent visual language and clear cause/effect).
5. **Increase difficulty gradually** (starter skiff → frigate → multi-turret dreadnought).
6. **Parallelism lets the player rest** (Lens #56: multiple contracts, salvage routes, or ship subsystems to work on when stuck).
7. **Pyramid structure extends interest** (Lens #57: small subsystem wins feed a grand flagship/siege milestone).
8. **Hints extend interest** (subtle diegetic warnings, glowing pipe leaks, NPC crew callouts).
9. **Give the answer when warranted** (Blueprint previews, starter faction templates).
10. **Perceptual shifts are a double-edged sword** ("aha!" breakthroughs are magical, but avoid obtuse moon-logic).

## Ch. 15 — Players Play Games through an Interface (Lenses #59–#67)
- **The Loop of Interaction:** `Player Intent -> Physical Input -> Virtual Interface -> World State -> Sensory Feedback -> Player Mental Model`. Break any link and control feels broken.
- **Control & Transparency (Lenses #59–#62):** The best interface disappears so the player feels direct agency over the ship.
- **Feedback & Juiciness (Lenses #63–#64):** A **juicy** interface rewards *every* micro-action with layered visual, audio, and physical motion (e.g., slamming a shell into a breech gives metallic clunk + sliding bolt animation + ready-lamp green glow + slight deck vibration).
- **Primality (Lens #65):** Leverage instinctive human interactions — grabbing, cranking, flipping levers, dragging wireframe tokens on a table (`D-016`) instead of typing numbers into boxes.
- **Channels & Dimensions (Lens #66):** List and prioritize player info (critical: hull breach, shield collapse, reactor temp, incoming missiles; secondary: ammo stock, Credits), then map each to distinct sensory channels (spatial audio, diegetic needles, color/light shifts, minimal HUD goggles) without overloading one channel.
- **Modes (Lens #67):**
  1. Use as few modes as possible.
  2. Never overlap conflicting modes.
  3. Make different modes *look and feel unmistakable* (Tier 1 free-cam walk-up vs. Tier 2 Sable-anchored workstation framing with instant `Esc`/damage exit).
- **Schell's Ten Interface Tips:** Steal proven idioms; customize to the game; design around mouse/keyboard ergonomics; theme every widget in-world; map sound to touch; layer advanced options cleanly; use physical metaphors; *if it looks different, it must act different*; playtest relentlessly; break rules when it genuinely helps the player.
