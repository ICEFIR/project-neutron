# Reading material cues in a painted reference

Decide what the surface is made of and how the artist represents it. Record both. A gold pipe can read through a mustard shadow, pale corner and dark connector even with almost no reflection. A single still rarely determines a physical shader value.

## Infer a build material

1. Start from the original with the candidate hidden. Identify the substrate, facing, rim, fasteners, inlay and any active light separately. Compare a lit face, a return in shadow and adjacent known materials. Inspect the 6× context and 10× nearest crop for grain, speckle, seams, patina, joint pitch and wear. Check whether the marker actually touches the intended face.
2. Search the project's material palette, texture generator and machine sheets. Compare at least two plausible choices for ambiguous surfaces. Use shape and function as supporting evidence. A toothed drive may use brass while an adjacent yellow accelerator band uses gold. A warm light can tint iron. A bright cyan line may be reflected sky, a crystal behind glass or an effect.
3. Record each component ID, evidence, best material, confidence and a distinguishing check. Name the game family and available texture when known. Separate vanilla references, mod assets, proposed finishes and effects. Mark unresolved alternatives. An explicit art direction settles the target, even if the source pixels are ambiguous. A finish is no evidence for a recipe, solid-block mass or gameplay resource cost.
4. Compare a neutral swatch and the assigned face in the graded shot. Check the actual linked texture, UV scale, filtering, surface and emission. Hold the light fixed for a material comparison. Sample matched patches away from borders and bloom. Check adjacent parts again after grading. Track color and texture discrepancies separately from shape. A shader name or a matching average color cannot establish fidelity.
5. For Neutron, cross-check the [palette](../../../../docs/design/assets-and-models.md), [generated textures](../../../../scripts/generate_assets.py) and [machine sheet](../../../../docs/assets/concept/concept-blocks-sheet.jpg). For S44 use Minecraft gold on the stepped bands and lugs. Compare yellow faces and pale narrow edges with the darker ochre teeth of S29 and red copper of S48. Keep the charcoal receiver visible between the bands.

## Separate the causes

1. Pick a lit face, a shaded face of the same part, a joint and a repeated strip. Include a dull neighbor for contrast. Compare them at shot size and in native crops. Preserve a full view for context.
2. Lock geometry, camera, key and fill, exposure, tone mapping and bloom. Save the baseline. Try a matte version of the identical scene. If the objectionable highlight remains, inspect the unlit color texture, face normals and geometry. Change one cause per pass.
3. Check a second light angle when a cue is ambiguous. A painted stripe stays on the same texels. A reflection changes with the view or light. A modeled lip casts a shadow. A bright trace that survives darkness may be emissive. Confirm in the material graph.
4. Compare the subject at thumbnail size and the joint at 2–4×. Keep material boundaries legible through shadow, haze and glare. Count repeats from both ends. Sample each clamp and every opening separately. A shift of one interval can put the wrong clamp on a correct marker. On S45 compare the four dark supports with the three pale gaps before assigning gold to a bright edge. Show the source, previous frame and candidate at the same scale on the review sheet.

## Lessons from Skybattle

The first matte trial removed glossy reflections, yet the brass belt still looked faceted. Each square contained the same diagonal value split. Keep the faint diagonal visible in the reference as a narrow accent over short edge marks and clusters of wear. Avoid splitting the whole tile into two values. The diagonal on the accelerator collar came from a real change of plane and needed to survive. Test both regions together.

Check the active surfaces on the saved meshes. Shared materials can retain old settings after a hero material is changed. Test a deliberate regression in a disposable copy. Record the affected objects, scene, lighting, shader settings and unresolved differences. Keep a stylized project's choices local to its brief.

## Distinguish a shadow from a dark surface

Trace each shadow to its caster, the surface receiving it and the light direction. Measure the depth of the overhang in section. Compare one change to shape under the original lights. Then freeze the mesh and camera. Render the key normally, switch it off, then restore it and disable only its shadows. Keep exposure, fill, effects and sample settings fixed. The first comparison shows what the light reaches. The second comparison against the original shows where occlusion changes the frame.

