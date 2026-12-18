set shell := ["bash", "-euo", "pipefail", "-c"]

# Helper: run Gradle with JDK 21 if available on multi-JDK Linux hosts, else inherit JAVA_HOME.
_gradle := 'if [ -z "${JAVA_HOME:-}" ] && [ -d /usr/lib/jvm/java-21-openjdk ]; then export JAVA_HOME=/usr/lib/jvm/java-21-openjdk; fi; ./gradlew'
pulumi_org := env_var_or_default("PULUMI_ORG", "icefir")
infra_dir := env_var_or_default("PN_INFRA_DIR", "../project-neutron-infra")
infra_stack := pulumi_org + "/project-neutron-infra/prod"

# List available recipes
default:
    @just --list

# Full local verification gate (docs + workflow + assets + Rust sim + soak + NeoForge mod & JNI/netcode tests)
check: docs-check workflow-test assets-check sim-test sim-soak sim-build mod-build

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

render-sim *args:
    cargo run --release --manifest-path sim/Cargo.toml --bin neutron-render -- --out docs/assets/concept/render-wgpu-live-battle.png {{args}}

# --- Selective Git LFS (Cloudflare R2 Worker managed by private Pulumi repo, D-017) ---

lfs-credentials:
    "{{infra_dir}}/pulumi.sh" stack output --stack "{{infra_stack}}" --json --show-secrets | python3 scripts/lfs/write_credentials.py

lfs-setup:
    scripts/lfs/setup.sh

# --- Simulation (Rust, local-first) ---

sim-test:
    cargo test --manifest-path sim/Cargo.toml

sim-soak:
    cargo test --release --manifest-path sim/Cargo.toml -- --ignored soak

sim-build:
    cargo build --release --manifest-path sim/Cargo.toml

sim-bench:
    cargo bench --manifest-path sim/Cargo.toml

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
