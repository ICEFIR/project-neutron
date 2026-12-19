set shell := ["bash", "-euo", "pipefail", "-c"]

# Helper: run Gradle with JDK 21 if available on multi-JDK Linux hosts, else inherit JAVA_HOME.
_gradle := 'if [ -z "${JAVA_HOME:-}" ] && [ -d /usr/lib/jvm/java-21-openjdk ]; then export JAVA_HOME=/usr/lib/jvm/java-21-openjdk; fi; ./gradlew'
# Helper: incremental Cargo debug builds vs sccache-accelerated release builds (no hardcoded host paths).
_cargo_dev := 'unset RUSTC_WRAPPER; export CARGO_INCREMENTAL=1; cargo'
_cargo_rel := 'export CARGO_INCREMENTAL=0; if [ -z "${RUSTC_WRAPPER:-}" ] && command -v sccache >/dev/null 2>&1; then export RUSTC_WRAPPER=sccache; fi; cargo'
pulumi_org := env_var_or_default("PULUMI_ORG", "icefir")
infra_dir := env_var_or_default("PN_INFRA_DIR", "../project-neutron-infra")
infra_stack := pulumi_org + "/project-neutron-infra/prod"

# List available recipes
default:
    @just --list

# Full local verification gate (docs + workflow + assets + audio + Rust sim + soak + NeoForge mod & JNI/netcode tests)
check: docs-check workflow-test assets-check audio-check sim-test sim-soak sim-build mod-build

# Run multiple verification gates in parallel and record immutable `.rc` + `.log` evidence under .agent-tmp/gates/
gates *args:
    python3 scripts/gates.py {{args}}

# Compute stable Git patch-id and review record path for the current diff against origin/main
review-id *args:
    python3 scripts/verify-loop.py review-id {{args}}

# Verify clean working tree, green gates at HEAD, and a `Verdict: ready` review record before push
verify-patch *args:
    python3 scripts/verify-loop.py verify-patch {{args}}

# Validate docs format, caps, links, frontmatter, and decision IDs
docs-check *args:
    python3 scripts/docs-check.py {{args}}

# Regenerate docs/README.md and docs/decisions/index.md, then validate
docs-check-write:
    python3 scripts/docs-check.py --write

# Unit-test the workflow & verification scripts (`gates.py`, `verify-loop.py`, `docs-check.py`, `generate_assets.py`)
workflow-test:
    python3 -m unittest discover -s scripts/tests -v

# --- Assets & 3D Models (Create palette textures, Minecraft JSON, Blockbench .bbmodel) ---

assets-gen:
    python3 scripts/generate_assets.py --write --check

assets-check:
    python3 scripts/generate_assets.py --check

# --- Procedural Sound Effects & sounds.json (mono 3D spatial + stereo 2D altitude beds) ---

audio-gen:
    python3 scripts/generate_audio.py --write --check

audio-check:
    python3 scripts/generate_audio.py --check

# --- Real 3D Rendering (Blender Cycles OptiX & Rust wgpu live battle viewer, D-015) ---

# Check the selected packed studio file and project part origins into the audit grid.
ship-inspect *args:
    PATH=/usr/bin:/bin:$PATH blender --background --factory-startup --python-exit-code 1 --python scripts/inspect_ships.py -- {{args}}
    python3 scripts/hull_profiles.py {{args}}

# Validate one shot and build the offline paired crop viewer.
ship-audit *args:
    python3 scripts/ship_audit.py {{args}}

# Pair close-ups of the concept art and Cycles output for visual review (Pillow).
compare-blender *args:
    python3 scripts/compare_blender.py {{args}}

render-blender *args:
    PATH=/usr/bin:/bin:$PATH blender --background --python-exit-code 1 --python scripts/render_blender.py -- {{args}}

# Apply Pass 5 satin-metallic, curved hex-ripple & Battleship citadel upgrades and refresh latest-compare.html
render-skybattle-pass5 *args:
    PATH=/usr/bin:/bin:$PATH blender --background --factory-startup --python-exit-code 1 --python scripts/upgrade_skybattle_pass5.py -- {{args}}
    python3 scripts/build_compare_page.py

# Regenerate the permanent bookmarked Before / After visual comparison page (docs/assets/concept/latest-compare.html)
compare-page *args:
    python3 scripts/build_compare_page.py {{args}}

render-sim *args:
    {{_cargo_rel}} run --release --manifest-path sim/Cargo.toml --bin neutron-render -- --out docs/assets/concept/render-wgpu-live-battle.png {{args}}

# Launch the standalone interactive Rust egui + wgpu Fleet Battle Sandbox (pass `--headless-smoke` for CI)
render-lab *args:
    {{_cargo_rel}} run --release --manifest-path sim/Cargo.toml --bin neutron_lab -- {{args}}

# --- Selective Git LFS (Cloudflare R2 Worker managed by private Pulumi repo, D-017) ---

lfs-credentials:
    "{{infra_dir}}/pulumi.sh" stack output --stack "{{infra_stack}}" --json --show-secrets | python3 scripts/lfs/write_credentials.py

lfs-setup:
    scripts/lfs/setup.sh

# --- Simulation (Rust, local-first with incremental dev & sccache release caching) ---

sim-test:
    {{_cargo_dev}} test --manifest-path sim/Cargo.toml

sim-soak:
    {{_cargo_rel}} test --release --manifest-path sim/Cargo.toml -- --ignored soak

sim-arena *args:
    {{_cargo_rel}} run --release --manifest-path sim/Cargo.toml --bin neutron_balance -- arena --config-dir config/balance {{args}}

sim-econ-soak *args:
    {{_cargo_rel}} run --release --manifest-path sim/Cargo.toml --bin neutron_balance -- econ-soak --config-dir config/balance {{args}}

# Automated Ship Sea-Trial & Survival Certification across all ship archetypes (pass `--ship <id>` to filter)
ship-trial *args:
    {{_cargo_rel}} run --release --manifest-path sim/Cargo.toml --bin neutron_balance -- ship-trial --config-dir config/balance {{args}}

sim-build:
    {{_cargo_rel}} build --release --manifest-path sim/Cargo.toml

sim-bench:
    {{_cargo_rel}} bench --manifest-path sim/Cargo.toml

# --- Local Disk & Build Cache Hygiene ---

disk-status:
    @df -h .
    @du -sh sim/target mod/build mod/.gradle .agent-tmp studio docs/assets 2>/dev/null || true
    @if command -v sccache >/dev/null 2>&1; then (sccache --show-stats | sed -n '1,12p') || true; fi

disk-clean-scratch:
    @find .agent-tmp/gates -mindepth 1 -maxdepth 1 -mtime +7 -exec rm -rf {} + 2>/dev/null || true
    @rm -rf .agent-tmp/balance-reports 2>/dev/null || true
    @echo "Cleaned stale gate logs (>7d) and ephemeral balance reports (incremental caches preserved)."

# --- Minecraft Mod (NeoForge 1.21.1, local-first) ---

mod-build: sim-build
    cd mod && {{_gradle}} test build

mod-gametest: sim-build
    cd mod && {{_gradle}} runGameTestServer

mod-nettest: sim-build
    cd mod && {{_gradle}} test --tests '*NetStability*' --tests '*FfiRoundTrip*'

run-client: sim-build
    cd mod && {{_gradle}} runClient

run-server: sim-build
    cd mod && {{_gradle}} runServer