Inspect the same regions at delivery size and enlarged. On Skybattle use the timber shelf under the brass course, the nested rear closure and the dark gap below the receiver. A shallow angle can leave the entire visible face unlit. Strong fill can hide genuine contact shadows. Avoid painting permanent black outlines into the material to imitate moving shadows. Document any offset between a visible sun and the light used for the shot.

## Compare atmospheric depth

For terrain, trace rays through a crest, wall and foot. Check the nearest solid material in each band before tuning fog. Record which layers and transparency you ignored. Compare a snow layer with a full cube and check its thickness in profile. Locate trunks at ground level before comparing crowns.

Use the same screen rectangles for a lighting comparison, then independently recenter on the same physical features for a material comparison. Sample the floor, near ridge, distant ridge and sky. Record the bounds and check whether the order of light and dark layers survives. A moved skyline changes the pixels inside a fixed box. Inspect 6× silhouettes and 10× edges before attributing that change to fog or material. Compare separate trail segments at launch, mid-flight and impact. Check that smoke breaks into the right-sized clusters against both sky and terrain.

## Read repeating machinery through perspective

For each tube, wheel or window row, identify the near, middle and far copies. Use a single proposed material first. Compare the center of each panel, the joint, the shaded return and the overlap with its neighbor at 10×. Record how light, smoke and distance change their apparent value. A different finish needs evidence beyond the difference between a sunlit and an obscured copy.

On Leviathan, separate L13–L16 into amber fluid, sight glass, narrow gold rails and dark seals. Compare the area and spacing of pale patches with the concept. Large white patches can make a continuous chamber look segmented even when its average color matches. Check the adjacent wheel for a duller brass read. Verify the assigned tile as well as the still. A thin gold joint can vanish under a brighter emissive face.

After a camera or hull change, project the centers again and look for the actual visible surfaces. A matching screen point can belong to an object in front. Check the smaller hoist against the gear, the mast against the crane leg and the lower lamps against the bow. Trace their supports in profile. Mark occluded targets honestly and preserve a functional layout if the painting's viewpoints disagree.

Check each visible line for duplicate sources. On Leviathan the lamp texture carried a cross under an actual iron diamond grille. At 10× the result looked like four separate windows. Keep the pattern in one layer and inspect the face again after lighting. Test camera visibility independently of mechanical clearance. A ray to a suspended load can find an intervening wheel even when every part of the crane is connected.

### Verify what the marker actually hits

Cast a camera ray through the selected pixel and read the first object's face material. Repeat around it to distinguish a narrow strip from the field behind it. In this project the packed tile sheet includes that table for the flagship. Use the center and the surrounding 81-ray distribution together. If the intended pipe appears in the crop but the center hits armor, relocate the marker. If the expected face stays hidden, report the obstruction. For effects or secondary ships inspect the actual frame separately.

Compare three pieces of evidence independently. Record the inferred material with confidence, the assigned face material and how it reads under the shot lighting. A warm bronze shoe immediately below a gold rail can dominate the neighborhood. A gold body in the model does not prove that a painted cargo drum was made of gold.

### Decide which game material to use

For each part write a short decision that another modeler can test. Name the closest vanilla or project texture, its strongest rival, the visible cue that separates them and the observation that would change the choice. Use a custom facing when a stock tile loses the joint spacing or silhouette. Keep a proposed substance separate from the current Blender slot. If they disagree, record whether to retarget the model, keep a deliberate visual substitute or defer until a neutral comparison. A new render must never silently redefine the reference.

On Skybattle, S44 is directed Minecraft gold, S29 has darker, worn Create-style brass teeth and S48 repeats red Neutron accelerator ribs. The old S48 and S49 markers both struck the neighboring gold band. Check both images independently. In the painting the old S49 point at (556,350) was brown. At (547,345) it lands on the cyan line. Hide the marker and check the original pixel before accepting either end of the pair. In an earlier pass only 14 of 81 rays around S49 hit the cyan strip. A majority vote or a patch median can describe the surrounding copper instead. For thin inlays sample along the strip and across both edges. Test a known wrong marker after adding an automated check.

