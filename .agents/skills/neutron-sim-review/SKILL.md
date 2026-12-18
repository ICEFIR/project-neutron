---
name: neutron-sim-review
description: Deep review checklist for Project Neutron Rust simulation (`sim/neutron-sim`) and JNI FFI (`sim/neutron-ffi`) changes. Use before landing any solver, SIMD loop, voxel cache, ABI, or FFI change.
---

# Neutron Simulation & FFI Review

## When to use

Load before editing or reviewing any file under `sim/` or `mod/.../sim/`.

## Procedure

1. Read [AGENTS.md](../../../AGENTS.md) and [architecture.md](../../../docs/design/architecture.md).
2. Run `just sim-test`, `just sim-soak`, and `just sim-build`.
3. Inspect every changed line against the checklist below.

## Checklist

- **Zero per-tick heap churn:** Hot loops operate on pre-allocated SoA `Vec` buffers (`MissileBank`, `ShieldVolume`, `FluidVessel`) with no per-entity allocations per tick.
- **Determinism:** No `HashMap` iteration order affecting physics state, no wall-clock `Instant` inside physics math, and `just sim-soak` produces bit-identical state hashes across repeated runs (D-003, D-008).
- **FFI panic & NaN safety:** Every exported `neutron-ffi` symbol wraps in `std::panic::catch_unwind`, bounds-checks direct `ByteBuffer` lengths, and sanitizes `NaN`/`Inf` outputs (D-008).
- **ABI parity:** Any change to `sim/neutron-sim/src/abi.rs` updates `NativeSimBridge.java` offsets, bumps `ABI_VERSION` on breaking changes, and passes `FfiRoundTripTest` (D-002).
- **Zero vanilla entities for missiles:** AC6 missiles and sub-munitions stay strictly in Rust SoA slots (D-007).
