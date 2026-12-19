# Ch. 9–12: The Player, The Mind, Flow & The 7 Core Mechanics

Distilled from Jesse Schell, *The Art of Game Design: A Book of Lenses (2nd Ed.)*, Chapters 9–12 (Lenses #19–#36).

## Ch. 9 — The Game Is Made for a Player (Lenses #19–#20)
- **Demographics vs. Psychographics (Lens #19):** Beyond age/platform, design for **player motivations**:
  - **Bartle's Four Player Types:** *Achievers* (tier unlocks, Leviathan cannons, Shipyard mastery), *Explorers* (derelicts, crystal anomalies, lore vaults), *Socializers* (Sky-City trade hubs, multi-crew ships, alliances), *Killers* (fleet PvP, piracy, station sieges).
  - **Marc LeBlanc's Eight Kinds of Fun / Pleasures (Lens #20):**
    1. *Sensation* (muzzle flash, recoil shudder, hex-shield glow, booming audio)
    2. *Fantasy* (captain of a sky-dreadnought)
    3. *Narrative* (unfolding world mystery & faction rivalries)
    4. *Challenge* (thermodynamics, ballistic lead, AC6 dodging, boarding under fire)
    5. *Fellowship* (multi-player crew roles & allied convoys)
    6. *Discovery* (rare crystals, ancient Blueprints, emergent mechanical builds)
    7. *Expression* (custom Create ship architecture & gunhouse styling)
    8. *Submission* (relaxing mining, refining, and trade routes between battles)
  - Plus physical/social pleasures: *anticipation, completion, delight in another's misfortune, gift giving, humor, possibility, pride in accomplishment, purification (clearing threats), surprise, thrill, triumph, wonder*.

## Ch. 10 — The Experience Is in the Player's Mind (Lenses #21–#25)
- **Mental Models & Projection:** Players build internal models of how systems work. Match physical affordances to mental models (e.g., thicker barrels = heavier caliber; glowing red breech = imminent overheat).
- **Flow Channel (Csikszentmihalyi — Lens #21):** Keep players balanced between **Anxiety** (challenge >> skill) and **Boredom** (skill >> challenge) via clear goals, zero distractions, immediate feedback, and escalating challenge.
- **Human Needs (Maslow & Self-Determination Theory — Lenses #22–#23):**
  - *Self-Determination Theory:* **Competence** (mastering ship design & gunnery), **Autonomy** (sandbox freedom to build, trade, pirate, or command), and **Relatedness** (crews, factions, rivalries).
  - Balance **Intrinsic Motivation** (joy of engineering & flying) with **Extrinsic Motivation** (Credits, Blueprints, faction ranks) so extrinsic grind never crowds out intrinsic play.
- **Novelty & Judgment (Lenses #24–#25):** Refresh mechanics with periodic twists (new crystal frequencies, faction doctrines, anomaly hazards) and ensure player performance is judged fairly and visibly.

## Ch. 11–12 — The 7 Core Game Mechanics (Lenses #26–#36)

Schell classifies **all** game mechanics into seven foundational categories:

### Mechanic 1: Space (Lens #26 — *Functional Space*)
- Strip away art to see the mathematical space: discrete vs. continuous, dimensions, bounded vs. unbounded, and **nested spaces**.
- *Project Neutron mapping:* Dual nested space — continuous 3D sky airspace containing moving discrete voxel grids (**Sable sub-levels**), each housing interior decks, pipes, ammo rails, and shield volumes.

### Mechanic 2: Time (Lens #27 — *Time*)
- Discrete ticks (20 Hz Minecraft / deterministic Rust sim step) vs. continuous feel; clocks, cooldowns, reload cycles, reactor heat buildup, shield recharge delays, and missile time-to-impact create tension and rhythm.

### Mechanic 3: Objects, Attributes, and States (Lenses #28–#29)
- Every gameplay entity is an **Object** with **Attributes** (mass, bore caliber, temperature, crystal frequency, viscosity) and **State Machines** (Lens #28: e.g., Shield `CHARGING -> ACTIVE -> OVERLOADED -> COOLDOWN`; Reactor `IDLE -> NOMINAL -> OVERDRIVE -> SCRAM -> MELTDOWN`).
- **Secrets / Information Visibility (Lens #29):** Decide who knows what (all players, one crew, no one/hidden): radar signatures, concealed magazine rooms, hidden faction cargo manifests, and uncharted derelict interiors drive reconnaissance and bluffing.

### Mechanic 4: Actions & Emergence (Lenses #30–#31)
- **Operative Actions** (base verbs: fly, aim, fire, load crate, crank valve, tune crystal, issue fleet order) combine into **Resultant Actions** (emergent tactics: vent honey to shift center-of-mass and roll under a beam; EMP-strip a flank panel shield so a boarding skiff can breach the magazine).
- **Emergence Multiplier (Lens #30):** Multiply verbs × target objects × goal paths × side-effects that change constraints. In Project Neutron, physical recoil, fluid leaks, and Sable mass shift create endless emergent tactics without bloating keybinds.

### Mechanic 5: Rules & Goals (Lenses #32–#33)
- **Parlett's Rule Layers:** *Operational* (what players do), *Foundational* (underlying Rust math), *Behavioral* (social sportsmanship), *Written* (tooltips/docs), *Laws* (server rules/config caps), *Official*, *Advisory* (strategy tips), *House Rules* (modpack server tuning).
- **Goals (Lens #32):** Great goals are **Concrete**, **Achievable**, and **Rewarding**, stacked into immediate, short-term, and long-term ladders.
- **The Most Important Rule:** Rules define the goal, enforce fairness, and prevent cheating (hence strict **server authority** in `neutron-sim` and NeoForge packet validation).

### Mechanic 6: Skill (Lens #34 — *Skill*)
- Separate **Real Skills** (aiming lead, dodging AC6 salvos, engineering compact Create plumbing, reading crew/fleet positioning) from **Virtual Skills** (upgraded turret traverse, crystal purity tier, NPC gunner accuracy).
- Balance **Physical** (deck movement, manual loading), **Mental** (thermal budgeting, trade arbitrage, fleet tactics), and **Social** (crew coordination, faction diplomacy) skills.

### Mechanic 7: Chance, Probability & Expected Value (Lenses #35–#36)
- **Schell's Ten Rules of Probability:**
  1. Fractions = decimals = percents.
  2. Probabilities live strictly in `[0, 1]`.
  3. `P = looked_for / possible_outcomes`.
  4. **Enumerate** states when intuition fails.
  5. Mutually exclusive `OR` means **add** (`P(A or B) = P(A) + P(B)`).
  6. Independent `AND` means **multiply** (`P(A and B) = P(A) * P(B)`).
  7. `P(not A) = 1 - P(A)` (essential for multi-turret CIWS intercept math!).
  8. **Sum of multiple linear rolls is a bell curve, NOT flat** (use multi-dice/multi-shot dispersion so outcomes feel consistent yet lively).
  9. Use **pseudo-random / deterministic seeded PRNG** when fairness or replay parity matters (critical for `neutron-sim` determinism!).
  10. *Gombaud's Law:* Players misjudge compound odds — always compute and display honest odds.
- **Expected Value (Lens #35):** `EV = sum(probability_i * value_i)`. Always audit both mathematical EV *and* perceived human value (players feel losses roughly 2× harder than equivalent gains).
- **Skill + Chance Tangling:** Let player skill shift probability distributions (e.g., flares/chaff shift missile lock-drop chance; crystal purity shifts beam stability; EMP overload shifts subsystem scramble duration) rather than pure coin-flip RNG.
