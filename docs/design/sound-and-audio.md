---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Project Neutron — Sound, Music & Spatial Audio Design

## Summary

Project Neutron treats audio as an **active gameplay and worldbuilding system**, not decorative noise. Grounded in Christopher W. Totten's *Architectural Approach to Level Design* (Ch. 13: *Sound, Music, and Rhythm*) and Jesse Schell's *Art of Game Design* (Lenses #63–#66 *Juiciness / Feedback* and #94 *Indirect Control via Music*), every cannon shot, honey leak, emergency valve turn, drydock weld, and empire sky-city carries a distinct, legible sonic signature—driven deterministically by the Rust simulation (`neutron-sim`) over the zero-copy `EVT_AUDIO_EMIT` stream.

## Design Pillars

- **Sound Maps to Touch (Tactile Weight):** Heavy brass breeches, iron valve wheels, viscous honey leaks, and `800mm+` Leviathan cannons convey physical mass and material resonance that voxel geometry alone cannot deliver.
- **Diagnose by Ear (Sound as Gameplay Feedback & Narrative Indicator):** Crewmates on a smoke-filled, pitching Create: Aeronautics deck locate severed steam lines, glugging honey pipes, overheating barrels, and EMP arcs purely by 3D Sable ship-local sound—and hear shield integrity dropping as hex-impact pitch rises.
- **Sound as Reward:** Cranking a red Emergency Isolation Valve abruptly silences a screaming leak; completing a Drydock Blueprint repair triggers pressure equalization and a resonant shipyard bell/horn.
- **Anti-Clip Fleet Scale (Zero-GC Voice Budgeting):** Instead of spamming Minecraft's ~247 OpenAL sources during 120-missile AC6 salvos, Rust coalesces, staggers, distance-muffles, and priority-budgets (`P0–P3`) every combat and ship audio cue before crossing JNI.

## 1. Acoustic Identity of the 3 Altitudes & Empires

Players identify their altitude and geopolitical region with their eyes closed through paired **2D ambient beds** (non-directional atmosphere) and **3D localized acoustic landmarks**:

| Region / Empire | Altitude | 2D Ambient Bed | 3D Spatial Landmarks |
|---|---|---|---|
| **Karaz-Grom** *(Dwarves)* | `Y = -64..140` *(Underground & Peaks)* | Cavern stone reverb, low tectonic sub-hum, warm forge draft | Colossal **Mega-Drill** rhythmic thrum, iron anvil clangs, viscous **amber-honey pump** chugs, echoing brass cavern horns |
| **Imperium of Solis-Ferrum** *(40K Human)* | `Y = 63..130` *(Surface Metropolises)* | Cathedral wind-tunnel resonance, distant steam-stack hiss, bustling concourse murmur | Heavy **Gothic bronze bells**, rhythmic **Manufactorum press stamps**, departure war-horns, caged-crystal crackle inside *Scholastica Arcana* |
| **Aethel-Vael** *(High Elves)* | `Y = 180..320` *(Floating Sky-Cities)* | Crisp high-altitude wind shear, airy open-sky silence with soft harmonic shimmer | Spinning **Ley-Spire Lift-Rings** humming in musical fifths, crystalline wind-chimes, glass-harmonic Collegium domes |
| **Minor Branches & Wilds** | `Y = 64..220` | Forest canopy wind (*Sylvanari*); howling cloud-canyon crosswinds (*Corsairs*) | Wooden chimes & living-timber hull creaks (*Sylvanari*); rattling scrap & sputtering boilers (*Cloud-Reavers*); groaning metal & distant klaxons (*Derelict Hulks*) |

## 2. Combat, Ordnance & Shield Audio

Weapon scale uses **multi-stage acoustic envelopes** and **distance-dependent low-pass rolloff** rather than crude volume boosting:

- **Dwarven Heavy & Leviathan Cannons (`380mm–800mm+`):**
  - *Close:* Sub-bass breech punch (`40–90 Hz`) → sharp muzzle crack → hydraulic **honey-damper** recoil groan → brass shell casing clatter → 3-second rolling sky/mountain echo.
  - *Distant (`120–400m`):* Speed-of-sound delay + automatic low-pass muffle arriving as ominous rolling thunder after the muzzle flash.
  - *Sloped Armor Ricochet (`weapon.armor_ricochet`):* High-velocity metallic *ZING-PING!* harmonic whine when grazing kinetic shells bounce off angled Runic-Steel or Golden Kinetic Deflector fields.
  - *Reactive Armor Counter-Blast (`weapon.era_detonate`):* Sharp directional outward snap-crack + metallic brick-clatter when armed ERA tiles detonate to defeat an incoming AP shell or AC6 missile.
- **Human Physical AC6 Missiles, Armored Sky-Torpedoes, CIWS & Railguns:**
  - *AC6 VLS Salvo:* Staggered `40–70 ms` ripple cold-launch *thump-thump-thump* → tearing solid-rocket roar → cockpit proximity lock warble.
  - *Prow & GIGANTUAN Sky-Torpedoes (`weapon.torpedo_launch`):* Monumental pneumatic prow-tube *WHOOOM-CLANK!* → deep low-frequency rumbling booster roar as the armored hull-sized torpedo slides clear of the cathedral prow.
  - *CIWS / Rotary Flak:* Mechanical barrel spin-up whine → high-RPM *BRRRT* burst → metallic flak *pop-crack* intercepts.
  - *Railgun:* Rising electromagnetic capacitor charge → supersonic whip-crack sonic boom.
- **High Elven Arcane Missiles, Beams & Hex-Shields:**
  - *Arcane Energy Missiles:* Crystalline harmonic release + singing weaving stereo trails.
  - *Spell-Prism Beam:* Resonant focus hum pitching upward with barrel/lens heat into hull vaporization sizzle.
  - *Hex-Shields & EMP:* Struck tempered-glass/bell impacts whose **pitch climbs as shield pool depletes**; overload unleashes a crystalline shatter cascade; EMP deals a downward power-drain *BWWOOOM* + crackling violet static.

## 3. Partial Battle Damage, Diegetic `D-016` & Blueprint Drydock Audio

Tied directly to `sim/neutron-sim/src/ship_graph.rs` and [vision.md](vision.md):

| Event / State | 3D Sable-Local Sound Cue | Gameplay Purpose |
|---|---|---|
| Severed Coolant / Steam Pipe | High-pitched pressurized **steam scream** loop | Locates hidden pipe breaches in smoke by ear |
| Breached Honey-Coolant Tank | Thick rhythmic **glugging amber-honey leak** loop | Distinguishes viscous hydraulic leaks from steam |
| Overheating Gun Barrel | Metallic *tink-tink-creak* thermal expansion ticking | Warns gunners before coil quench / breech jam |
| EMP-Stunned Subsystem | Dead relay clicks + violet **EMP arc pop** | Signals temporary disable vs. permanent structural loss |
| Hull Critical / Sable Derelict | Deep groaning hull steel/timber stress creaks | Announces mission-kill / boarding window |
| **Emergency Isolation Valve (`D-016`)** | Gritty iron wheel crank (*CLUNK-skree-CLUNK*) + instant leak cut | Tactile hands-on confirmation & immediate audio relief |
| Manual Shell Breech Lock | Heavy brass slide + latch slam + pneumatic hiss | Reinforces physical Tier 1 crew work |
| Radar Sweep & Fire-Control Lock (`diegetic.radar_ping`) | Crisp Auspex / nautical sonar-radar chime + lock chirp | Signals target acquisition & proximity fuse sync |
| **Drydock Repair (Dwarven)** | Molten forge quench hiss + heavy pneumatic hammer strikes | Empire materialization identity |
| **Drydock Repair (40K Human)** | Electric arc-welder sizzle + pneumatic rivet gun | Empire materialization identity |
| **Drydock Repair (High Elven)** | Rising crystalline harmonic chord arpeggios | Empire materialization identity |
| **Drydock Pass 3 Complete** | Simultaneous valve pressure equalize + **Shipyard Completion Horn/Bell** | Celebratory reward confirming full seaworthiness |

## 4. Dynamic Adaptive Music (4 Stems)

Music smoothly cross-fades 4 stems driven by live server/client state, ducking `-4 dB` briefly on `P0` combat transients (Leviathan fire, shield shatter):

1. **Layer 0 (Altitude Bed):** Sparse atmospheric strings/drones below; airy winds/harps above.
2. **Layer 1 (City & Trade Warmth):** Active inside Safe Harbor bubbles (*Dwarven* low brass & anvil pulse; *Human* pipe-organ & snare; *High Elven* glass-harmonica & harp).
3. **Layer 2 (Contact & Missile Lock):** Tight pulsing rhythmic bassline entraining crew urgency on enemy contact.
4. **Layer 3 (Broadside / Siege Climax):** Full fleet-engagement swells scaling with active ordnance intensity.

## 5. Technical Architecture & Generation Pipeline

### Rust-Driven Zero-GC Audio Bus (`EVT_AUDIO_EMIT`, ABI v8)
- **Packed 32-byte `RawEvent`:** `opcode = EVT_AUDIO_EMIT (8)`, `tag_or_bloc = (priority << 16) | (empire_style << 8) | sound_id` (`32` canonical events across `60` bit-exact Vorbis `.ogg` files, including `weapon.carrier_catapult` and `weapon.aa_flak_airburst`), `primary_u64 = sub_level_id` (`0` = Overworld), `a/b/c = local_pos[0..3]` (`f32` bits), `d = (gain_u8 << 24) | (pitch_u8 << 16) | (muffle_u8 << 8) | delay_ticks_u8`.
- **NeoForge 1.21.1 Runtime Delivery:** All `32` events register 1:1 in `NeutronSounds` (`DeferredRegister<SoundEvent>`), travel server → client in `NeutronSimEventsPayload` gated by per-player `NetworkBudgetManager` (`P0–P3`), and resolve ship-local coordinates via `SubLevelAdapter.toWorldPos(...)` in `NeutronClientEventDispatcher`.
- **Deterministic Priority & Coalescing (`sim/neutron-sim/src/audio.rs`):**
  - `P0` (*Critical — never dropped*): Shield shatter, Leviathan fire, EMP discharge, isolation valve toggle, derelict transition, drydock complete.
  - `P1` (*Combat — same-tick spatial coalescing within `8m`, plus `0/1/2`-tick AC6 ripple staggering*): Missile ripple launches, hull hits, shield impacts, flak bursts.
  - `P2` (*Ship loops — hard-capped per ship*): Pressurized steam vents, honey leaks, drydock welding/forge/weave cycles.
  - `P3` (*Distant / ambient*): Distant cannon thunder with speed-of-sound delay (`delay_ticks`) and occlusion/distance muffle (`muffle_u8`).
- **Hard Tick Budget:** `AudioCoalescer` enforces a deterministic per-tick emission cap (`MAX_AUDIO_EVENTS_PER_TICK = 48`) by priority tier so large fleet battles never clip Minecraft's OpenAL mixer or flood multiplayer packets (`D-008`).

### Two-Tier Asset Generation Pipeline
1. **Tier 1 — Deterministic Procedural DSP (`scripts/generate_audio.py`):** Uses `numpy` + `scipy.signal` + `ffmpeg` (loudness normalized, mono 44.1 kHz `.ogg` for 3D spatial sounds, stereo `.ogg` for 2D beds) to synthesize all combat, shield, damage, diegetic control, drydock, and altitude bed SFX plus `mod/src/main/resources/assets/neutron/sounds.json`. Verified by `just audio-gen` / `just audio-check`.
2. **Tier 2 — Studio Masters & Adaptive Music Stems (`studio/audio/` via R2 LFS):** Full orchestral/choral adaptive music stems and live recorded foley masters live in Cloudflare R2 Git LFS (`D-017`) and bake down via `ffmpeg` into lightweight mod `.ogg` assets.

## Invariants

- Every 3D spatial `.ogg` asset registered in `sounds.json` must be **mono** (Minecraft/OpenAL cannot spatialize stereo buffers cleanly); only 2D ambient beds and music stems use stereo.
- Every `SoundId` emitted by `neutron-sim` (`audio.rs`) must have a verified entry in `mod/src/main/resources/assets/neutron/sounds.json` and matching `.ogg` files validated by `just audio-check`.
- `AudioCoalescer` never allocates on the tick hot path and never exceeds its deterministic per-tick voice budget.
