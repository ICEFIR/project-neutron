---
kind: plan
area: gameplay
status: draft
last_verified: 2026-12-18
expires: 2027-03-01
---

# Cannon assembly prototype

## Goal

For the M2–M4 weapons work, test whether players can build, extend and repair a detailed naval gun on a flying ship through the [wrench interaction](../design/vision.md#6-modular-big-cannons-customizable-kinetic-weapons-ammo-logistics-ac6-missiles--interception). Use the [art direction and reference shots](../design/assets-and-models.md#sub-block-detailing) to judge scale and readability.

## Prototype sequence

1. **Author one kit.** Build a bed, breech, repeatable barrel, coil and muzzle. Mark the local bore axis, pivot, socket faces and occupied footprint. Include the paired triangular supports in the bed module. Test that each incline survives export as a flat face and that placing the bed needs no separate sculpting. Preview a single barrel and a twin mount. Reuse the same connection rules on an engine casing with a service port.
2. **Try two placement methods.** Compare single-section wrench placement with dragging a run from the same socket. Ask a new builder to make an eight-section gun, extend it to twelve, duplicate it and replace a middle section. Record actions, time, errors and how often they need help. Keep single placement for repairs. Decide whether drag placement helps enough to ship.
3. **Validate placement on the server.** Test Sable-local alignment, incompatible calibers, missing material, obstructed recoil, and two builders claiming the same socket. A failed request must leave both the world and inventory unchanged. A successful copy consumes the full bill once. Verify disassembly and late join on a moving ship.
4. **Compare rendering costs.** Capture the same gun at deck, chase and fleet distances. Compare generated connected cuboids with instanced detail on the coils and moving parts. Check seams, recoil, silhouette, texture shimmer, and whether fine offsets survive the JSON and Blockbench round trip. Verify the [matte block surfaces](../design/assets-and-models.md#matte-block-surfaces) under daylight and in shade with ordinary textures. Check that brass collars, iron cheeks and copper lines remain distinct without a shader pack. Record draw calls, frame time, memory and bytes synced for one gun and a broadside.
5. **Prove combat parity.** With the same functional assembly and inputs, removing cosmetic detail must leave firing axes, hit results, recoil and cooling unchanged. Extending the functional barrel must update the server simulation. Check the muzzle and moving parts against the occupied envelope through the supported elevation range.

## Exit

Keep the simplest placement and rendering combination that passes the build, multiplayer and visual checks. Record measured tradeoffs, chosen precision and distance thresholds in the design docs. Retire this plan after the prototype.
