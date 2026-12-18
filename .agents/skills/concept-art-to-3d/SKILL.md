---
name: concept-art-to-3d
description: Turn concept art into reusable editable 3D models and cinematic scenes. Use for modeling from paintings, rebuilding existing geometry, close-up fidelity and mechanical reviews, or iterating renders against a reference. Also supports report-only audits. Gameplay conversion is a later stage.
---

# Concept art to 3D

Deliver an editable scene, review renders, evidence for the geometry and a comparison against the original. A request for analysis alone stops at the report. Use any capable 3D application, image viewer and text editor. Preserve existing source assets and the user's requested checkpoints.

Work on one reference and its corresponding model at a time. Keep the camera, landmarks, viewer and findings specific to that pair. Start with full-frame proportions, then assemblies, then small details. Finish with a list of unresolved differences and respect the requested review order. Never advance to a second subject because the first ran out of numbered parts.

## Choose the entry point

- **From scratch** — Inventory the painting first. Make an initial model and use its review frame as the first candidate.
- **Reconstruction** — Inspect the existing scene, cameras, materials and earlier findings. Preserve useful assemblies, replace incompatible geometry and check the saved model against its published frame.
- **Audit only** — Compare the supplied materials without modifying the model. Identify any missing view or unavailable file.

## Start with the large shapes

After confirming the sources and before inventorying fittings, use the [proportion and comparison procedure](references/proportions.md). Trace the hull or structure in the full frame, fit a plain blockout, and compare length, width, depth, taper and the placement of each major volume in separate views. Record uncertain dimensions as ranges or alternatives. Keep the silhouette review separate from the detail counts. Stop adding fittings while a large shape still needs a camera or geometry correction. Repeat this check after assembly and grading.

## Establish the evidence

