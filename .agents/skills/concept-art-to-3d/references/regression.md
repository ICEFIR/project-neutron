# Recheck after every change

A valid point can become empty sky when the rail moves. A valid color can come from the wrong brace. Keep the reference fixed. In the reopened scene trace each candidate marker from the delivery camera and record the nearest visible object, instance, material and local coverage. Without ray queries use an object-ID pass or isolate the part and compare its silhouette with the graded shot. Treat openings, effects and other subjects separately.

If a part moved, check the old point first. Find the same physical feature, update only the candidate coordinate and regenerate all crops and measurements. If hidden, keep the result obscured. Use a second ray on the adjacent face. Hide the intended part in a disposable copy to prove a neighboring piece cannot satisfy the check. Repeat at final resolution with the saved camera, visibility and pose.

### Interpret, reason, reconstruct and repeat

Lead with the complete original and candidate. Work from the largest uncertain relationship inward. After each trial read the result outward again. Keep one short record per disputed relationship, linked to all affected inventory IDs.

| Question | What to record |
|---|---|
| What can I see? | At shot size trace the solid and the empty space beside it. At 6× include its support and neighbors. At 10× trace both edges of the disputed feature in native pixels. Mark hidden boundaries. |
| What could produce it? | Give two constructions or causes. Identify what stays fixed, what changes and a visible consequence of each away from the fitted point. |
| What sets the scale? | State a local ruler, its plane, its uncertainty and how it connects to the disputed dimension. Label assumptions borrowed from the model. |
| What could disprove it? | Reserve a different gap, shadow, overlap or repeat. Specify what would make each proposal fail. Two crops of one edge give only one observation. |
| What survived? | Record predicted and observed results, the selected construction, affected neighbors and remaining doubt. Keep alternatives open if the check cannot separate them. |

#### Connect the evidence

Trace a chain from the feature through its contact surface to the outer silhouette. Then trace back from a different neighbor. On a deck, follow the base step, exposed floor, inner post face, outer edge and wall below. From the machinery, follow the axle and mounting plate back to that wall. In a building, connect the window recess to wall thickness and check it against the door return. Verify the parts actually share a plane or account for their depth difference.

Keep three kinds of evidence separate. The painting establishes visible order and relative size. A projection estimates dimensions under a particular camera and support plane. Function can reject an impossible fit or favor one plausible design. A guessed access route cannot establish a painted width. An orthographic view of the candidate tests its construction and adds no new observations of the original.

#### Test the smallest change that explains the group