For terrain compare several neighboring blocks at ground level and from the shot. Check whether the same highlights recur in lockstep. Keep the texel pitch fixed while varying the tile or shifting the starting UV by whole texels. Check the bank boundary separately from the water pattern.

### Grade the light at separate depths

Keep a crop of a known material beside the horizon, a middle ridge and the ground in shadow. Compare their RGB changes after each grade. If the sun gets closer while the ridge loses its blue channel and the gold turns orange, restore the material baseline. Adjust the sky, the light reaching the ridge or the height of the haze separately. Inspect the underside of the barrel for spill after adding light to the deck below.

For luminous trails trace the launch, first turn, widest point, head and contact in the camera view. Record the order where trails cross. A close endpoint can hide a different arc. Check the nose at the tangent, then measure where the bright motor gives way to cooling flecks and the first dark clumps. Test the contact pairs again in the saved scene. A clear centerline alone cannot establish clearance for a moving projectile.

Before repainting a wrong-colored face, check for coincident surfaces. In Skybattle S58 the pale jacket started on the same plane as the dark nose cap. At 10× a bright square appeared around the seeker. Recess the jacket into the cap, keep the visible nose on the path and compare the same view again. Parent the jacket, nose, motor and fins together so the assembly keeps its proportions when posed.

### Compare brightness within a material family

Pair two examples in the same frame before deciding which game blocks to use. For Leviathan compare the upper L46 lamp to the lower L48 light. Both can use a redstone lamp behind a separate iron grille. A darker pane, deeper frame or weaker emission can explain a difference in value. Check the exposed centers, then the grille shadows, then the bright area of the whole opening. A median across the grid may switch from glass to iron when the frame moves one pixel. Record which surface the measurement describes.

Run `just ship-inspect` for the current Skybattle pair or add `--scene super-cannon` for Leviathan. In the material sheet, compare the rendered RGB column with the viewer's unmasked patch. The sheet groups pixels from the published PNG by the first ship material under each ray in a 9×9 grid. It samples the pixel containing each projected cell center. The viewer takes all source pixels in an 8×8 grid area. Neither estimates unlit albedo. Sample the original bytes before resizing or recompressing. Verify the reference digest first. Do not mix a preview with another camera or a stale still. For another renderer use a matching material ID pass, sample centers away from edges and keep mixed boundary samples separate.

For an amber assembly, test opaque gold plate against a gold frame holding a translucent Neutron insert. Look for a continuous hard edge, independent pools crossing the interior seams and a dark end seal. If the mottling and rim change together with each plate, revisit the solid tile interpretation. Compare all repeated inserts under the same grade. Keep the inferred medium provisional until a second view or design direction resolves it.

### Count the objects behind overlapping effects

Trace every visible head back along its own wake at 6×. Check the joins at 10× with the markers hidden. At a bright crossing, look on both sides for a small dark cap, a pale casing and a second hot core. Count active heads, fresh contacts, cooling echoes and trails leaving the frame separately. Preserve uncertainty when a puff hides the join. Inspect adjacent empty space as well as the selected crop.

In Skybattle the grey trail near (845,650) initially looked like part of the pink strike below it. A dark nose and light jacket show a separate approaching round. Test the depth order with a ray from the camera through the nose. The nose must be outside the sphere and the ray must reach the sphere farther on. Move a test copy beyond the far intersection along the same ray to prove the depth check can catch a wrong pose even when its screen position is unchanged.

Check smoke separation at several heights along the turn. If the centerlines separate but the puffs merge, compare the projected widths and the apparent age of each trail before bending the path again. A similar silhouette can hide a missing object.

### Check how much of the face is visible

Fit the exposed material before changing the tile. On a stepped end cap, compare the radial gap from iron plate to gold surround at the top, side and shoulder. Check how far each plate projects toward the camera. A correct gold swatch can nearly disappear behind an oversized iron lip.

On a small projectile, mark the nose and the far edge of the pale casing. Compare their signed horizontal and vertical separation. A matching nose position can hide severe foreshortening. Fit the tangent before lengthening the model. Measure exhaust clearance in model units along the path. A fixed number of samples can put hot fragments inside the casing when the spacing changes.