1. Identify the original, candidate, dimensions, revision or file digest, intended shot and relevant design documents. Verify that the original is the actual painting and that the candidate is the intended frame. If the painting is unavailable, leave fidelity pending. If starting from the painting alone, complete the reference inventory before pairing crops.
2. Review each entire frame before details. Mark the horizon, extreme points, near and far anchors, overlaps, negative space, subject size, light direction and shadow groups. Compare silhouettes and depth layers including background, atmosphere, effects and scale cues. A shifted camera can alter every apparent length.
3. Freeze a numbered inventory from the original. Reuse existing IDs. Scan overlapping tiles left to right, then follow each physical system end to end. Include small fittings, seams, repeated instances, hidden interfaces and light sources. Record count and exceptions for repeated families. Assign new IDs to uncovered features and list candidate-only additions separately. Keep unresolved identities visible.
4. Locate each item independently in both frames. Record top-left-origin points or boxes with the grid size. Mark the expected region for an absent part. Inspect the whole assembly, a close pair at comparable scale and native pixels. Start at 2–4× for small cues. For ambiguous profiles, inspect a 6× context crop and a 10× nearest-neighbor detail from the original using the [step and slope test](references/proportions.md#distinguish-a-flat-slope-from-steps). Zoom cannot recover hidden detail. Avoid generated reconstructions as evidence. If a point lands on a neighbor, correct it and recheck before scoring.

## Decide what the image supports

For every item apply the [material selection procedure](references/materials.md#infer-a-build-material). Record visible shape, material cues and attachment in the original, how the candidate differs, and a concrete next check. Distinguish structural blocks, placed modules, moving parts, fine geometry, surface detail and transient effects. Separate a bright reflection from a self-lit surface by following nearby highlights, shadows and spill. Treat a named substance or internal mechanism as an inference unless another source establishes it.

Follow connections through parent, support, input, motion or effect, output and service access. Ask what would have to be true for the proposed role to work. Trace a pipe to both ends, check a chain against its lifting points, and check a beam against its emitter and target. Compare repeated axes at both ends. Three muzzles staggered in screen space can be a level row in perspective. Test a competing explanation against the original before changing geometry.

When the still is ambiguous, inspect neutral front, side, overhead or section views with occluders documented. Use local coordinates for axes and pivots. Separate a static test from swept clearance over rotation, travel, recoil and loading. Record the objects, pose, method, units and limits of each test. A few rays cannot certify a whole volume. Without geometry, mark motion unverified and describe the test that would settle it.

## Lock the visual language before adding detail

Write down what the subject must look like from across the room. Identify three or four silhouette cues, the scale of the smallest repeating pattern and which edges remain sharp. When a new revision loses that character, correct the geometry first. A pixel filter on the final frame cannot give a round tube a stepped silhouette.

For a Minecraft brief, use the [block silhouette and material guidance](../../../docs/design/assets-and-models.md#block-silhouettes-in-cinematic-shots). Run the following review after the blockout and again on the graded frame.

- At about 320 pixels wide, check the hull, weapon, machinery and terrain separately. Look for unbroken smooth cylinders, thin rails dominating the mass, rounded shoulders and evenly spaced glowing dots. Restore broad square faces, visible courses and stepped corners in the local build grid. Tilt the assembled grid around its real pivot.
- In an end view, trace the bore and each surrounding jacket. Preserve the opening and the axis through profile changes. Keep square outlines for small bosses. Use the recorded profile for each family. Separate continuous planar cuts from actual stairs. Look for repeated top faces and riser shadows before adding treads. Check the [slope test](references/proportions.md#distinguish-a-flat-slope-from-steps) on both sides. Keep individual gear teeth. Check corners at the actual motion envelope.
- At 2–4×, check the pattern on each face, shadow side and joint. Use aligned texels, limited shade steps and small fittings attached to larger modules. Confirm UV orientation on end caps. Give fluids a shared texture coordinate system so adjacent segments agree. Keep continuous gradients in lighting and atmosphere where appropriate.
- Use the [material review](references/materials.md) to separate depicted metal from the shader response. For Project Neutron apply the [matte block direction](../../../docs/design/assets-and-models.md#matte-block-surfaces). Check repeated highlights across adjacent blocks with the camera and lights fixed.
- Inspect one luminous contact with bloom reduced. It should have a readable stepped outline and a distinct center. Build the ring in its own grid before orienting it in space. Compare against the approved frame side by side and record both improvements and regressions.

## Review the environment as a set of parts

Pair one foreground, middle-distance and horizon crop. Trace the river width, bank breaks, tree crowns, cliff courses, snow line, cloud undersides and distant silhouettes where present. Record which survive at shot size. For block terrain inspect a sample patch near ground level as well. Verify the top, side and adjacent tile at a shared edge, texel density, tree scale and contact shadows. Compare shallow and deep water in direct and reflected light. Record surface shading separately from actual depth, transparency and flow. Judge the frame again with atmosphere enabled. A detailed texture hidden by fog cannot close a missing silhouette.

[Compare atmospheric depth](references/materials.md#compare-atmospheric-depth) and follow each smoke trail from launch to impact.

## Build the scene

1. **Solve scale and camera together.** Pick a visible scale anchor and record units, local forward/up, origin and any inferred depth. Block out the largest forms with simple solids. Use a locked comparison camera at the source aspect ratio. Match near and far landmarks, horizon, overlap and negative space. Compare a flat silhouette and neutral orthographic views. Test lens, camera position and subject rotation before distorting rigid parts. Preserve a plausible unseen side and label guesses.
2. **Build connected assemblies.** Give each reusable assembly a named parent and pivot. Map inventory IDs to parts or named groups. Fit the major envelope and attachment planes first, then bearings, working openings, rails and service paths. Instance repetitions with explicit count, pitch and end conditions. Model relief that affects silhouette, contact shadows, parallax or motion. Put remaining wear and small color variation in the material. Check seams and intersections from outside the hero view.
3. **Prove the pose.** Check mounts, space around moving parts, sightlines and support at rest. Exercise any promised motion through its extremes and intermediate positions. Use a deliberately misaligned part to test automated checks in a disposable copy. Resolve unsupported pieces and collisions before polishing. A still need not have a working rig. Describe the limit of the test.
4. **Separate materials and lighting.** Inspect neutral diffuse, reflective and emissive surfaces before grading. Match roughness, edge wear, pattern size, texel density and variation across instances. Compare lit and shaded faces of the same material. Build key, fill, rim and local bounce, then atmospheric depth, effects and restrained bloom. Keep a clean view without transient effects. Check the background and foreground at both full size and thumbnail scale.
5. **Iterate against evidence.** Render inexpensive previews to scratch. For each open ID record the suspected cause, change one related group, render again, compare the exact regions and look for regressions elsewhere. Inspect obscured parts from another angle while retaining their hero-view visibility verdict. Continue until the requested cues hold, or document a concrete unresolved dependency. Keep the strongest coherent scene. Never inflate a verdict to finish a checklist.
6. **Package the result.** Save the editable scene, linked or packed resources, named camera and settings, final render and comparison. Reopen the scene in a fresh process, check dependencies and repeat critical geometry checks. Verify the final frame at delivery resolution. Preserve large files using the project's asset policy.

## Deliver and repeat

Use one row per ID. A table can join the original inventory and comparison by stable ID.

| ID and part | Original point and cue | Candidate point and difference | Visual result | Role and evidence | Next check or correction |
|---|---|---|---|---|---|
| A01 bearing | 210,90 dark seat around gold center | 230,85 flush dark plate | Partial | Possible pivot, only one side visible | View both cheeks end-on and compare axle centers |

Use **Close** for surviving identifying cues, **Partial** for a changed read, **Missing** for an absent defining cue and **Obscured** for insufficient visibility. Keep any unexamined items pending and report them separately. Never count an occluded part as a verified match. Separate visual verdicts from mechanical findings and proposed fixes.

Check the exact ID set, duplicates, coordinates, counts, image identities and paired crops. Revisit disagreements at full resolution. Prioritize broken attachments and impossible motion, then silhouette and lighting, then surface detail. State what remains unverified. For an audit request deliver the report before editing assets. When revisions are requested, keep the source fixed, work in scratch, compare the changed part and its neighbors, then recheck the whole shot. Never carry ratings to a changed candidate without review.

## Future gameplay handoff

Record units, pivots, attachment faces, material slots, reusable modules, motion envelopes and proposed roles. Keep artistic subdivisions separate from player placement units. For Minecraft, a detailed barrel run could be placed with a wrench while the renderer supplies sub-block ribs. Use the [assembly plan](../../../docs/plans/cannon-assembly.md) to distinguish design hypotheses from playable features. Runtime export, crafting, collision, authoritative simulation and the build–operate–repair loop are future work. Do not claim playability from a render.

## Project Neutron application

- Begin with the [numbered original inventory](../../../docs/design/ship-anatomy.md), [comparison](../../../docs/design/ship-comparison.md), [design intent](../../../docs/design/vision.md) and [model conventions](../../../docs/design/assets-and-models.md). Review S01–S60 and L01–L64 for the two current frames. The method also applies to new scenes with their own inventories.
- The three comparison commands default to Skybattle. Append `--scene super-cannon` for a separate Leviathan review. From the repository root run `just ship-audit` to validate the recorded pairs and generate a local offline viewer. Open the printed HTML file, select each ID and switch between detail and context. At 6× and 10× compare corresponding lit and shaded patches. The 8×8 median follows each click independently and samples the original files before overlays. The RGB is display color under the shot lighting. Keep those measurements separate from the material assignment. Use the 64 and 32 pixel windows for extra context on narrow screens. Click either pane to center on a neighboring detail, then recenter both to check the recorded pairing. A failed digest means the old comparison cannot describe the current images. Inspect the new frames independently before updating coordinates, findings, counts and digests. The validator checks structure and identity only.
- For alternative frames use `just compare-blender --render-dir .agent-tmp/blender-preview` for a first look. Those regions alone do not cover the inventory. If a new shot changes framing, remap points. Use the repository's scratch and LFS rules. No Blender session is needed to inspect the saved images.

- With Blender and the selected LFS scene, run `just ship-inspect`. Review the equal-scale plan and side profiles in `.agent-tmp/ship-audit/<scene>-hull.png` and the per-block limits in `*-hull.csv`. These cover the Citadel mesh alone. The scene CSV under `.agent-tmp/ship-audit/` lists object names, parents, 1344 × 756 grid projections of object origins, camera depth and ship-local positions. Match by assembly and position. Check the visible pixels before selecting a crop, especially for parts behind the hull. Reproject after a camera change. A preview PNG alone cannot update the saved camera. This check tests the fixed firing pose, reports gaps in the crane bounds and distinguishes chamfered accelerator bands from square or stepped machinery and checks the packed terrain tiles. The local-face check alone cannot prove the part reads well at a distance.

- Generate a draft with `just render-blender --scene skybattle --preview --samples 10 --width 1344 --height 756` or substitute `super-cannon`. Keep `--save-blend` off for scratch previews. When the candidate is selected, `just render-blender --scene skybattle --save-blend --samples 112` replaces the published frame and studio scene. Check Git LFS for the scene. Update the comparison only after inspecting the final frame and regenerate the viewer.