- If several distant landmarks drift together, test the camera on a fixed blockout. If the ends drift in opposite directions around a matching pivot, test pose. Lock the chosen view before comparing local shapes.
- If the outline fits but a gap closes, test the support width, the attached footprint and its offset separately. Vary where the width changes along the structure. Keep the same ruler while testing each change.
- If the shape fits but the wall reads dark, compare exposed and recessed faces with the same finish. Check the cast shadow and visible area before changing the tile. Keep a correctly lit instance as a control.
- If repeated parts appear unequal, compare shaft length, seat height and projected rim separately. For symmetric banks mirror the master in ship space. Never lower a seat to align screen pixels.
- Check [repeated parts and their effects](operation.md#check-repeated-parts-and-their-effects) at fixed coordinates and again with matching features centered.

Check the reserved cue before using it to refine the fit. If used for refinement, choose another check and label the original as fitted. If two trials fail in the same way, return to the source and question the chosen landmark, plane or part identity. Preserve a range when local perspectives disagree.

#### Worked example with the Skybattle turret

The painting shows the projecting red step, dark deck strip and brass posts in that order. The wall steps out beyond the aft valves. One explanation is a narrow waist with a smaller turret. Another is a broader waist carrying the existing turret. Shrinking the turret also changes how far the cheeks extend beneath the breech. Check that relationship before accepting a smaller base.

The [recorded width trials](../../../../docs/design/ship-comparison.md) held the turret fixed. At the same shoulder station, beams of 11, 13 and 15 blocks left 0.225, 1.225 and 2.225 blocks between step and inner post face. The middle trial preserved roughly one course and put the corner at (403,507) near the painted (402,507) on a 1344 × 756 grid. A different seam reading suggests about 11.5 blocks. Treat 13 as a reconstruction choice. The trial did not rule out every smaller turret or prove a walkable route.

Then refit the adjoining sections. On Skybattle the first comparison held the shoulder station fixed. Moving it one block aft let the 15-block trial retain a near corner at (399,516) and a second course of deck. The 13-block version still fits that corner better. Keep both results and state which tradeoff drives the choice. Recheck the lower silhouette, attached machinery and independent landmarks after widening.

Carry that choice in both directions. Aft, step back past the valves and cargo to a short transom with a face for the rudder. Forward, preserve the wide wall through the gears, then narrow the rail over a keel that ends earlier. Check each station for a pinch or second bulge. Compare the dark return behind the valves and daylight above the forward foot independently. If one disappears, revisit that transition before resizing the entire hull.

For a tiered bridge, use the same reasoning with different evidence. Fit the lower deck against the foundation. Compare a uniform extension against progressively recessed upper decks. Hold the crane and camera fixed. Predict which option preserves the upper window position and daylight around the suspended load. Check the visible corner returns separately. A matching window can coexist with a boxy balcony.

#### Worked example with the Skybattle stern

1. At shot size cover the fittings. Check whether a broad dark underside visually joins the rudder, angled booster and drum. Save the gap between the rudder and nozzle as an independent check.
2. At medium scale keep the cargo, boiler, valve pair and turret corner together. Follow timber above steel, then gold and the recessed lower courses. Determine whether the timber sits above the armor or projects over the valves. A bright stripe near the top can be the lit top of a shelf. Test both sections in profile.
3. At 10× follow the grain around a corner, count ledges and check both dark sockets and the central regulator. Thin boards can still obscure the bottom of a fitting. Check the shaded side as well.
4. Zoom out to check the valve faces and open deck, then the shadow mass and reserved gap. If a new light reveals the booster but removes the shadow separating it from the hull, revise the light and repeat.

### Recheck beam and light

Measure the bare hull and the fitted silhouette separately. Slice at every block along the centerline and draw both edges in plan at a fixed scale. Mark the first and last full-width stations, the gun shoulders, rotor gaps, forward battery and tip. A single maximum width can hide a pinched bow. After changing beam, follow each port, pipe and rail out to its supporting face and test the full rotor and gear sweep.

For a dark-looking assembly, compare the same fixed regions of the graded frames at the same size. Record shadow, median and highlight values (15th, 50th and 85th percentiles) alongside matched material samples. Check the objects under each sample again after moving geometry. Separate loss of lit area from a dark material. Keep contact shadows legible when adding local fill and check the full frame for spill.

### Check changes along the hull

Trace the top and bottom edges of each long stripe separately. Record where each starts to rise, the height gained per bay and the empty space above the next projecting part. Keep plan width separate from the side profile. An earlier cutback under the deck can sharpen the bow without losing deck area.

Inspect the grain on the outward faces of both rails at 10×. Trace a row of texels across adjacent pieces. If the grain crosses the intended seam, inspect the UV axes on that face before recoloring the tile. Unit boxes can share a texture while rotating its grain across a board.

After changing an extreme point, recompute dependent bounds. For Skybattle a longer stem changes the enclosing shield, which also moves contact flashes and missile paths. Recheck the full shot and the weapon clearances before accepting a local improvement.

### Check relief and direction at 10×

- For a raised ring, trace the exposed strip against its neighbor, the shadow on the smaller cylinder and the offset of the next rim. Compare these widths locally. A correct repeat count and outer diameter can still leave the winding almost flush. Check stair corners separately from continuous bevels.
- Check a pointed bow in plan and in the shot. Mark where the lower hull ends, where the rails converge and which cheek hides the tip. A long overhang can project as a square wall. Recheck clearance after changing the taper.
- Separate surface grain from seams. Compare a plain patch inside each material, then the boundary and any deliberate diagonal stripe. Reduce random contrast independently of rim shading.
- For every moving object mark its leading end, motor, recent trail and destination. Trace both directions through a crossing before assigning sides. Verify the actual nose orientation and contact count independently of projected center. Record unseen launch points as inference.

### Inspect both ends of repeated structures

For a girder, railing or stepped tower, mark the first and last support, one middle opening and the surface behind it. Measure each end independently in the same camera. If the near end fits and the far end drifts, test span or setback before moving the camera. Compare the width of the daylight between braces with the width of the braces. A filled underside can look like an open truss head-on. Check a second view. With hanging loads, inspect the gap below each load and follow both attachment paths to the supports.

### Reconstruct the action from the target back

At 10× walk around the target in quadrants, including the space behind it. On each streak mark the opaque tip, motor, hot exhaust, cold wake and any crossing. Follow the tangent from the motor through the tip. Two neighboring trails can carry opposite traffic. Count visible bodies separately from plumes and debris. Record inferred launches and hidden turns as hypotheses. Check the actual silhouette, direction and contrast at delivery size after bloom. A correct rig count can still leave the audience unable to tell who is firing.

### Check apparent mass between landmarks

At the same longitudinal stations measure from deck edge to belt, belt to lower armor, and lower armor to the drive. Compare the exposed background through those gaps. Check both the hull alone and the assembled ship. A matching extremity can hide an early cutback behind machinery. Trace pipes through the fittings, count the courses above and below, and inspect moving clearances after changing the section.

### Verify texture orientation and depth in the final shot

Trace a highlight from one corner to another across three neighboring visible tiles. Check slope after UV mapping on each flank, stripe width, seam contrast, edge polarity and the size of texture clusters. Compare painted iron, brass and gold in both light and shade. Do the same for repeated glowing surfaces. Record near, middle and far brightness separately and distinguish a hot opening from the origin of the surrounding mesh. Check where shade comes from before adjusting the shared material. Check rails around moved vents, rigged loads and ammunition, then trace each puff back to its own source.

## Project Neutron commands

- The three comparison commands default to Skybattle. Append `--scene super-cannon` for a separate Leviathan review. From the repository root run `just ship-audit` to validate the recorded pairs and generate a local offline viewer. Open the printed HTML file, select each ID and switch between detail and context. At 6× and 10× compare corresponding lit and shaded patches. The 8×8 median follows each click independently and samples the original files before overlays. The RGB is display color under the shot lighting. Keep those measurements separate from the material assignment. Use the 64 and 32 pixel windows for extra context on narrow screens. Click either pane to center on a neighboring detail, then recenter both to check the recorded pairing. A failed digest means the old comparison cannot describe the current images. Inspect the new frames independently before updating coordinates, findings, counts and digests. The validator checks structure and identity only.
- For alternative frames use `just compare-blender --render-dir .agent-tmp/blender-preview` for a first look. Those regions alone do not cover the inventory. If a new shot changes framing, remap points. Use the repository's scratch and LFS rules. No Blender session is needed to inspect the saved images.

- With Blender and the selected LFS scene, run `just ship-inspect`. Review the equal-scale plan and side profiles in `.agent-tmp/ship-audit/<scene>-hull.png` and the per-block limits in `*-hull.csv`. Blue shows the Citadel in plan. Gold adds the Skybattle side plates, included in the fitted CSV limits. The adjacent scene CSV lists names, parents, origins on the 1344 × 756 grid, camera depth and local positions. Match by assembly and position. Check the visible pixels before selecting a crop, especially for parts behind the hull. Reproject after a camera change. A preview PNG alone cannot update the saved camera. This check tests the fixed firing pose, reports gaps in the crane bounds and distinguishes chamfered accelerator bands from square or stepped machinery and checks the packed terrain tiles. The local-face check alone cannot prove the part reads well at a distance.

- Generate a draft with `just render-blender --scene skybattle --preview --samples 10 --width 1344 --height 756` or substitute `super-cannon`. Keep `--save-blend` off for scratch previews. When the candidate is selected, `just render-blender --scene skybattle --save-blend --samples 112` replaces the published frame and studio scene. Check Git LFS for the scene. Update the comparison only after inspecting the final frame and regenerate the viewer.
