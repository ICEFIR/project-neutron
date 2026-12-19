---
kind: rule
area: platform
last_verified: 2026-12-17
---

# Rules and what enforces them

Prose-only rules drift across sessions. Whenever a defect repeats, add a check whose error names the fix and record it here.

| Rule | Enforced by |
|---|---|
| Docs follow caps, frontmatter, valid links, unexpired plans, valid decision IDs, and no root `CLAUDE.md`/`GEMINI.md` | **Active:** `just docs-check` (`scripts/docs-check.py`, `config/docs-check.toml`) + CI |
| In-game textures, blockstates, models, and `.bbmodel` mockups resolve cleanly | **Active:** `just assets-check` (`scripts/generate_assets.py --check`) + `just workflow-test` |
| Spatial `.ogg` audio is bit-exact Vorbis (mono 3D/stereo 2D, peak ≤0.99) with 1:1 Python/Rust/Java `SoundId` & subtitle parity | **Active:** `just audio-check` (`scripts/generate_audio.py --check`) |
| Every push has parallel gate evidence (`.rc`+`.log` at `HEAD`) and a fresh-agent `Verdict: ready` review | **Active:** `just gates`, `just review-id`, `just verify-patch` + `just workflow-test` |
| Sim math, fluid/thermal, AC6 missiles, armor/ERA, typed shields, carriers/AA, and class TTK stay deterministic | **Active:** `just sim-test`, `just sim-soak`, `just sim-arena` (8-doctrine + 6-class TTK), `just sim-econ-soak` |
| Rust FFI ABI v8 matches Java `ByteBuffer`, `SoundEvent`s, and `CustomPacketPayload` codecs without FFI panics | **Active:** `sim/neutron-ffi` + `FfiRoundTripTest` & `NeutronRuntimeTest` (`just mod-build`) |
| Multiplayer stability holds under salvo saturation, jitter, late-joins, and ship disassembly | **Active:** `just mod-nettest`; **Planned:** multi-client chaos harness |
| Cross-platform native binaries build for Linux/Windows/macOS | **Active (build check):** GitHub Actions matrix (`ubuntu-latest`, `windows-latest`, `macos-latest`); **Planned:** `aarch64` release packaging into `META-INF/natives/` |
| Gameplay code uses Sable sub-level adapter instead of raw world lookups | **Active (boundary):** `SubLevelAdapter` interface; **Planned:** ArchUnit / Checkstyle static check + moving sub-level GameTest |
| No server-only or native-loader leaks on dedicated server/client sides | **Active:** `just mod-gametest` (`runGameTestServer`: live blocks, `/neutron` commands, Rust SIMD) + `NeutronClientMod` (`Dist.CLIENT`) |
