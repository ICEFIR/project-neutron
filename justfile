set shell := ["bash", "-euo", "pipefail", "-c"]

# Helper: run Gradle with JDK 21 if available on multi-JDK Linux hosts, else inherit JAVA_HOME.
_gradle := 'if [ -z "${JAVA_HOME:-}" ] && [ -d /usr/lib/jvm/java-21-openjdk ]; then export JAVA_HOME=/usr/lib/jvm/java-21-openjdk; fi; ./gradlew'

# List available recipes
default:
    @just --list

# Full local verification gate (docs + Rust sim + soak + NeoForge mod & live JNI/netcode tests)
check: docs-check sim-test sim-soak sim-build mod-build

# Validate docs format, caps, links, frontmatter, and decision IDs
docs-check *args:
    python3 scripts/docs-check.py {{args}}

# Regenerate docs/README.md and docs/decisions/index.md, then validate
docs-check-write:
    python3 scripts/docs-check.py --write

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
