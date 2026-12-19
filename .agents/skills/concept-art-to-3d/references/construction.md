# Reason about a modded Minecraft build

Use this with the [material review](materials.md). A gold surface might belong to a full armor block, a small fitting on a modeled bearing, or a moving collar. Decide what the player handles and what the model supplies independently of color. Keep the proposal usable without Blender or a particular mod loader.

## Ask at each scale

1. **Whole scene.** Establish a local unit from repeated structural faces and check it elsewhere at comparable depth. Sketch the load-bearing volume in full blocks. Mark the deck plane, steps, voids, machine footprints and room for access. Test the silhouette with cosmetic parts hidden. If it collapses, reconsider the major modules.
2. **Assembly.** Sketch a placement sequence from support to working end. At every join identify the supporting face, grid origin, orientation and space claimed. Ask what a player would reasonably install, route, replace or rotate independently. Trace a damaged section back to the smallest sensible repair. Compare two builds when the same outline could come from different parts.
3. **Detail.** Count repeats per local block. Choose a modeling grid appropriate to the evidence and target format. Test halves, quarters and sixteenths first. Record finer offsets and their purpose. A mesh can use finer geometry than its texture or placement grid. Check where rounding would close a gap, change a diagonal or move an axis.
4. **Back out.** Compare the assembled part with its neighbors, then the scene at shot size. Check block rhythm, matte material identity, attachment shadows and clear openings. Return to the failed scale if enlarging a detail changed the mass. Flag any difference between the cinematic model and the proposed game build.

## Choose a construction for each item

| Evidence | First construction to test | Reason to reconsider |
|---|---|---|
| Repeated square faces carrying the load | Full blocks with aligned tiles | A seam might be a panel line on a larger casing. Check another face. |
| Half-height landing, stair, fence or narrow wall | An existing shaped block in its supported orientations | Check the actual connection rules, profile and collision. |
| Repeated quarter returns, narrow trim or many little square steps | Mini-block geometry grouped into a trim piece or connected run | Propose separate mini-block placement only if changing one unit has a purpose and the project supports it. |
| A repeated face with sockets, rivets, lips or a continuous wedge | One modeled block with local cuboids or a shaped mesh | Give a fitting its own socket if players must route or replace it independently. |
| Several cells share a bore, process or bearing | A modded machine with one footprint or compatible connected sections | Identify the controller, occupied cells and which sections extend it. |
| A part changes pose relative to its support | A moving subassembly with a local pivot and travel limits | Check the full swept space, including neighbors. A fixed shot only verifies one pose. |
| Flush grain, wear, fine lines, light or smoke | A tile, surface mask or effect anchored to its source | Model relief if it breaks the outline, casts a distinct shadow or moves. |

Combine these choices within an assembly. Record the visible cue, proposed construction, closest alternative, material family, player action, occupied space, functional interfaces and confidence beside the inventory ID. Group repeats with the same decision. Mark **existing** only after checking the actual block, model and allowed states in the target project. Otherwise distinguish **proposed**, **cinematic only** and **unknown**. A vanilla analogy or a Create-like appearance proves neither availability nor behavior.

## Worked example from Skybattle

- **S04 and S11.** The armor supplies a block ruler. The oak edge has three ledges across roughly half a block. Try a single slab-sized fascia with three modeled courses. Three ordinary slabs would reach 1.5 blocks and cover the boiler sockets. A 2, 3, 2 texel-height trial on a 16-unit grid totals 7/16. Compare the top edge against the 0.468-block cinematic stack before adopting it.
- **S08.** Fit a modeled casing to the deck. Treat the two dark sockets, four corner fasteners on each and central gold control as face geometry until evidence supports a separately connected pipe or player control. Check the lower casing on the far side independently.
- **S18–20.** Mount the rudder on its stock, the angled booster on a saddle and the horizontal drum on hangers. Test the rudder as a moving assembly and the other two as distinct machine modules. Keep their ribs and bands inside those models. Verify that the nozzle clears the fin through any proposed steering range.
- **S39–49.** Compare a wrench-placed bed, breech and connected barrel sections against individually built ornament. Preserve the bed's planar gussets, stepped rear closure and common firing axis. Let the model supply the little gold steps. The player chooses the length and sections.

These are design hypotheses. For Project Neutron follow the [assembly prototype](../../../../docs/plans/cannon-assembly.md) for placement, server validation, motion and repair tests. Record untested behavior explicitly.
