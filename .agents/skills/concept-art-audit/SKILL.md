---
name: concept-art-audit
description: Compare a render, model or proposed reconstruction with original concept art component by component. Use for fidelity reviews, enlarged detail studies, mechanical plausibility checks and planning revisions. Aesthetic feedback alone or routine rendering does not require a full audit.
---

# Concept art audit

Produce a traceable comparison that a second person can repeat from the source images. This is a plain Markdown procedure. Use any image viewer with zoom, a table and, when available, a scene inspector. No particular assistant, model, renderer or integration is required.

## Establish the evidence

1. Identify the original, candidate, dimensions, revision or file digest, intended shot and relevant design documents. Verify that the original is the actual painting and that the candidate is the intended frame. If either is unavailable, report what could be inventoried and leave comparison explicitly pending.
2. Review each entire frame before details. Mark the horizon, extreme points, near and far anchors, overlaps, negative space, subject size, light direction and shadow groups. Compare silhouettes and depth layers including background, atmosphere, effects and scale cues. A shifted camera can alter every apparent length.
3. Freeze a numbered inventory from the original. Reuse existing IDs. Scan overlapping tiles left to right, then follow each physical system end to end. Include small fittings, seams, repeated instances, hidden interfaces and light sources. Record count and exceptions for repeated families. Assign new IDs to uncovered features and list candidate-only additions separately. Keep unresolved identities visible.
4. Locate each item independently in both frames. Record top-left-origin points or boxes with the grid size. Mark the expected region for an absent part. Inspect the whole assembly, a close pair at comparable scale and native pixels. Use 2–4× enlargement for small cues. Zoom cannot recover hidden detail. Avoid generated reconstructions as evidence. If a point lands on a neighbor, correct it and recheck before scoring.

## Decide what the image supports

For every item record visible shape, material cues and attachment in the original, how the candidate differs, and a concrete next check. Distinguish structural blocks, placed modules, moving parts, fine geometry, surface detail and transient effects. Separate a bright reflection from a self-lit surface by following nearby highlights, shadows and spill. Treat a named substance or internal mechanism as an inference unless another source establishes it.

Follow connections through parent, support, input, motion or effect, output and service access. Ask what would have to be true for the proposed role to work. Trace a pipe to both ends, check a chain against its lifting points, and check a beam against its emitter and target. Compare repeated axes at both ends. Three muzzles staggered in screen space can be a level row in perspective. Test a competing explanation against the original before changing geometry.

When the still is ambiguous, inspect neutral front, side, overhead or section views with occluders documented. Use local coordinates for axes and pivots. Separate a static test from swept clearance over rotation, travel, recoil and loading. Record the objects, pose, method, units and limits of each test. A few rays cannot certify a whole volume. Without geometry, mark motion unverified and describe the test that would settle it.

## Deliver and repeat

Use one row per ID. A table can join the original inventory and comparison by stable ID.

| ID and part | Original point and cue | Candidate point and difference | Visual result | Role and evidence | Next check or correction |
|---|---|---|---|---|---|
| A01 bearing | 210,90 dark seat around gold center | 230,85 flush dark plate | Partial | Possible pivot, only one side visible | View both cheeks end-on and compare axle centers |

Use **Close** for surviving identifying cues, **Partial** for a changed read, **Missing** for an absent defining cue and **Obscured** for insufficient visibility. Keep any unexamined items pending and report them separately. Never count an occluded part as a verified match. Separate visual verdicts from mechanical findings and proposed fixes.

Check the exact ID set, duplicates, coordinates, counts, image identities and paired crops. Revisit disagreements at full resolution. Prioritize broken attachments and impossible motion, then silhouette and lighting, then surface detail. State what remains unverified. For an audit request deliver the report before editing assets. When revisions are requested, keep the source fixed, work in scratch, compare the changed part and its neighbors, then recheck the whole shot. Never carry ratings to a changed candidate without review.

## Project Neutron application

- Begin with the [numbered original inventory](../../../docs/design/ship-anatomy.md), [comparison](../../../docs/design/ship-comparison.md), [design intent](../../../docs/design/vision.md) and [model conventions](../../../docs/design/assets-and-models.md). Review S01–S60 and L01–L64 for the two current frames. The method also applies to new scenes with their own inventories.
- From the repository root run `just ship-audit` to validate the recorded pairs and generate a local offline viewer. Open the printed HTML file, select each ID and switch between detail and context. A failed digest means the old comparison cannot describe the current images. Inspect the new frames independently before updating coordinates, findings, counts and digests. The validator checks structure and identity only.
- For alternative frames use `just compare-blender --render-dir .agent-tmp/blender-preview` for a first look. Those twelve regions alone do not cover the inventory. If a new shot changes framing, remap points. Use the repository's scratch and LFS rules. No Blender session is needed to inspect the saved images.
