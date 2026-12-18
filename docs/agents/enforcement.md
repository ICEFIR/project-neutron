---
kind: rule
area: platform
last_verified: 2026-12-18
---

# Rules and what enforces them

Prose-only rules drift across sessions. Whenever a defect repeats, add a check whose error names the fix and record it here.

| Rule | Enforced by |
|---|---|
| Every numbered ship comparison has one matching reference, in-frame points and the reviewed image bytes | **Active** via `just workflow-test` for both inventories and `just ship-audit` for one selected shot in `scripts/ship_audit.py`. Visual judgments require direct inspection. |
| S45 has four iron clamp hits alternating with three sight insets on the painted grid. S29, S44, S48 and S49 center rays hit gear brass, breech gold, winding copper and the cyan conductor material respectively. Leviathan L13–L15 hit amber sight glass and L16 hits the gold rail | **Active** via `surface_table` in `just ship-inspect`. Compare the crop against the proposed game material separately. |
| Skybattle has seventeen separate missile rigs with jackets recessed into their nose caps, centers outside the shield and four nose centers on the sphere paired with four hot contacts. One incoming nose projects within eight pixels per axis of (845,650) in front of the field. At S58 the nose to jacket end spans 12–20 pixels right and 2–8 up | **Active** via `check_salvo` in `just ship-inspect`. Check trails visually and test motion separately. |
| Each Skybattle river finish uses a full 16×16 tile per top face and at least 16 distinct whole-texel offsets | **Active** via `check_river_tiles` in `just ship-inspect`. Check the bank transition with low camera renders. |
| Skybattle quarter plating steps inward twice below the belt. The key reaches the visible side, meshes cast shadows and three rear plates and three gold bands with insulators retain five steps per shoulder | **Active** via `check_sky_shadows` and `check_profiles` in `just ship-inspect`. Check contrast in matched passes. |
| Every Skybattle and Leviathan ID has a material target, confidence and supporting cues. Rear accelerator collars, lugs, siege recoil rails and glass joints use yellow gold | **Active** via `just workflow-test` for [material choices](../design/ship-materials.md) and `check_gold` during `just ship-inspect`. Inspect graded pixels separately. |
| Both ships’ surfaces retain zero metallic and coat, high roughness, low specular, flat normals and nearest filtering | **Active** via `check_block_finish` in `just ship-inspect`. Inspect painted highlights and wear using the [surface guide](../design/assets-and-models.md#matte-block-surfaces). |
| Skybattle rear pilot, bearing, muzzle, stern post, drive plug and both near rotor centers stay within ten pixels per axis of their painted stations at 1344 × 756. Both triangular plates retain one continuous slope apiece. Coaxial bearings, terminal joint and square shield steps survive | **Active** via `check_framing` and `check_sky_mount` in `just ship-inspect` for the saved review pose. |
| Forward accelerator bands retain continuous diagonal shoulders. Each of three square siege bores has 14 barrel modules, seven recoil sections and two cyan pairs between chamfered housings. The hull spans 96 blocks with six bridge decks. Alpine tiles stay packed at 16×16 | **Active** via `just ship-inspect` for Skybattle and `just ship-inspect --scene super-cannon` for siege. Check the visual scale with the [concept art to 3D skill](../../.agents/skills/concept-art-to-3d/SKILL.md). |
| Leviathan mouth centers, near hub, upper bridge pane, mast, forward secondary turret and both loads stay within 20 pixels per axis of the painted stations. Both load centers and samples 0.55 blocks below them remain visible past the gear | **Active** via `check_framing` in `just ship-inspect --scene super-cannon`. Camera rays ignore each load’s own hoist, smoke and scenery. |
| The crane posts and lifting assemblies have continuous bounding boxes back to the girders | **Active** via `Ship.check_hoists` during siege generation and `just ship-inspect --scene super-cannon` on the saved scene. This checks separation in the static pose. |
| The Leviathan triple mount has three evenly spaced, level and parallel bore centerlines with aligned muzzle faces | **Active:** `battery_axes` in `scripts/cinematic_ships.py` checks the cradle and modeled sleeves during `just render-blender --scene super-cannon` |
| Skyship rotor discs clear the gears, both struts avoid all four blade planes and siege gantry supports clear the gears and ammunition | **Active:** `Ship.check_clearance` in `scripts/cinematic_ships.py` during `just render-blender --scene skybattle` and `--scene super-cannon` |
| Docs follow caps, frontmatter, valid links, unexpired plans, valid decision IDs, and no root `CLAUDE.md`/`GEMINI.md` | **Active:** `just docs-check` (`scripts/docs-check.py`, `config/docs-check.toml`) + CI |
| In-game textures are valid 16×16/32×32 PNGs, all blockstate/model/texture refs resolve, and `.bbmodel` mockups are valid | **Active:** `just assets-check` (`scripts/generate_assets.py --check`, pure stdlib) + `just workflow-test` + CI |
| Every push has auditable parallel gate evidence (`.rc` + `.log` at exact `HEAD`) and a fresh-agent `Verdict: ready` review record for its patch ID | **Active:** `just gates` (`scripts/gates.py`), `just review-id` / `just verify-patch` (`scripts/verify-loop.py`), tested by `just workflow-test` + CI |
| Simulation math, fluid/thermal solvers, AC6 missiles, interception, and shield/EMP physics stay deterministic, bounded, and leak-free | **Active:** `just sim-test` + `just sim-soak` (500-missile × 2000-tick battle soak asserting <5 ms step budget, zero `NaN`/`Inf`, bit-identical deterministic hash) + CI |
| Rust FFI ABI matches Java `ByteBuffer` layout and never panics across FFI | **Active:** `sim/neutron-ffi` unit tests + live Java ↔ Rust `FfiRoundTripTest` (`just mod-build`) + CI |
| Multiplayer stability holds under salvo saturation, packet loss, jitter, late-joins, chunk unloads, and ship disassembly | **Active (budgeting):** `just mod-nettest` (`NetStabilityTest`); **Planned (chaos):** multi-client rejoin & ship-disassembly harness + `/neutron perf` & `/neutron stress` |
| Cross-platform native binaries build for Linux/Windows/macOS | **Active (build check):** GitHub Actions matrix (`ubuntu-latest`, `windows-latest`, `macos-latest`); **Planned:** `aarch64` release packaging into `META-INF/natives/` |
| Gameplay code uses Sable sub-level adapter instead of raw world lookups | **Active (boundary):** `SubLevelAdapter` interface; **Planned:** ArchUnit / Checkstyle static check + moving sub-level GameTest |
| No server-only or native-loader leaks on dedicated server/client sides | Planned: NeoForge `runGameTestServer` + `runClient` smoke checks |
