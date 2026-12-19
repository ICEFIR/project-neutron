---
kind: reference
area: assets
status: current
last_verified: 2026-12-18
---

# Ship comparison by component

Compare the [numbered anatomy, construction and proposed roles](ship-anatomy.md) with one selected still. Start with Skybattle. Run `just ship-audit` for a local HTML report with the paired crops, the reference description, role and suggested test for every ID in that shot. Each viewer includes [material targets and evidence](ship-materials.md). Use 6× to locate a face and 10× to compare its edges and grain. Click each pane separately to refine the patch. The viewer starts at full frame and stops at the last part. For a later Leviathan session append `--scene super-cannon` to each inspection command. The [concept art to 3D skill](../../.agents/skills/concept-art-to-3d/SKILL.md) defines how to repeat the inspection.

[Skybattle](#skybattle) · [Leviathan](#leviathan) · [Mechanical findings](#mechanical-findings) · [Image identity](#image-identity)

See [operating cycles and failure checks](ship-operations.md) for the proposed behavior of every numbered part.

## Reading the findings

Each point uses a 1344 × 756 grid from the upper left. Multiply the render coordinates by 10/7 for the 1920 × 1080 PNG. Points locate corresponding regions independently. For a missing feature the right point marks the expected location. For repeated effects it marks an example of the same type. Use context around the point to identify the part.

**Close** means the identifying visual features survive at shot scale. **Partial** means a difference changes the read. **Missing** means the defining cue is absent in the still. **Obscured** means the camera, light or an overlapping part prevents a confident comparison. Only the mechanical findings below record specific checks. The last column of each table gives proposed work. Visual similarity alone cannot validate a moving mechanism.

| Shot | Close | Partial | Missing | Obscured | Reviewed |
|---|---|---|---|---|---|
| Skybattle | 59 | 1 | 0 | 0 | 60 |
| Leviathan | 57 | 6 | 0 | 1 | 64 |

## Check the hull first

These are retrospective measurements. For a fresh build use the [blockout procedure](../../.agents/skills/concept-art-to-3d/references/proportions.md) before detailing. The component totals describe local cues. They cannot establish a silhouette match.

Run `just ship-inspect` for the plan and side profiles in `.agent-tmp/ship-audit/skybattle-hull.png` and one section per block in the adjacent CSV. Measure horizontal limits along the visible plating on the 1344 grid. Allow several pixels for haze. The structural dimensions below exclude attachments outside the Citadel mesh. Neither painting gives a calibrated plan.

## Mechanical findings

Use [the scene generator](../../scripts/cinematic_ships.py) and [inspection script](../../scripts/inspect_ships.py) alongside the [reference interpretation](ship-anatomy.md#mechanical-audit). The checks below describe an authored firing pose. They establish neither gameplay behavior nor a working reload cycle.

1. **Hoists (L29–L40).** The two carriages straddle the lower chords at ship X = 19. The inner and outer falls span three and twenty-four link intervals respectively. Each hoist has two linked falls, a transverse spreader, two sling eyes above the bands and two rigid transit locks for this pose. The bounds check follows each assembly back to the beam and checks both upper chain posts against the top chord. It catches separated parts. Overlapping boxes alone cannot prove mesh contact, load capacity or safe travel. An initial view passed the connection test but hid the short load behind the wheel. Rays from the camera to each center and a second point 0.55 blocks below it check for blocking ship meshes outside each hoist. They ignore smoke and cannot certify full visibility. Three upright rounds sit on each shelf. A route from that shelf to a loading tray remains a design question.
2. **Battery (L01–L28).** The three parallel bores share a transverse pivot at X = 2 and Z = 8.3 with Y = −5.15, 0 and +5.15. Each uses fourteen iron sections, two pairs of cyan rings between three bronze collars and seven amber sleeves. Nine sample rays per tube pass from just forward of the breech through the lip. The alignment check compares every sleeve with its parent bore and all three mouths with the shared station. The modeled breech closes behind the samples. These checks cannot establish a full open volume, a recoil stroke, clearance throughout elevation or ammunition transfer.
3. **Drive and trim (S18–S20, S29–S38).** Neighboring centers are 3.6 and 2.6 blocks apart for pitch radii 2, 1.6 and 1. The large wheel feeds a transverse coupling into a boxed right-angle drive. The fixed foot passes below the teeth and ties the outrigger into the hull. Internal bevel teeth, engagement, thrust and lift remain unmodeled. The hubs span 11.36 blocks on one axis pitched −0.027 radians about local Y. The check compares blade corners with the outermost gear extent and both strut bounds with each disc. Inspect the assembly again in motion before animation.
4. **Skyship weapon and field (S26–S28, S39–S60).** Four centerline mounts each carry two chase tubes. The prominent raised hood and its lower neighbor are visible in the painting. The two smaller mounts and the paired tubes are interpretations. Each elevation pivot lies on the axis through its two trunnion nuts. Both tube roots extend 0.06 local units behind that axis. Each forward centerline is sampled to 30 blocks. All eight clear in the published pose. A test that skipped aiming the accelerator exposed a conflict with a winding. Check the entire elevation range and projectile width before animating. Aiming the accelerator precedes fitting the sphere to the outermost hull vertex plus 0.25 blocks. Four contacts, sixteen approaching rounds and seven outgoing rounds share the frame with a separate cooling echo. Each missile uses its own parent at the nose. The jacket starts 0.26 blocks behind the front of the 0.32-block cap. In the first render, flush end faces left a pale square visible through the octagonal nose. The saved scene check pairs each of four hot contacts with a distinct nose center to within 0.001 blocks. All twenty-two jacket centers are outside. Cubic curves now have independent launch and approach directions. Sample the center at each trail step, then use the final tangent to orient the jacket. These point checks exclude fins and travel. Permission for the outgoing beam and rockets to cross the shield remains a gameplay question.
5. **Materials and connections (S15–S16, S22, S48, L13–L16, L47–L54).** Plate faces use a bordered pixel pattern. The profiled shafts use UVs on caps and sides. The accelerator has four diagonal shoulders between four broad flats. The siege collars have cut corners around a square opening. The three copper ribs in each accelerator bay are geometry. Amber variation follows a shared noise field sampled on a sixteenth-block grid across the segmented jackets. Honey remains a design interpretation. The lower return at Z = −1.07 meets vertical risers at X = 15, 25, 36 and 48 with inlets at Z = 1.27. The internal fluid circuit is unspecified.

### Additional details in the models

The stern handling arm, enclosed drive and transit locks explain handling and support in the still. Their exact mechanisms are proposals. The auxiliary battery has paired tubes at three stations per side. The bridge galleries taper above a bank of lit rooms. Read these additions against the original silhouettes before propagating them to another ship.

### Landscape and scale

Both scenes use original 16×16 textures on a culled valley mesh. A close camera study shows a jagged grass edge on the earth, gravel steps, a pale bank and darker blue channel. Skybattle varies four opaque water tiles across the bank and channel. Each top face spans one tile with a whole-texel offset. The four finishes use 246 to 256 distinct offsets each. Short glints still repeat near the camera. The siege valley retains two water finishes. They do not model flow or refraction. At trailer distance the valley reads through the bank outline and snow line. Most fine texels disappear in haze. Skybattle exposes the channel below the keel. The siege shot mostly exposes the distant ridge.

## Skybattle

### Beam fleet

[Review both classes](../assets/concept/00-Start.html) with the painting first, then the full shots and matching 3×, 6× and 10× crops. Both use the same lighting, camera, 48-block hull length, seven-block structural depth and four twin chase mounts. Width counts structural blocks before armor and outriggers.

| Class | Construction and operating intent | Editable set |
|---|---|---|
| [Beam battlecruiser](../assets/concept/skybattle-13.png) | Primary interpretation of the painting. The boiler shelf widens from nine to eleven blocks at station −15, two stations earlier. A three-course oak sill carries the paired stacks above the recessed red return. The valve bank shifts 0.64 block aft. Thirteen blocks under the gun keep a slim profile toward the bow. Two four-tube banks sit beside the raised chase mount. | [Cruiser](../../studio/studies/skybattle-13.blend) |
| [Beam battleship](../assets/concept/skybattle-15.png) | Heavy derivative. The fifteen-block waist supports a wider cradle. The accelerator gains 32% in diameter, sits 0.92 block higher and loses 6% in axial length to fit inside the shield. Four banks of four vertical missile cells flank the forward guns. | [Battleship](../../studio/studies/skybattle-15.blend) |

The [launch inventory and routes](ship-operations.md#outgoing-missile-cycle) account for seven outbound shots per variant. Compare the overhead cutaways with the chase guns before judging launch access. The warm caps are remaining rounds. Both designs use open square tubes. The larger weapon deliberately moves the breech pilot to (319, 386), pivot pin to (483, 366) and terminal to (675, 290) on the reference grid.

The Beam discharge collection contains 289 added emissive chips and streaks in each class. The bursts thin along the ray, with a second spray at the target. These are static geometry for the firing pose. Reposition them if the muzzle or target moves.

Render each packed set with its saved Sky Duel camera. The numbered results below and the procedural generator cover the earlier 15-block baseline. The two class files are independent Blender assets. Both retain a squarer stem and darker stern intake than the painting.

### Procedural baseline

**Interpret the outline.** Follow the gold belt from left to right. It wraps a nearly square stern below the cargo and boilers. The flank projects outward below the gun platform and stays deep behind the drive. The upper iron plates and timber rail form a longer wedge beyond the gears. The lower courses end earlier, leaving daylight above the small projecting foot. Only the narrow stem continues through the end of the rail. The gearing, propellers, rudder and foot are attachments. Counting them as hull thickness would overestimate the beam.

**Use the turret as a ruler.** The painting shows three separate edges under the breech. The red stepped base ends first, a strip of dark deck is visible beyond it, and brass posts stand on the outside edge. The wall below the posts steps out from the pair of aft valves. The little square socket belongs to that wider wall. The old model in `dc8af58` carried eleven blocks through the middle but put the projecting step almost against the posts. The top and side views have different jobs here. The top view measures usable deck while the side view shows where the width changes.

**Test the inference.** Use the saved Sky Duel camera and a deck plane at local Z = 3. On the 1344 × 756 reference the near corner under the back of the railing is about (402,507). Projecting that ray onto the plane gives (−9.08,−6.00). With the hull centered at Y = 0.5 this suggests a beam near 13 and a shoulder beginning at X = −9. The old corner at X = −8 and Y = −5 projected to (408,498). Moving the corner aft matters as much as adding width. A different reading of the painted seam at (394,503) would imply roughly 11.5 across. The painting cannot establish an exact block count.

Hold the turret and camera fixed and compare three candidate widths at X = −9. The outer cap reaches Y = −4.535. With the posts set 0.15 blocks inboard and 0.18 thick, their inside faces sit 0.24 blocks inboard. The gap is the transverse separation in plan. It does not guarantee a traversable path around every fitting.

| Beam | Inside of near posts | Gap to projecting step | Projected shoulder corner | Interpretation |
|---|---|---|---|---|
| 11 | −4.76 | 0.225 | 390,502 | Little room for the strip of deck |
| 13 | −5.76 | 1.225 | 403,507 | One clear course and the closest corner |
| 15 | −6.76 | 2.225 | 417,511 | A second course and a shoulder too far right |

**Refit the neighboring sections.** The earlier 13-block choice won on one corner. It left the whole gun platform looking narrow beside the bed. The wider reconstruction changes both the beam and the station where the side steps out. The near deck corner at (−10,−7,3) projects to (399,516), about three pixels left and nine below the chosen landmark. This sacrifices some corner alignment for a second visible course beside the turret. Keep the original camera, turret and centerline. The measured cap-to-post gap is 2.225 blocks. This is a design choice under uncertain perspective.

**Reconstruct both ends.** The structural hull measures 48 × 15 × 7 at its maxima. From the short stern, widen quickly under the cargo, hold the paired valves one step inside the widest wall and keep all three gears beside that wall. The deck stays broad through the chase battery before narrowing to the stem. The keel steps inward twice below the belt behind the drive to expose the drum.

| Ship X, inclusive | Length | Blocks across | Read in the shot |
|---|---|---|---|
| −20 to −18 | 3 | 3, 5, 7 | Short stepped transom above the rudder |
| −17 to −16 | 2 | 9 | Crate and small inspection rim |
| −15 to −14 | 2 | 11 | Locker and return to the boiler sill |
| −13 to −11 | 3 | 13 | Paired aft valves |
| −10 to 3 | 14 | 15 | Full steel wall under the gun, walkway and drive |
| 4 to 7 | 4 | 13 | First chase mount and timber bulwark |
| 8 to 13 | 6 | 11 | Four ports above copper lines |
| 14 to 16 | 3 | 9 | Rising belt and brass inspection plug |
| 17 to 18 | 2 | 7 | End of the timber wall |
| 19 to 21 | 3 | 5 | Cutback above the projecting foot |
| 22 to 24 | 3 | 3 | Narrow railed deck |
| 25 to 27 | 3 | 1 | Stem with smaller cheeks and converging rails |

**Mechanical fit.** The six wheels sit 7.96 blocks from the centerline with short spindles to the hull. Move the pods out one block, aft 0.85 and up 0.72 relative to `9b9dc33`. The first wide trial moved two forward tips outside their ten-pixel tolerance and hid the clamp catch. Shorten both bearing stacks, adjust the forward phase and recess the lower armor. The revised forward tips project to (618,474), (674,499), (694,572) and (657,614). The visible hubs project to (458,616) and (637,544). Check the entire swept disc, the struts, the shield and all eight chase rays.

**Read the stern at three scales.** In the full scene the shadow beneath the belt connects the fin, canted nozzle and drum. Keep daylight between the fin and nozzle. At medium scale follow the cargo steps into the timber ledge. The earlier projecting shelf covered the upper steel above the valve boxes. Moving the boiler would also move the two stacks, so keep the casings fixed. Widen the three stepped courses under the stores, move the fence out with them and recess the three courses under the boiler. The far casing sits lower, so the inner edge of its ledge is farther out to clear the regulator.

At 10× the dark sockets flank a bright multi-part center. A high ledge hid the fittings in the first trial. The revised courses are 0.156 blocks high with aligned grain. Rays on the 1344 × 756 grid reach the sockets at (297,495) and (335,489), gold pin at (317,491), oak at (317,501) and upper steel at (321,518). The raised fasteners and four studs interpret small highlights. The painting does not establish their count. Check the terrace corner at (165,524) separately from the board at (175,523).

**Fifteen-block color check.** The shaded stern now uses separate steel and brass tiles. On the common grid, compare the painting, `9b9dc33` and the wider build in order. The 111 × 29 patch at (144,551) reads RGB 34/32/33, 32/40/45 and 33/36/36. The 120 × 22 patch at (148,582) reads 87/59/32, 108/76/38 and 82/56/31. These are channel medians after Lanczos scaling. The new belt is slightly dark here. The 120 × 40 cargo window at (109,493) still reads lighter at 71/46/37 against 64/38/23. The aft valve marker also sits lower and catches too much light. Check these separately from the broad wall.

**Earlier shadow trial at thirteen across.** Compare median grayscale bytes after Lanczos resizing to 1344 × 756. The rudder window (157,670) of size 35 × 43 reads 40 painted, 41 before, 52 with strong fill and 44 with reduced fill. The angled nozzle (273,653) at 40 × 30 reads 36, 37, 49 and 40. The belt (148,582) at 120 × 22 reads 64, 76, 91 and 81. The lighter fittings are easier to separate but the belt remains too bright and the dark transom is still cooler than painted. These windows mix faces and gaps.

**Construction proposal.** Keep the structural steel in full cells. Treat the repeated three-course edge as one modeled oak trim section per bay. Three ordinary slabs would be 1.5 blocks tall and would cover the sockets. Place one casing with modeled bolt heads, then fit a separate connection only where a service line needs to attach. The iron stock and five plank faces belong to a rudder assembly. The nozzle and canister have separate mounting points. These are possible placement units. No runtime blocks or steering behavior were tested.

**Check the other end.** Lifting the whole bow bracket closed the gap but pulled the gold end too high. The final iron shoe extends lower. Its knee drops 1.39 blocks over a run of 0.68 and meets the bracket. The knee is visible at (699,484). The revised outer rail is one block farther out. Check the return at (384,490) and the brass cap at (432,479).

**Chimneys in the baseline.** The following camera adjustment applies only to the baseline. Both beam classes keep the right stack as the master and mirror the full bank at its physical height. The left shaft was 0.98 blocks tall and the right 1.40. The far boiler projects higher in the shot, so matching shaft lengths alone would exaggerate the difference. Both shafts now measure 0.54 × 0.54 × 1.40. The far casing is 0.74 blocks lower. The upper edges of the four-piece lips project to rows 417.01 and 417.30 on the 756 grid. The adjacent short steam outlets are separate.

**Read the steel separately.** The old midsection window mixed the iron with gears, light seams, the belt and dark gaps. The broad median was already above the painting while the iron beside the socket was below it. Sample exposed faces first and check the nearest object and finish in Blender. Use a separate warm steel tile on the upper wall. Preserve the original stove plates on the right chimney and leave the keel dark.

The following medians from the earlier eleven-block study use 8 × 8 patches after Lanczos scaling to 1344 × 756 and grayscale conversion. The painting coordinates are visual correspondences. The steel sample centers in the updated frame hit the Citadel or quarter plates. The right stack is a control for unintended change.

| Region | Painting point | Render point | Painting | Before (daf68ad) | Eleven wide (dc8af58) |
|---|---|---|---|---|---|
| Aft steel | 271,557 | 268,550 | 58 | 47 | 54 |
| Steel above valves | 310,540 | 310,542 | 70 | 62 | 72 |
| Forward quarter plate | 369,526 | 366,529 | 52 | 68 | 78 |
| Below walkway | 411,519 | 414,506 | 82 | 76 | 90 |
| Beside the socket | 437,507 | 437,508 | 81 | 72 | 85 |
| Above gears | 459,494 | 451,498 | 77 | 76 | 87 |
| Right chimney | 302,437 | 304,437 | 89 | 125 | 125 |

**Earlier light study.** The socket patch shifts from RGB 81/70/66 to 103/80/65 against 99/77/60. The forward quarter plate is too light where the painting has a dark return before the shoulder. Restore that local shadow before changing the whole steel finish. The window at 330,422 covering 285 × 183 pixels has a revised median of 78 against 65 painted. The walkway is also brighter than painted. Earlier patch samples below describe their respective studies.

**Recheck at thirteen across.** The fixed 47 × 42 window starting at (395,501) now has a median of 75 against 74 painted and 83 in the eleven-wide still. The timber under the boilers reads 70 against 71. Above the gear the small steel sample at (451,498) reads 78 against 77 painted. Next to the socket at (437,508) it reads 75 against 81. The walkway remains lighter at 74 against 58. The gear is now farther forward in projection and the light on the bracket is harder than painted. The wider middle improves the deck gap but does not eliminate these differences.

**Earlier width test.** Scaling the hull about local Y = 0.5 to beams of 7, 9 and 11 with the camera fixed gives horizontal spans of 683, 688 and 692 grid pixels. At x = 280 the vertical spans are 150, 156 and 162. The old nine-block hull occupied 208 there. These are unions of projected mesh faces with vertices rounded to pixels, including the exposed deck. The width is still an interpretation. The stern steps in twice below the belt. Around the reduction drive the second setback is delayed to carry the deeper armor.

**Aft deck.** The horizontal interval from the stern cleat S03 to rear pilot S43 measures 240 pixels in the painting and 231 in the new frame, up from 206. Refit the containment field to the entire ship after moving the stern. The tall near stack at 304,437 is a different outlet from the marked far stack.

**Which surface is lit?** In `c3d1f65` the S06 marker hit a gold stud, S21 a post, S50 the preceding gold winding and S59 the white core. At 10× the painted samples fall on the latch surround, floor edge, terminal iron and fin against the jet. S39 now samples the aft end of the same return. Keep the painting fixed. The following graded RGB medians compare the painting, that earlier frame and the revision in eight-pixel squares on the 1344 grid. Both renders use the revised coordinates.

| Part | Render point | Painting | Earlier | Revised |
|---|---|---|---|---|
| box (S05) | 159,493 | 137/87/52 | 90/55/39 | 137/83/50 |
| clasp (S06) | 225,480 | 94/64/38 | 164/106/45 | 91/63/44 |
| floor edge (S21) | 438,484 | 62/35/26 | 105/65/47 | 72/50/42 |
| tube (S27) | 643,391 | 169/134/101 | 117/97/77 | 159/140/118 |
| rib (S31) | 505,535 | 122/98/86 | 75/67/59 | 97/86/79 |
| aft corner (S39) | 399,453 | 56/42/41 | 117/51/41 | 73/43/37 |
| terminal (S50) | 700,293 | 137/165/167 | 130/157/162 | 129/155/160 |
| fin edge (S59) | 1047,438 | 192/146/133 | 188/146/118 | 185/146/134 |

The terminal color was already close. The wider lip and the thin blue gasket change the outline. The rib patch includes dark grooves. Two rows higher the steel reads 115/102/93 at (506,533). The motor core at (1053,435) moved from 255/220/206 to 255/244/242 against 254/252/252 at (1049,435). The first amber patch at (1066,431) is too dim at 239/172/129 against 251/223/163 at (1062,432). The painted fin and jet boundary is approximate. A ray through the main ship alone cannot identify a missile.

**Stern at 10×.** Follow the copper post up to its elbow and across to the yellow cap. The crosspiece extends across the beam. In the previous pose it pointed nearly at the camera. The painting supports a short handling arm. The earlier winch was speculative and hid the fence. The revised deck has three courses of oak across five widening steps, two rails with short returns and a single framed crate beside a tool box. The locker stud lies above the red case. On the saved mesh, independent rays at (64,491), (80,514), (159,493), (223,480) and (231,504) reach brass, copper, oak, the gilt latch stud and red copper respectively. The transparent grid still passes over the elbow. The shorter exhaust carries the steam in each bank. The tall stacks have narrower rims and two dark bands. Their plume routing is an interpretation.

**Skybattle at shot scale.** The aft deck has more room and the rudder sits closer to the painted station. Lowering the aft ports and pitching the hull by 0.042 radians around the trunnion improved the overlap with the belt. The post center is now two pixels right and five above its target. The foredeck carries a fifteen-block timber bulwark and four diminishing twin mounts. The ports sit closer together, leaving a continuous stretch of brass below the smaller bow socket. The near drive now fills the gap between the gears and the lower hull. The final step is still sharper than painted. The intake slots are visible between projecting stiles. The two rows of flues and the aisle between them are clear from above. In the shot the forward outlet nearly touches the breech silhouette. Each triangular support now has one inclined plane, a recessed panel and a square foot. At full frame the feet still read as blocks. The rear bell reads narrower and the new wear marks are more evenly distributed than the painted highlights. The shield now shows faint cells behind the brighter front lattice near the crown. The crown and limbs now follow the painting closely at shot scale. At 10× the individual cells, the exhaust and the shadows between crates still differ.

[Original painting](../assets/concept/banner-skybattle.jpg) · [Numbered key](../assets/concept/anatomy/sky-key.jpg) · [Cycles still](../assets/concept/render-blender-skybattle.png)

**Composition.** The projected accelerator axis measures about 392 pixels in the painting and 384 in the render. On the same camera the local pivot moved 1.25 blocks forward and 0.76 down. The front of the receiver now lies 4.96 blocks beyond its middle band. The forward collars repeat every 1.87 blocks. Compare the pilot, bearing and terminal separately. Their signed screen errors are (+0, +3), (+1, −5) and (−8, +5) on the review grid. These are projected object centers. The brightest point of the flare lies beyond the terminal.

**Drive at 10×.** On the 1344 grid the aft and forward hubs land at (455,622) and (639,547) against (465,620) and (644,547). The large wheel centers at (509,539). S30 uses a spoke because its old sightline hit the hull. The S35 iron face sits 0.12 blocks inside the gold rails. The central stud stands 0.05 above the iron. The old dark plug projected 0.095 beyond its frame despite appearing recessed.

**Small mechanisms at 10×.** In `90c06d5` the separate carriages overlapped in projection. The new S26 marker hits hood iron on 75 of 81 rays. Check the yellow straps independently at (570,398) and (575,395). The old S27 point at (649,398) now sees the hull. Follow the tube to (643,391). At S20 the enamel sits below the brass strip with a bronze lip. The 8 × 8 median moved from 96/100/90 to 78/80/72 against 64/53/37. Recheck the bottom reflection and the shadow under the hull.

In `847864b` widening the S35 opening increased iron coverage from 35 to 48 rays out of 81. The patch median moved from 165/109/47 to 92/65/49 against 74/47/25. The center was already dark. The old rails occupied too much of the patch. Compare the adjacent S34 saddle separately. The cut face was too bright while the lower step was too dark. Four finishes now share one stepped mesh. Compare the native RGB medians below using square patches centered on the listed grid coordinates. The key remains lighter than painted at 93/65/49.

| Drive plane | Center | Side in grid pixels | Painting | 847864b | Latest |
|---|---|---|---|---|---|
| Tread | 558,535 | 8 | 191/139/74 | 200/147/87 | 191/135/73 |
| Axial cut | 548,551 | 6 | 86/58/46 | 196/134/67 | 85/57/40 |
| Upper riser | 578,548 | 6 | 202/149/72 | 201/138/75 | 205/145/77 |
| Lower riser | 587,563 | 8 | 202/144/77 | 160/101/33 | 205/147/83 |

**Counting S37.** The four visible tips near (620,480), (676,507), (690,564) and (650,616) cover only part of a circle. Fit consecutive tips in that order through the saved perspective camera. Allow the shaft position and pitch, forward station, phase and radius to vary together while keeping both hubs and the plug near their painted positions. Trials of four through eight blades gave about 26, 10, 6, 8 and 12 pixels RMS tip error respectively. Six is the working interpretation. The upper inboard paddle remains more exposed than in the painting. Check the hidden side before relying on this count for animation.

**Material review.** S44 is gold by direction. The old clamps borrowed gear brass for the lugs and the band looked peach under warm fill. The revised stepped facing and lugs share a dedicated yellow 16 × 16 tile. Compare the yellow tread, shaded return and iron pad against S29 gear brass, the old S34 turbine brass and S48 red copper. S20 uses passive blue-grey enamel beneath brass. The two orange marks suggest an amber lens and indicator, though reflected light is possible. The changes to sky and lighting also affect the image. These frames cannot isolate the contribution of the new textures.

**Gold comparison.** Center the viewer on S44 at 357,369 in the painting and 351,374 in the still. The median over an eight by eight patch on the review grid is RGB 201/148/74 in the painting, 206/149/88 in `022e192` and 204/142/76 in the latest frame. A first yellow tile reached 223/183/129. Testing darker tile variants under the same lights helped recover the ochre return. The viewer samples source pixels before overlays. This measures one graded patch. The outer iron plate used to leave just 0.17 blocks of the 2.03 radius visible along each flat. The new 1.67 radius leaves 0.36. Shorter lips bring the pilot closer to the rear facing. Both copper returns now enter from above. This exposes a wider shaded gold strip. At 10× the tread wear remains more regular than painted. The first mottled tile averaged 0.549 on red and failed the packed gold check. Broken horizontal highlights lift the generated mean to 0.571 without changing the test.

**Crown plumbing at 10×.** In `2275914` the near ferrules projected to (365,347), (385,342), (404,337) and (423,333). The S45 marker hit a gold strap, masking an offset of roughly one whole clamp interval. The painting suggests near clamp centers around (386,335), (407,330), (426,326) and (444,321). Intersect those camera rays with the receiver plane at local Y = −0.78. This suggests moving the supports about 1.16 forward and 0.34 up. The new near iron cheeks project to (387,336), (408,331), (427,327) and (445,322). All four saddles belong to the receiver, including the last one beyond local X = 0 where the forward barrel uses a different scale.

The S45 eight by eight median moved from 185/133/65 to 86/58/44 against 100/78/55. That patch mixes several surfaces. In the three gaps check (397,330), (416,325) and (435,321) on the render grid. A ray one row lower at (416,326) hits the bronze lip. The model uses opaque, faintly luminous faces to suggest sight windows. A single painting cannot establish glass, fluid or a working gauge. At S43 a bright core trial washed out the pilot. The final tile has a three-texel vertical stripe. The median at (320,405) moved from 179/218/230 to 130/192/208 against 133/197/207 at (320,402). The model still lacks the painted light falloff around the edges.

**Guide and coils at 10×.** The old S46 point (433,354) picked up grey iron. Seven rows up the painting reads 211/255/249. Along y = 349 − 0.28(x − 433), search within seven rows for green above 155 and green and blue exceeding red by more than 12 and 10 respectively. Round native positions to the 1344 grid and bridge single missing columns. The upper guide spans x = 408–470 in the painting, 402–431 before and 406–470 now. After re-aiming, the ray at (433,348) hit the iron lip. One row down it hits the shoulder filament. Check that the filament disappears beneath each stepped band.

I read ten spaces between the final stepped band and the dark muzzle, with nine broad gold dividers. The flare makes the last interval uncertain. The old twelve spaces crowded the receiver despite a good overall length. Three narrow copper ribs turn down each shoulder. Thin raised edges catch light above iron shoes carrying a cyan insert. The painted lower copper is darker and the gold has finer yellow flecks. The sleeve center moved aft while its forward seal stayed at the beam origin.

**Relief and scale at 10×.** Trace both the lit edge and its shadow against an adjacent surface. The nine S47 rings now stand 0.335 blocks above the copper ribs, up from 0.18. The S43 lamp sits 0.38 blocks farther aft. The light catches a stepped iron lip between two dark plates. The red ledge under the S40 diagonal steps toward the camera in three sections. The original brace slope remains continuous. Reducing the interior variation on steel and gold to a third preserves dark joints and diagonal belt marks without making the faces metallic.

**Ends of the hull.** In plan the old bow narrowed to a point, yet the last two armor courses overlapped in projection. Start the undercut at X = 20 and follow four short keel steps beneath the rail. At the opposite end check the small returns under the wood against the much larger quarter plates. The fin and booster have separate silhouettes. The painting supports an angled nozzle with a smaller outlet. Its internal flow and the stock travel remain unverified.

**Rear profile correction.** At 6× the gold shoulders show alternating bright and dark strips across the band. At 10× the dark rims also show short square returns. The earlier smooth bevel captured the diagonal envelope but erased these smaller faces. Five steps per shoulder on each of the three rear bands, their insulators and the three closure plates approximate this rhythm. The exact count is uncertain. The first trial exposed the upper cyan rail through the steps. Widening the flats covered it again. The dark rims remain harder to distinguish than in the painting. Keep the continuous S40 mount slopes and S47 forward bevels separate from this decision.

**Hull and breech shadows.** The original low sun barely reached the visible flank. A hull-only trial showed the effect of recessing the shelf with the lights held fixed. The revised key comes from above the bow on the visible side. Its direction is an artistic offset from the bright horizon. Reduced fill preserves the shadow under the belt and between the three stepped rear plates. The square pilot stays dimmer than the firing end.

In the earlier shadow study we rendered the same 1344 × 756 crop at 12 samples with the key on, off, then on with only its shadows disabled. Compare the first and third passes using the mean absolute change in 8-bit grayscale. In the stern region (160,550)–(356,620) the change rose from 0.06 to 8.31. Across the receiver (304,362)–(404,447) it rose from 1.67 to 5.05. These screen regions include adjacent surfaces. The measurements demonstrate the influence of cast shadows in each setup. They cannot establish the painting's lighting or separate the contribution of every edit.

### Skybattle broadside and counterfire review

Use the [full painting](../assets/concept/banner-skybattle.jpg) and [full frame](../assets/concept/render-blender-skybattle.png) on the common grid. The clearest difference in apparent weight occurs under the boiler bank and behind the reduction gears. The top edge of the deck and the axis of the propeller already line up much better than the lower contour. Widening the whole model would move the rail, pipes and gear faces together and increase the shield radius.

| Crop on the reference grid | Painted cue and interpretation | Model and remaining difference |
|---|---|---|
| 289,420 to 662,696 | The dark side continues well below the belt behind the first wheel. The upper hanger disappears into this mass. Little sky shows above the small drum. | From local X −9 through 6, two seven-wide courses support projecting iron tiles on both sides. The first course below the belt has two broad timber steps. The gear shafts and rotor planes stay fixed. The painting has softer transitions at the bottom of the side. |
| 315,497 to 438,620 | Small timber boxes, separate grey valve heads and two red runs read as a connected service assembly. The long pipe sits below the gold. | The raised sockets and bearing-steel collars are separate pieces. The red drops feed two copper runs. The sockets are still more regular and the unions darker. |
| 180,403 to 335,520 | The foreground cap has a sunlit face. The higher rear outlet rises above a shadowed bank. The mouth is dark, its lip narrow and the step at its foot is short. | Two banks of five square doors each have two courses. One outlet per bank emits steam. The tall casings have independent dark straps, a narrow foot and thin square rims. Their silhouettes are straighter than the painted ones. |
| 208,508 to 349,622 | A broad oblique light streak runs up to the right across warm yellow squares. Cooler, dimmer streaks repeat on charcoal armor. The brightest seams are on the upper and left edges. | Three original 16×16 tiles share the direction with different contrast and grain. The visible flank reverses texture X. Their exposed edges come from the color tile with flat normals and zero metalness. Repeating diagonal bands remain more regular than in the painting. |
| 989,73 to 1282,311 | Follow two dark tips below the beam, then five under the far side of the enemy. The short bright ends behind them point down and away from its hull. The high flecks fan out from the impact. | The two direct wakes run back toward the shield. Five additional rigs point back at the bow with bright jets and separate fading wakes. The debris above the ring remains an interpretation. The right-hand tips are heavier than painted. |

**Rendered color checks.** On the common grid the 8×8 RGB medians for S08 are 110/86/69 in the painting and 110/88/74 in the still. At S09 they are 91/84/84 and 89/84/83. S12 is cooler and lighter at 52/49/51 against 46/38/38. S13 is slightly darker at 174/120/59 against 183/128/61. Inspect the entire diagonal before changing the palette. The S15 marker now hits a lit steel collar while its painted counterpart includes deep shadow. S16 remains muted red at 125/61/41 against 158/78/58.

**Material interpretation.** S13 is yellow enough to read as gold in the lit patches. Its shadow is browner than S44. Retain a brushed brass belt as a tentative interpretation and reserve brighter yellow gold for the breech, collars and engine cover. Compare the same surface under both lights before identifying a different block. The darker iron and lighter stove tiles use the same broad streak with reduced contrast. Compare against the inside of a socket to check that the rim still reads at delivery size.

**Light and distance.** The warm gold bands, copper ribs, cyan threads and warm cut across the valley separate at shot scale. The stepped clouds read as long shelves. A fine shore curves below the keel. Five oaks stand on a broken turf shelf. A more distant grove shows through the haze above it. Three spruces pick out the snowline on the right. The painting has more detail on the shaded side of the trees. The painted sunset is yellower, with finer silhouettes at the horizon. Two smaller signal masts flank the main aerial of the struck ship. Four small pickets share the cruiser meshes beyond the two larger escorts. Their bridges and hull lights stand out more sharply than the painted silhouettes.

**Island and ridge at 10×.** The earlier near island occupied rows 409–508 with its crowns merging into a green block. In the painting the leaves start near 438 and the rock ends near 510. Back-project the trunk bases onto the grass, then check their tips separately. Using a 0.428-block pitch here separates the short trees from the taller middle oak. The grass height and underlying soil vary by column. At this distance the 16 × 16 pixels mostly blend. Read the grass edge and stone in steps across several blocks.

The old snow, rock and foliage had similar average color to the reference in a broad crop, yet snow continued down the exposed wall. Check the ridge in two bands on the review grid. Sample every second pixel from (1140,460) to (1320,510) for needles and snow, then (1140,510) to (1320,581) for rock. Stop before the upper bounds. Intersect just the valley and thin snow meshes, taking the nearer hit. This ignores smoke, haze, cutout alpha and flying objects. The saved camera finds oak starting at row 440 and stone at 3184 of 3240 wall samples. A quarter-block layer sits above the ledges. The spruce tops and the smoke trails crossing the crest still differ in spacing from the painting. The bare spur beneath the low missile and the foreground pine bank now step down toward the viewer. Moving the amber haze back brought out the rock grooves but cooled the floor under the keel. The river study below adjusts the low haze and adds local illumination.

**Ridge and ravine at 10×.** In `7a06245` the foreground trees rose into the painted ravine. The two shelves above them had scattered snow and little separation from the amber haze. Lowering the near terrace opens the view. Shallow snow now follows the crest and collects in small pockets down the rock. A local falloff reduces the lit haze in front of the spruces. The broad snow and trees rectangle is now darker than painted, and the western snow strip remains too bright. The lowest trail now fades below the middle spruce. The painted slope has finer streaks.

At two-pixel spacing on the same grid, the western, middle and eastern crowns show needles on 128/169, 70/169 and 87/156 rays. Moving the middle tree one cell and retaining the outer needles raised its count from 53/169. The ledge shows ice on 125/207 rays. The ravine from (1140,606) to (1290,661) shows earth or rock on 2092/2100 rays. Below it, (1140,681) to (1290,747) shows conifer foliage on 1328/2475 rays. These checks use solid surfaces. Compare the graded native RGB medians below for color, including smoke and leaf transparency.

| Feature | Grid rectangle | Painting | 7a06245 | Latest |
|---|---|---|---|---|
| Western spruce | 1198,462 to 1212,478 | 108/82/50 | 146/102/61 | 123/82/46 |
| Middle spruce | 1266,461 to 1281,477 | 116/86/54 | 144/98/57 | 121/81/44 |
| Snow shelf | 1172,483 to 1214,496 | 153/124/107 | 158/125/101 | 172/149/136 |
| Rock wall | 1188,540 to 1260,588 | 104/73/56 | 114/85/62 | 107/78/59 |
| Ravine | 1140,604 to 1270,661 | 98/70/52 | 74/58/33 | 112/80/63 |
| Pine terrace | 1150,681 to 1290,747 | 58/47/31 | 24/18/10 | 58/45/27 |

**River under the drive.** Follow the painted water from the pool at (484,664) through (433,710) to (384,746). Rays onto the water plane land near (−7.4,74.0), (−11.7,64.5) and (−15.5,58.2) in the terrain generator's horizontal coordinates. In `6e02a55` grass, shoal and gravel occupied these three rays. Opening the bend and widening the pool put all three on the stream. At two-pixel spacing the saved mesh shows water across 345 pool samples, 80 bend samples and 90 outlet samples. A separate check walks edge neighbors across the whole water surface.

**Terrace at 10×.** A gravel ledge projects over the near shore. The oak starts on solid ground, even though the ray through the crown would meet water farther back. Reserve space for six bank oaks before scattering trees. A stepped rock spur breaks up the foreground. The sunlit gravel measures 132/107/87 against 172/137/107 in the painting. The pool measures 89/78/74 against 85/75/75. The oak still looks too gray. The painting shows a more irregular gravel edge and longer lateral shadows. The water is still opaque and the dark channel transition needs a separate close-camera study before a low flyover.

The first haze test flattened the river. A separate volume now starts behind the deck and grades from cool light on the left into amber on the right. Compare the per-channel image medians over fixed rectangles in the 1344 × 756 grid. The bounds include multiple surfaces. These measurements check broad color relationships and include the effect of moving the ridges.

A global saturation trial pushed the blue median of the distant ridge down to 26 against 98 in the painting. The final compositor measures red minus blue after bloom and increases saturation only in bright warm regions. The haze thins toward the ground. The field has less central opacity to avoid washing out the gold. The lighting comparison below covers `ae08d70` through `022e192`, before the closure study. The distant ridge and valley floor moved closer to their painted values. The changed trails cross the snowy ridge and raise the median blue there. The new sky varies brightness by angle around the sun. Its rays are a background effect. From (1330,166) to (1344,197) the solar core moved from 255/233/199 in `847864b` to 255/251/225 against 255/250/214. The haze beside the fleet still looks pale.

| Region | Bounds | Painting | ae08d70 | 022e192 | Latest |
|---|---|---|---|---|---|
| Solar halo | 1240,125 to 1323,173 | 251/224/166 | 250/220/175 | 250/223/182 | 253/219/179 |
| Distant ridge | 918,384 to 998,421 | 193/137/98 | 173/128/86 | 177/133/94 | 187/143/107 |
| Island | 916,441 to 1007,501 | 113/83/57 | 113/91/45 | 118/92/50 | 109/87/56 |
| Snow and trees | 1170,464 to 1328,532 | 135/106/78 | 141/108/67 | 144/115/93 | 131/96/69 |
| Valley floor | 400,665 to 600,739 | 79/73/66 | 74/66/53 | 73/73/62 | 89/83/73 |

### Field and missile paths

**Shield silhouette.** Compare the shoulder, crown and right limb independently. In `b385f4c` the crown almost matched but the left edge at x = 25 started at y = 312 against 368. Ending the rails at their posts brought the edge to 346 in `3b8c9a1`. The next trial narrowed the last bow station, seated the last uprights on the preceding course and stepped the unsupported timber back over the transom. The 48-block length survives. Fit the field to all the vertices after aiming. The center is now (3.076, 5.799, −9.407) with a radius of 27.95 and 0.25 blocks of radial clearance in the saved pose.

For each of 28 painted points in `check_sky_rim`, subtract the radius from the shortest distance between its camera ray and the center. Convert to equivalent pixels at center depth. RMS fell from 4.45 to 1.19 and the worst miss from 8.87 to 3.27. Check vertical displacement separately. Resize to 1344 × 756 with Lanczos and take the first row where at least four of nine adjacent pixels meet the cyan test below. At x = 25 the graded edge starts on row 366 against 368. At y = 625 the last cyan column over nine rows is 906 against 905. Refit the seventeen main cubic paths against their previous projections and the new sphere. Rotating the complete grid moves the bright junction away from the brass cap, though a line still crosses the post.

**Rim and glare at 10×.** Compare the 174 × 25 strips starting at (341,185) and (341,210). Count native pixels with green and blue each more than ten levels above red. Round the scaled rectangle bounds before sampling. In the first strip cyan covers 53% of the painting, 27% in `9fdf89f` and 46% here. In the next strip the same figures are 8%, 8% and 13%. This measures cyan coverage, including the sky behind the grid. The stepped outlines in Cycles remain more regular and the second layer fainter.

In `b385f4c` the beam exited near (722,290). The front cell along the ray through (695,298) lay about 19 blocks from that exit, yet the sight line passed within two blocks of it. Fading cells by their distance to the exit left cyan lines across the last collars. Use the perpendicular distance from the exit to the viewing line for the glare. Keep the lattice intact. The shader samples the radial normal for every face of a step. The exit is fixed at scene generation. Recompute it if the gun moves.

**Contact and echo.** In the square from (700,610) to (742,652), the fraction of native pixels above 230 on all three channels is 6.9% in the painting, 29.5% before and 11.1% now. The lower pink strike uses shorter amber sparks. The three edge strikes retain long bright streaks. Both rings lie in each strike's tangent plane. Check the outer fragments and inner flecks independently of the core. The isolated echo has pale debris without a new orange strike. These phases describe one still.

At 10× trace the orange wake above the pink strike across the lower rim. It ends at a separate ivory jacket, with the dark nose at (845,650). Its centerline tip lies about 1.55 blocks outside the sphere. The camera ray through that tip enters the sphere beyond it. Moving the rig to the far side along that ray preserves the projection and fails the depth test. The pink contact lies at (721,631). At y = 280, 315 and 340 the two outer paths have horizontal separations of about 16, 16 and 18 pixels, interpolating between neighboring projected samples on the outward turn. Individual ash clusters can still overlap. The painting does not define the hidden launch fixtures.

At S58 the nose already sat near (896,345), yet the pale jacket almost vanished. Refit the cubic tangent against the projected tail as well. The jacket now extends about 16.5 pixels right and 4.9 up from the cap. A trial exposed a pink fleck through the side because sample spacing varies by path. Anchor the jet to the jacket end at 1.30 blocks. Skip hot trail centers within 1.74 blocks of the nose and interpolated hot flecks within 1.65. These are visual clearances in a single frame.

**Lower arcs at 10×.** The painting shows three small dark ends with short bright tails below the beam at (981,250), (948,277) and (936,301). Treat these as three extra incoming rounds. The launch fixtures and depths are inferred. The same full-size rigs project at camera depths 116, 105 and 97 blocks. The three detached shapes at the far right read as bare floating rock. Their depth and underside are uncertain.

At 10× the direct pair near (1040,230) and (1019,251) have bright motors below and left of their noses. The flanking group has dark tips near (1125,222), (1139,215), (1162,214), (1172,208) and (1151,246). Their motors are below and right. This supports a converging volley. The exact launch ship, curved flight behind the smoke and shield permission cannot be recovered from this frame. Only the terminal leg of each flanking shot is modeled. In particular, the nearby long smoke curves still belong to the incoming salvo. Check silhouettes in the gaps between wakes as well as motor direction and four contact pairs.

The original seventeen rig transforms and four contact transforms match `d3f2303`. For the static shot, drift affects the cooling particles. Near (1095,385) the bottom of the rose cluster bounds sits 11.4 grid pixels above the adjacent nose center. Check the nearest ten pixels to either side of the center. The test excludes the glow and small sparks. Five pale clusters cross the western snow shelf. The faint wake below has seventeen clusters in the ravine window with material alpha from 0.095 to 0.175. Check the transparency on the instance slots.

Compare the graded RGB medians for the bright turn from (1150,544) to (1172,562). The painting gives 156/137/125. The render moved from 113/95/94 to 154/139/136. In the lower trail from (1060,660) to (1095,678) the blue dropped from 93 to 67 against 58. The motor behind the low incoming round is still too bright. Emission, changes in particle coverage and warm fill all contribute.

**Strike camera.** In [the saved scene](../../studio/skybattle.blend), switch from `Sky Duel` to `Battleship Strike` for a 32 mm view along the armor belt. The same enemy fills 69% of the width measured across projected part bounds. Look for the two forward gunhouses stepping up to the bridge and cyan spill across the bow. Return to `Sky Duel` to compare S60. The angle of approach compresses the visible length in the banner.

**Battleship at 10×.** The target spans (1062,118) to (1191,224) against roughly (1065,120) to (1196,220) on the painting. The smaller destroyer starts at x = 1206. These are projected mesh bounds before glare. In `487107c` a miniature escort fit the outline yet had daylight under its bridge. Compare RGB medians from (1155,174) to (1166,180), excluding the upper bounds. The painting shows 178/130/89 against nearby sky at 232/189/140. The old opening measured 235/206/168. Before the sunset revision the new orientation placed a brighter engine band here at 190/152/122, up from 168/120/78. Compare the fan from (1176,161) to (1185,188). Its median moved from 197/148/107 to 178/133/89 against 171/123/84. The deck from (1122,150) to (1146,161) reads 142/105/70 against 144/108/84. The sky from (1163,144) to (1176,157) remains pale at 243/211/171.

**Construction.** The battleship presents its bow to the accelerator. At unit scale its armored hull is 60 × 11 × 6 blocks before fittings. The foreground citadel is 48 × 13 × 7. Inspect the broadside to see two forward twin mounts at different heights, one aft pair, four conning decks, four stacks and twin outboard drives. These are design choices for a full-size opponent. The painting hides the far side. All six gun centerlines clear in the saved pose and both rotor planes have 0.60 blocks of axial clearance to fixed fittings excluding shafts. The two swept discs clear one another by 0.59 blocks. A longer boss failed the axial test. Shortening its inboard end retains the stepped collar. The old center hit projected eight pixels right and six below S60. Aiming one block across the plate and 0.7 up puts the physical endpoint at (1084,179). The pulse ring sits 3.6 blocks back along the beam. A seeded pattern breaks its outline into arcs. At 10× inspect (1028,99) through (1208,231). Dark heads and short gold streaks rise above the ring in the painting. They could be ordnance. I interpreted them as hot fragments from the bow. Long white rays in the first trial hid the cheek plates. Short amber trails now separate the fragments from the cyan core. The highest piece rises slightly farther than in the painting and the bridge steps remain more regular. The lit tiles overlap the front of the plate. Moving one off the face or putting a fragment behind the bow failed inspection. Launch offsets stay relative to the bow when the gun moves. Damage is staged for this frame.

**Upper salvo.** Follow each casing, hot core, fading exhaust and ash separately. The first two rockets now show the length of the jacket. Two banks of stepped cloud occupy heights 24.5 and 32. The original bank at height 24 in this study clipped the edge of an ash clump despite clearing the centerline. All 3,128 rays to the upper ash bounds and watch mast corners now clear. The top arcs remain dense at their crossing and the pale embers on the right need more separation. These are posed effects. The launch hatches do not define the paths.

### Stern and cargo

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S01 | Transom | 91,565 | 97,550 | Close | The dark transom steps out beneath the post. A single brass course now wraps below two iron rows. The rear face remains darker than painted. | Preserve the stepped closure when changing the stern width. |
| S02 | Slotted end box | 80,571 | 72,565 | Close | Five dark vertical slots now separate six pale stiles between two projecting lips. The far end still falls into shadow. | Keep the five slits separate at delivery size. The unseen duct remains unspecified. |
| S03 | Stern post | 80,514 | 80,514 | Close | The short red post supports an overhanging horizontal yellow head above the deck edge. | Keep the projecting head inside the measured shield envelope. |
| S04 | Quarterdeck | 158,534 | 158,523 | Close | Three staggered timber courses turn behind the cargo. The two low rails follow the outer steps. A lower tool chest on the far side opens a strip of floor between the crate and the locker. | Expose more of the second tread on a deck-level shot and check access behind the post. |
| S05 | Crate stack | 159,493 | 159,493 | Close | An oak box carries a diagonal brace and light battens behind the low fence. The far case is partially hidden. | Keep the lift path clear of the neighboring stack and locker lid. |
| S06 | Brass chest | 225,480 | 225,480 | Close | A raised knob sits on a dark inset inside the gilt lid. A separate clasp and two gold straps face the low russet case. The body sits partly behind it, as painted. | A future lid hinge should open away from the red case. |
| S07 | Red case | 231,504 | 231,504 | Close | The small warm red box has its own projecting lip and breaks the group of tan stores. | Preserve its separate footprint. Color provides no evidence of explosives. |
| S08 | Machinery bank | 286,480 | 286,480 | Close | Two rows of five cool grey plates have narrow light edges. A gold fitting sits between two dark square sockets. Four small fasteners break up each socket. The foreground bank has cleaner joints than painted. | Keep a service aisle in front of the two sockets when dressing the deck. |
| S09 | Short funnels | 252,433 | 252,432 | Close | Both tall stacks match in length and their caps align in projection. Each has a separate low outlet. The near casing catches the key while the far casing stays in shadow. The rear marker lands on the iron just above a strap. | Keep the plume origins aligned with the individual rims. |
| S10 | Exhaust | 257,413 | 254,405 | Close | Two short translucent plumes drift aft from the open outlets. The upper ends feather into the field. The near jet still has a smoother edge than the painting. | Check common wind direction with the trails when animating. |

### Hull and steering

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S11 | Deck edge | 321,518 | 320,515 | Close | Three recessed oak courses leave the steel top edge visible above the valves. The upper board sits below the two inspection sockets. | Maintain the cap over each step and keep the post feet supported. |
| S12 | Armor course | 301,545 | 301,545 | Close | Warm steel squares show diagonal bands and an upper lit seam. Deep joints remain more regular than painted. | Retain this plate size at distance and keep port sockets proud of the face. |
| S13 | Brass belt | 265,584 | 302,576 | Close | The bright yellow streak climbs to the right across the shaded ochre tile. The secondary highlight is weaker. The curved stern breaks the repetition. | Keep the gold line at a consistent structural layer through width changes. |
| S14 | Inspection ring | 235,563 | 235,563 | Close | A tiny dark center and warm raised rim are distinct on the armor. The outline is square at this scale. | Keep it separate from lit ports and reserve the opening for inspection. |
| S15 | Paired boxes | 366,562 | 349,580 | Close | A compact upper box sits above each steel collar. The near marker is on the first collar. The two warm sockets sit higher than the paired lower fittings. | Keep the sockets in reach of the same service position. |
| S16 | Pipe beneath boxes | 359,581 | 360,586 | Close | Twin salmon copper pipes meet the drops below the belt, with four narrow ferrules and warm square unions. | Keep both drops attached whenever the housing spacing changes. |
| S17 | Lower chine | 286,621 | 290,612 | Close | Under the stern the shoes step back beneath the wood. Nearer the wheel two full rows of iron stay proud above the drum. The steps cast a continuous dark shadow. | Check a tighter cross section against the drum hanger and fin stock before trimming. |
| S18 | Rudder blade | 171,687 | 171,687 | Close | A five-plank timber fin with bronze straps and iron stiles projects below the stern with its forward stock in shadow. | Check rudder travel around the stock before posing a turn. |
| S19 | Angled pod | 295,667 | 295,667 | Close | The ventral booster’s eight-rib jacket narrows to a dark exhaust lip. The nozzle slopes down and aft on its own mount between the fin and drum. | Retain separation from the rudder. A vent and a thrust pod both fit the evidence. |
| S20 | Underbody drum | 389,642 | 394,640 | Close | Three clamps hold the iron drum. The amber end sits aft of the first band. A brass catch stands proud of the dark shoe at (388,642). The recessed enamel and narrow strip continue behind the next clamp. | Check the hanger carries the canister without piercing the side strip. |

### Foredeck

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S21 | Service walkway | 438,484 | 443,500 | Close | Thin iron rails return around the corner above shaded oak. Brass post caps pick up the light. A strip of deck separates the outer step from the brass posts. | Verify crew width against the bed feet before assigning a walkable route. |
| S22 | Copper header | 520,474 | 533,479 | Close | The copper return sits below the mount above the gear teeth. Brass collars join two raised valves to a finer bypass. The two valves are a modeling choice. The painted rear connection is indistinct. | Follow the hidden connections into the machinery before defining a fluid loop. |
| S23 | Forward ports | 653,460 | 652,460 | Close | The four square port insets now sit in a compact group above paired red pipes. The small plug near the bow stands apart. | Preserve the paired spacing when shortening the foredeck. |
| S24 | Bow taper | 695,436 | 700,441 | Close | Eleven brass plates climb the bow. Four short returns carry the stripe around the narrowing wall. The rails converge above a stepped timber prow. The painting softens this corner with glare. | Compare the tip in plan against the two forward pedestals before narrowing it again. |
| S25 | Bow projection | 714,493 | 716,496 | Close | The short iron arm ends in a gold shoe. The gold lower edge sits three pixels below the painted sample. The dark knee tucks under the deeper shoe. | Keep both side brackets clear of the terminal rail and of the cooling echo in projection. |
| S26 | Raised chase gun | 555,400 | 555,401 | Close | A raised oak base carries a single dark hood with two sloping gold straps. The paired tubes nearly overlap. The painting has a brighter platform edge. | Keep the raised station above its neighbor. Both forward rays clear. |
| S27 | Forward battery | 648,398 | 643,391 | Close | The lower hood clears the raised mount in profile. Its pewter tube crosses the railing above sunlit boards. The two smaller stations have steel cheeks and read more distinctly than painted. | All eight centerlines clear in this pose. Test traverse and physical projectile width separately. |
| S28 | Foredeck rail | 732,385 | 724,386 | Close | Two thin spruce courses and small brass caps follow the stepped taper. Both horns remain visible on either side of the handling gap. Their silhouette is darker than painted. | Keep the working end open between the cleats. |

### Propulsion

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S29 | Main gear | 487,532 | 487,532 | Close | The large wheel sits behind the square outrigger flange. The brass rim still catches more light at the left edge. | Retain tooth pitch and check a full engagement cycle before driving the wheel. |
| S30 | Intermediate gears | 564,514 | 564,514 | Close | The smaller wheels share the raised shaft line. The old marker looked through to hull iron. Check the visible teeth at the mesh. | Preserve the 20, 16 and 10 tooth sequence and test phase over time. |
| S31 | Outrigger | 509,542 | 514,536 | Close | Three pale steel ribs run from the large hub over the dark beam. Its vertical face still looks heavier than the painting. | The box locates a right-angle transfer. A cutaway would require internal gearing. |
| S32 | Bearing stack | 518,589 | 518,589 | Close | Dark and grey stepped collars narrow to the aft shaft. The dark blade roots interrupt the last rim. | Keep the shaft separate from the fixed outer rims. |
| S33 | Copper casing | 552,577 | 555,577 | Close | Brown copper surrounds the raised hatch, dark lock and pale rivets. The inset panel on top is an inferred vent. | Preserve the visible gap between each lock and the rotating hub. |
| S34 | Gold-faced saddle | 587,563 | 587,561 | Close | Three gold levels have narrow raised lips, fluted returns and a dark cut face. The square plate surrounds a recessed opening. Wear on the painted crown is more irregular. | Keep the straps on the casing and preserve access to the plug. |
| S35 | Square access plug | 593,582 | 593,582 | Close | The wider dark square sits inside four narrow gold rails. A brass line frames the plate. A small bronze stud marks the key. | Check outward withdrawal with the rotors stopped. |
| S36 | Aft propeller | 465,620 | 465,620 | Close | Four broad dark iron paddles have narrow roots and two setbacks at the tips. The painted sides show finer steps. | The full blade disc clears the gear bank. Verify pitch before assigning thrust. |
| S37 | Forward propeller | 644,547 | 645,544 | Close | Six paddles fit the exposed arc. The casing conceals most of two blades. The upper return still peeks above the bearing. The marker follows the exposed boss because the bearing hides its center. | Maintain the common shaft line and the independent forward disc clearance. |
| S38 | Lower casing shadow | 529,623 | 540,618 | Close | The dark copper rim meets the iron bearing. The painted contact edge merges into copper under the case. | Keep that small reflected edge visible through a camera move. |

### Accelerator

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S39 | Foundation | 399,453 | 399,453 | Close | Dark paving rests on three projecting red steps capped in iron. The darker copper courses sit above a recessed line of iron. The aft corner is still warmer than painted. | Anchor the three feet into the deck while preserving passage along the bed. |
| S40 | Cheek brace | 441,423 | 446,425 | Close | The upper edge of each thick plate runs straight down from the post. A narrow dark rim frames a lighter triangular inset. The red inserts have narrow gold seams. | Check cheek clearance through elevation before rotating the gun. |
| S41 | Trunnion | 475,387 | 476,382 | Close | A dark inset surrounds a square gold head inside nested frames. Its center moved from 454,373 to 476,382. The cap projects farther than in the painting. | Keep the shafts centered at the common local mount height of 7.69. |
| S42 | Vertical instrument | 472,418 | 472,418 | Close | A bronze divider separates two dark channels. Short cyan ticks replace the exposed ladder. Their spacing is more regular than painted. | Keep the scale marks separate after bloom. |
| S43 | Rear face | 320,402 | 313,408 | Close | Three concentric plates with stair-shaped corners step back to a smaller dark boss and square cyan pilot. A lighter middle plate separates the two dark rims. A textured cyan window has a narrow vertical core. The spill follows gun elevation. The visible end face is narrower than painted. | Keep the rear pilot dimmer than the active muzzle. |
| S44 | Breech bands | 357,369 | 351,374 | Close | Two exposed gold bands have narrow treads above dark pads. The cyan rail disappears under each band. | Check the key withdrawal direction against adjacent rings. |
| S45 | Crown plumbing | 404,332 | 404,332 | Close | Four dark clamps with thin brass edges hold paired red returns. Two green inserts flank an amber one. The recesses are squarer and more even than painted. | Preserve the return bends at both ends as the gun elevates. |
| S46 | Guide rail | 433,347 | 433,349 | Close | The upper cyan rail follows the shoulder above the lower interrupted guide. Warm clamps flank the dark pads. | Keep the channel aligned across the receiver joint. |
| S47 | Field collars | 562,336 | 562,336 | Close | The lit gold top turns through a broad diagonal to a vertical panel and a dark lower bevel. These faces narrow in projection. | Maintain the 1.87-block pitch in model space. |
| S48 | Copper windings | 521,344 | 523,344 | Close | Three red raised ribs follow the sloping shoulder and vertical face of each bay. The shaded ribs nearest the flash merge more than in the painting. | Preserve space for the conductor beds through each winding group. |
| S49 | Luminous bus | 547,345 | 547,348 | Close | Two longitudinal cyan rows cross the upper bevels and side panels. Both disappear under successive bands along the barrel. | Check continuity at the final collar when changing run length. |
| S50 | Terminal collar | 697,295 | 700,293 | Close | A dark terminal rim carries a narrow gold lip and a cyan edge immediately before the burst. | Keep the terminal seal concentric with the muzzle flash. |

### Field and salvo

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S51 | Muzzle scatter | 724,288 | 710,298 | Close | White-blue scatter, longer sparks and square flecks cluster at the beam origin. The spray leaves the bow fittings clear. The painted core spreads farther across the terminal. | Retain a legible rim behind the fragments at full exposure. |
| S52 | Beam | 842,248 | 819,260 | Close | A white core crosses the field with a cool halo and fine parallel edges. The endpoint coincides with the distant ship. | Treat outgoing shield permission as an unresolved gameplay rule. |
| S53 | Wave fronts | 864,256 | 871,269 | Close | Pale blue loops with distinct square segments decrease in diameter along the beam. Follow the near loop below the glare. Its right edge is more continuous than painted. | Keep loop normals on the beam axis when changing aim. |
| S54 | Shield rim | 300,186 | 300,186 | Close | The cyan edge grades into warm sky through the near and far cells. Both sides now follow the painted arc within a few pixels at the measured stations. The painted crown shows stronger flecks of blue. | Recompute the radial fit after every change to the fittings. |
| S55 | Cell pattern | 209,256 | 209,256 | Close | Small square steps follow the curved cells. The faint rear pattern shows through the crown. The lattice dims over the deck and leaves the terminal clear. | Preserve the central fade in motion to avoid lines cutting across the receiver. |
| S56 | Impact rings | 721,630 | 721,631 | Close | A blue outer ring and brighter inner loop surround the amber strike. The pink wake curls below a separate ivory round. The painted center blends more softly into the trail. | Keep the four hot contacts on the sphere and avoid duplicating the incoming bodies. |
| S57 | Residual ripple | 807,524 | 807,524 | Close | Two stepped loops surround pale flecks below the hot strike. The painted echo has more irregular gaps. | Use this as a cooling phase, with lower intensity and a separate lifetime. |
| S58 | Incoming round | 899,345 | 899,345 | Close | An ivory jacket and dark octagonal nose now separate from the pale exhaust. A dark seeker sits inside the tapered iron rim. The copper fins and pale side are visible. A 16 × 16 tile breaks up the pale side. The painted wake is broader. | Keep the tail tangent to the curved path and the incoming head outside the shell. |
| S59 | Exhaust and wake | 1042,438 | 1047,438 | Partial | The low amber jet starts white above a cooler wake. Below the beam two short gold tails approach the enemy from the left. Five more tips approach from the lower right. The thinner outbound jackets separate from the smoke. The pink trail clears the adjacent nose center by 12 pixels. The broad amber plume and overlapping gray trails remain denser than painted. | Break up the exhaust spacing by age and vary smoke opacity in a moving shot. |
| S60 | Target impact | 1084,179 | 1084,179 | Close | A white core hits the forward armor. One stepped ring surrounds the white center. The spray breaks through the upper arc in two tall fans. The armored bow overlaps the stepped bridge. The near drive separates from the next bow. Its stepped paddles remain slightly pale and the cap is foreshortened. | Check the target surface at every frame before tying the strike to a moving vessel. |

## Leviathan

Read the [bridge and art-direction study](leviathan-art-direction.md) alongside the component rows.

**Hull.** The painting spans roughly x = 423–1288. The new hull fills x ≈ 421–1294. The voxel core measures 96 × 13 × 10 blocks, a length to beam ratio of 7.38. The previous 81 × 13 × 12 hull filled nearly the same width. Its bridge and gear crowded the gun. The extra stations allow a longer run from the gun to the aft batteries. The closer viewpoint makes the bow look deep even with two fewer layers.

**Leviathan group verdict — partial.** The keel reaches y ≈ 718 against 716. The wheel center moved from about 878 to 941 against 960. The near post crosses x ≈ 1105 against 1105 at mid-height. The bridge rises from a 29-block foundation at X = 27–56 to a seven-block upper room. The outer load overlaps the signal yard but remains distinct from the tower. Raising the crossbeam two blocks and changing the lengths of the falls moves the small load from (983,322) to (933,303) against (930,321). It sits high to preserve the gap above the wheel. The mast moved from behind the near crane leg to the forward roof corner at (1055,294) against (1056,292). The stern still cuts back more abruptly than painted.

[Original painting](../assets/concept/concept-super-cannon.jpg) · [Numbered key](../assets/concept/anatomy/siege-key.jpg) · [Cycles still](../assets/concept/render-blender-super-cannon.png)

**Composition.** The muzzle frame centers project to (338,166), (272,217) and (220,257). The painted openings are near (325,154), (267,224) and (210,276). The far muzzle still sits high. Keep the common trunnion and parallel bores. The outer trolley cover reaches (1022,255) against (1024,263). The outer chains hold the load at (1039,349) against (1036,347).

**Light and distance.** Matte iron and andesite frame the brighter bronze belt. A separate volume carries each cyan trail beyond the yellow flash. The painting has more broken edges in the flame, stronger shafts of sunlight and a darker bank of storm clouds on the left. Three escorts now occupy the gaps above the snowline. The lower cloud shelves have stepped returns. Thin upper slabs, bare slopes and the pale river winding under the keel still need more depth. Check the bank silhouette through the camera before adding trees. The previous forest hid the water.

**Recoil color.** The same procedural surface represents glass and liquid across all three jackets. Transmission fell from 0.27 to 0.11. The shared field still snaps to sixteenths. At 10×, increasing global saturation to 1.015 drove the blue median to zero at L13 and L15. The chosen 0.949 grade recovers the lighter amber. Compare the material sheet's glass samples at L13, L14 and L15 (206/132/68, 203/133/60 and 182/110/22) with the unmasked 8×8 reference patches (211/136/57, 206/128/46 and 178/106/44). The glow decreases across the cradle in ship space. The shaded run now separates from the other two and has less blue than the painting. Use the grouped medians for relative depth and the whole crop for edge color.

**Lamp and haze tests.** The upper pair uses a tinted variant of the bilge pattern and a separate diamond grille. At L46 the exposed pane measures 214/111/62 and the iron measures 64/45/46. The lower L48 glass measures 252/212/185. These are channel medians grouped by the first ship material in the 9×9 neighborhood. Smoke still affects that measurement. An earlier bridge haze pass turned the thin L41 stay almost the color of the sky (214/184/167). Lowering the haze leaves the same 15 iron rays at 74/56/47. Inspect the line itself before accepting a material hit.

### 120-block structural study

#### Numbered review of both 120-block ships

Use [Start L01–L64 inspection](../assets/concept/leviathan-study.html#parts) below the full frames. At each location compare the same frame first, then center the parts to inspect their finishes. Each model has 61 hardware markers. L22, L52 and L64 use the rendered pixels because steam, flames and exhaust are volumes. The viewer pairs the intended use and operational test with the proposed material, confidence and visible cues from the source reports. The numbered results farther down this page still describe the 96-block scene.

For each hardware marker the inspector traces the first ship polygon through a pixel center, then counts how many rays in a 5 × 5 square hit the same object. These rays exclude background geometry and atmospheric effects. They can hit glass or a plate hidden by the flash. The offsets locate a representative surface near the painted feature. They do not measure the difference between object centers or prove a silhouette match.

| Mark | Finding from both studies | Next visual test |
|---|---|---|
| Group L06–L12 | Both shots have two longer stages on each bore. L09 lands one pixel left of the painted point. At L10 the camera first meets the clear sleeve over the ring, seven pixels left. L11 lands on the marked collar. | Follow the highlights around the translucent cover. The spark pattern should be less regular and the top plates still catch too much light. |
| Group L17–L28 | At L26 the collar sample moved from 11 pixels left and 23 up to one right and one up. L24 and L27 hit a spoke and a leg at the painted points. The platform sample at L28 remains 16 right and 18 down. | Compare the entire outline. The plate under the axle still extends too low even with the shaft near its mark. |
| Group L29–L40 | The elevated chain and inner skirt hit the painted points. The sampled load lands one pixel right. | Verify sway and travel. The smaller block still has a different end profile. |
| Group L41 and L60 | Two slender braces converge at the boom tip. The second brace is visible at 1181,379 against 1181,381. | Check how much separation survives behind the bridge haze. |
| Group L42–L56 | The Solis riser overlaps one inset diamond. The middle service boxes lack the painted seams. The aft lamp interrupts the pipe. The exposed keel vent at 845,707 is 27 pixels right and 15 down from the marked recess. | Inspect each lamp separately. Trace the pipe around the bracket and verify the vent from below. |
| Group L57–L64 | The repeater now reads beneath the watch level. The stepped counter remains too dark. Haze crosses the secondary shield. | Compare the stair outline and plate lighting separately before widening any more courses. |

#### Leviathan pending work

Use this list at the start of each pass. Compare the whole painting with each variant, then the assembly, then native and 6× and 10× crops. Keep an item open while a recognizable mismatch remains.

| Order | Area | What to test before closing |
|---|---|---|
| 1 | Sight glass and honey, L13–16 | Find a narrow glossy exterior highlight distinct from the amber under it. Check all three rows for opaque orange, blown disks, dark bands and apparent changes in barrel width. |
| 1b | Electrical accelerator, L09–12 | Both scenes now have **two longer sections per barrel**. Keep the straight steel jacket uniform and allow the collar to stand proud as in item 1d. Match the paired cyan bands, depth of winding and broad collars. At 10× check the fine flecks beneath the new clear sleeves. Reduce the cyan clumps and test their decay in motion. |
| 1c | Barrel steel, L04–08 | Compare the supplied plate crop at 10× with all three jacket faces. Match the dark warm steel, subtle mottling, narrow recessed seams, restrained corner fasteners and fine edge light. Test under neutral light and muzzle flash before accepting the texture. |
| 1d | Perspective and section thickness, L04–16 | Fit receding jacket edges and transverse stations before comparing thickness. Measure the steel wall, lower plate step and honey cross section in perspective. The leading gold collar projects outward beyond thinner neighboring parts. Test a proud stepped rim and a narrower glass sleeve with distinct side and underside facets. Keep a straight common bore and even jacket run. Individual width checks now cover each profile. At each gun’s own depth, trace the convex lip against both thinner neighbors. Compare the visible side and underside of the honey separately. Check the outer steel wall against the recess at the mouth, then follow the longitudinal seam back to the lip. A narrower projected face alone cannot establish wall thickness. |
| 2 | Discharge, L01–08 | **Pass 43 landed** (both Solis & 120): turbulent 3D breakup on both Emission & Density across `Ignition`/`Propellant`, collapsed radial `Flare tongue` spikes into churning forward plasma, replaced floating `Residual charge` seam blobs & oversized `Blowback`/`Hot fleck`/`Lower spray` tracer shards with dedicated soft backlit ember smoke (`Top seam ember smoke` / `Vent ember smoke`) + fine pinpoint embers, added recessed warm inter-barrel firelight, and brightened cool-silver translucent Mach pressure arcs (`Pressure`/`Pressure fringe`). Keep open for motion/timing checks before trailer use. |
| 3 | Light and atmosphere | **Pass 43 landed** (both Solis & 120): upgraded all flat matte ship metals (`Metallic=0.0, Roughness=0.86`) to the Pass 5 Satin-Metallic PBR direction (`Blued jacket plate` `0.24/0.56`, `Gantry brass` `0.36/0.44`, `Cast/Patinated bronze` `0.30–0.32/0.48–0.50` with subtle bump), calibrated stern `Coal` smoke to warm backlit charcoal-umber (`0.35/0.32/0.31`, density `0.30`), lifted `Blowback mist` so Barrel 3 plates/arcs stay clear, and warmed golden sunset rim lights. Keep open for sunset shaft/haze pass alongside bridge & hull rebuilds. |
| 4 | Turret and receiver, L17–28 | The exposed thin diagonal under the glass has been removed. Recheck the new bed in profile. Study the **entire turret** again. Build the deep framed sockets, recessed machinery, massive inclined bed plates directly beneath each housing, gear, axle, foot and steam as one assembly. Preserve the straight barrel envelope and test clearances through elevation. |
| 5 | Hull proportions and keel, L42–56 | Reconstruct a horizon range from independent parallel families. Compare longer, deeper and wider hulls with camera changes held separately. Test a narrowing V with a distinct center ridge against a flat bottom and a seam. Trace course terminations, occlusion, light breaks and cast shadows. Show transverse sections, underside and locked-camera silhouettes before choosing dimensions. |
| 6 | Bridge and stern, L57–64 | Establish a larger stepped Minecraft silhouette behind the two falls. Read stacked lookout decks, window bands, projecting bridge yard and mast before layering industrial steam pipes, bronze ribs and Gothic arches. Recheck the taper, aft battery and far skyline at the new hull scale. |
| 7 | Crane and ready rack, L29–41 | Trace both chains and trolley housings through the air gaps. Review the twin boom braces, truss underside and shoe ribbing. Check travel against the rebuilt turret, bridge, landing cradle and ammunition rack. |
| 8 | Whole frame | Revisit bow rails, hull lamps, pipe runs, clouds, distant craft, water, terrain and foliage. Compare the full two-stage ship and Solis separately against the painting after each change. |

#### Two-stage barrel study

[Compare the whole frames](../assets/concept/leviathan-study.html) before the [neutral-light battery](../assets/concept/leviathan-study.html#width). The neutral view uses the Solis geometry and shot camera with the environment, flash and smoke removed. Neutral panels light the steel. The emissive fittings remain powered. Earlier measurements below refer to their named passes.

**Interpretation.** At full frame the long steel run dominates. In the enlarged painting the end collar rises above the steel, the cyan tracks sit in two darker recesses and the amber begins at a smaller section. At 10× the stepped lower plate and the narrow side seam are separate. The art leaves the precise wall thickness uncertain. Compare the four plates and projected stations in the width check below.

**Operation.** One placed jacket module carries its four plates and corner fasteners. The bronze collars seat the sealed winding covers. Two successive coils add energy to the passing physical round. Each cyan pair belongs to one coil. Small luminous flecks beneath the protective cover indicate the active state. They are static accents in this shot. A later animation should tie their brightness to the pulse, then fade them before the housing opens. The honey damper has its own glass and piston seals behind the last collar.

**Material test.** The first neutral test buried the steel in shadow. A brighter inspection setup shows the separate ledges, narrow seams and pin heads. Blued steel combines a pixel-snapped mottled finish with the packed iron texture. The midrange plate color came closer to the painting under fire, but the small upper patch is now too bright. The outer glass shows a highlight independent of the glowing liquid. The middle row still has a deep shadow below the winding and the near sleeve is too regular at 10×.

| Mean sRGB on the 1344 × 756 grid | Art | Solis at d6abbee | Structural | Solis |
|---|---|---|---|---|
| Steel 125 × 60 at 386,168 | 78/59/53 | 69/54/42 | 81/60/46 | 80/59/46 |
| Upper patch 51 × 14 at 439,193 | 61/46/44 | 73/59/54 | 90/68/60 | 90/68/60 |
| Middle steel 58 × 16 at 335,224 | 153/105/80 | 157/115/81 | 172/115/80 | 172/115/79 |
| Near cyan 56 × 31 at 679,292 | 103/114/108 | 99/116/111 | 104/122/122 | 104/122/121 |
| Near amber 33 × 14 at 803,339 | 212/136/49 | 181/116/55 | 207/131/64 | 207/130/63 |
| Middle amber 36 × 14 at 725,366 | 204/126/46 | 191/119/50 | 194/119/48 | 195/119/48 |
| Far amber 40 × 12 at 656,393 | 195/122/57 | 182/113/49 | 188/114/47 | 189/115/47 |

#### Glass, pressure and lifting gear

Start with the [full comparison](../assets/concept/leviathan-study.html). Use L13 through L16 for the three depths of amber, L01 through L08 against the sky, and L29 through L41 for the lifting equipment. This pass follows the [pending list](#leviathan-pending-work). The later tables preserve earlier experiments.

**Glass.** The earlier shader mapped Fresnel to a glossy mix of 0.002–0.023 with roughness 0.32. Light passed through, but the cover barely reflected. The [Blender Glass BSDF manual](https://docs.blender.org/manual/en/5.0/render/shader_nodes/shader/glass.html) explains the effect of roughness on reflection and refraction and the option of transparent shadow rays. I used a glass lobe on the existing closed pane, IOR 1.46 and roughness 0.048. The camera mix allows 18% clear transmission and shadow rays bypass the glass shading. These settings are artistic choices. Amber remains a textured core. Its color does not model the optical absorption of honey.

The first test exposed a broad white reflection on the near and middle panes. [Blender’s area light guide](https://docs.blender.org/manual/en/5.0/render/lights/light_object.html) relates highlight spread to emitter size. Broad fill lights now have selective glossy visibility. Two long, narrow reflectors per row provide a different source for the gloss. The reflectors are stationary studio objects visible to glossy rays only. Check where the highlights slide during elevation or a camera move.

**Air and gas.** [NASA’s schlieren overview](https://www.nasa.gov/aeronautics/aeronautics-stem/bga/schlieren-systems/) explains how density gradients bend light. The [muzzle flow comparison](https://www.research-collection.ethz.ch/server/api/core/bitstreams/0a663f69-d5f3-454d-92dd-57c058e603ae/content) distinguishes the leading disturbance and subsequent gas expansion. The painted white loops are a stylization. The still suggests a departing shell, bright residual gas at the lip, cooler gas streaming across the steel and a pressure front crossing the view. It cannot determine timings or shell speed.

Passing camera rays through refractive ring surfaces produced white patches over the jackets. The replacement uses camera-space normals and turbulent weights from the pressure meshes in the Air gradient pass. A blurred vector field displaces the rendered image before glare. With the flames hidden, the isolated pass traced the projected arcs across the three barrels. Faint broken emission helps the edges read. Ignition, propellant, residual gas and the fading wake remain separate volumes. [Principled Volume](https://docs.blender.org/manual/en/5.0/render/shader_nodes/shader/volume_principled.html) supports independent scattering and emission. The image is an authored firing instant. No fluid simulation, measured shock strength or timing validation is implied.

**Handling.** The inner weight reads as a short service block, the outer as a long captive load. The painting leaves their contents uncertain. Each trolley straddles the paired rails. A winch takes up the two falls together. The spreader keeps the sling eyes apart. Release the transit locks before lowering, confirm support at the destination before unloading, and stop if the falls lose synchronization. This is an operating proposal for gameplay.

The inner falls now have eight intervals each. The service block moved down 1.15 local blocks and projects at 932,320 against 930,321 in the painting. The outer falls retain 24 intervals each. The upper chain stops partway along the truss. The new underside braces are interrupted at the trolley stations. Each fall is checked separately between its spreader and gearbox in the firing pose. A disconnected fall can otherwise hide behind the rigid links in a combined bounds check. Check the trolley path under the braces and the swing envelope before animation.

**Fixed-frame light check.** The world now has a broad brighter region behind the crane. A cool area light below the bow approximates the valley return. The earlier Solis render at d7ee749 and both new frames use the same 1344 × 756 measurement grid. Values are mean 8-bit sRGB. Each rectangle starts at its upper left.

| Patch | Art | Earlier Solis | Two stages | Solis |
|---|---|---|---|---|
| Sky 108 × 48 at 904,130 | 155/133/132 | 110/94/100 | 154/134/129 | 154/134/129 |
| Bridge 56 × 50 at 1043,338 | 128/94/71 | 142/102/74 | 148/109/82 | 143/105/77 |
| Forward keel 58 × 40 at 715,624 | 30/29/30 | 19/16/15 | 20/20/23 | 20/20/23 |
| Lower hull 86 × 49 at 825,592 | 30/27/27 | 33/31/30 | 33/31/31 | 33/31/31 |
| Near glass 33 × 14 at 803,339 | 212/136/49 | 214/138/67 | 181/116/55 | 181/116/55 |
| Middle glass 36 × 14 at 725,366 | 204/126/46 | 221/134/50 | 191/119/50 | 191/119/50 |
| Far glass 40 × 12 at 656,393 | 195/122/57 | 206/127/49 | 182/113/49 | 182/113/49 |
| Flash 72 × 56 at 233,102 | 253/245/218 | 254/236/205 | 254/238/207 | 254/239/210 |

The sky approaches the target. The bridge stays bright and the keel stays too dark. At 10× the cover finally shows a distinct reflection, but the amber is darker than the painting and the lower joints look too regular. The moving air still reads as smooth loops in places. Gas along the upper jacket breaks into blurry islands. Preserve the highlight separately while testing the thinner geometry in item 1d.

#### Valley, shadows and discharge

Open the [full frames](../assets/concept/leviathan-study.html) first. At 3× compare the gap between the ridges under the bow. At 6× trace the bridge signal lamps against the lookout rail. At 10× compare snow thickness, the dark iron recesses and the pressure fronts where they cross the glowing edges of the barrels.

| Observation | Interpretation and change | Remaining difference |
|---|---|---|
| The painted valley has a dark tree line between staggered snow caps and a small open stretch of water. | The earlier ridge blocked the bend and a planting exclusion left the nearest slopes bare. The new river curves into the gap. Separate meshes carry the ground, 2,165 trees and 1,481 quarter-height snow slabs. The trunk and leaf blocks use the existing packed nearest-neighbor pixel tiles. | The bend appears narrower, snow repeats more evenly and haze obscures the foreground leaves. The tiny mark on the cloud is unresolved. |
| The lower side has very little color in its deepest shadow. Small armored corners still catch light. | Reduced fill from below and cooled the iron and andesite. Retained warm pools around the lamps. Measure a lit face and a recess after every lighting change. | The corners below the stern still fall into deeper shadow than the corresponding steps in the painting. |
| A narrow red hood sits outside the lookout with warm points beneath it. | The proposed signal repeater stands on two arms outside the lower rail. The watch would operate the three indicators from the bridge. The hood shades the lamps and keeps the cluster distinct from the windows. | The proposed lights are more regular. The painting gives no lamp code. |
| Pale rings pass over the barrels while bright ejecta streak backward along the plates. | The hot muzzle cloud, cooler expanding fronts and fading axial wakes are separate effects. Smooth each torus along its actual 40 sections with 12 vertices around each tube. Uneven thickness and steam soften the leading arcs. The cyan streak marks the fictional discharge path. | The fronts still form more complete loops than the painted wisps. The flash cores merge more than in the reference and the lower spray remains granular. |

**Discharge lighting, L01–L08.** At full frame the near gun should frame the brighter middle one. At 3× the light catches the middle jacket along the gap between barrels. At 6× follow the seam through the pressure front. At 10× the paired marks follow the corners of each plate. The scattered bright marks cross those rows. We interpreted the pairs as flush iron pins and the scattered marks as airborne sparks. The saved studies now use peened iron on the fasteners and blackened gun steel on the near face. The fictional gas expands out of each muzzle and trails back over the outside of the jacket. Separate lights approximate its reflection. These changes preserve the opening and the four stepped plates.

The first lighting test left the upper face too dark and the rear guns behind two bright clouds. A second local reflection lifts the near face. Thinner haze lets the vertical ribs show behind the crane. The larger jacket sample still runs dark even though the smaller upper plate sample runs bright. The gas breaks into dashes above the barrel and the flash hides more of the muzzle than in the painting. The bridge is also brighter and the aft silhouette remains squarer. Check all three areas before increasing global exposure.

Mean sRGB values below use rectangular samples on the 1344 × 756 grid after resizing the entire image. Coordinates denote the upper left. These are local comparisons of the final lighting and materials together. Different geometry inside a box can change the average.

| Region | Origin and size | Concept | Solis before discharge pass | Solis after discharge pass |
|---|---|---|---|---|
| Lower hull | 825,592 · 86 × 49 | 30 / 27 / 27 | 30 / 28 / 28 | 31 / 28 / 28 |
| Pilot gallery | 1025,386 · 67 × 61 | 128 / 90 / 68 | 129 / 87 / 56 | 140 / 99 / 71 |
| Barrel jacket | 386,168 · 125 × 60 | 78 / 59 / 53 | 80 / 67 / 57 | 67 / 52 / 43 |
| Upper plate | 439,193 · 51 × 14 | 61 / 46 / 44 | 90 / 80 / 73 | 72 / 58 / 55 |
| Middle plate | 335,224 · 58 × 16 | 153 / 105 / 80 | 90 / 77 / 64 | 157 / 115 / 82 |
| Ridge | 230,676 · 155 × 58 | 91 / 77 / 71 | 97 / 69 / 51 | 97 / 69 / 51 |

#### Accelerator collars and honey dampers

Start with the [full frames](../assets/concept/leviathan-study.html), then inspect L09–L16. Each barrel has two powered sections between three raised collars. Both variants now share the same mechanical dimensions. Keep the same frame for that comparison. Center the parts only when judging the surface finish.

**At 3×** the dark jackets separate the paired cyan bands from the amber chambers. The proposed electrical system would pulse successive stages as a shell travels toward the muzzle. The paired strips show charge on one stage. Recessing the short connections keeps them from crossing those strips. At 6× follow the terminals across the flats and the smaller contacts around each shoulder. At 10× check the angles. Two coplanar facets used to give one straight cut across the corner. The windings now turn twice between square flats. The rings are still smoother and more evenly lit than painted.

**Mounting.** Each brass casting has four recessed clamp seats. An earlier width check measured the shells alone and missed protruding clamps and rails. The inspector measures separate limits for the jacket, coil hardware, clear cover and damper rails. It also checks all four clamp centers at each collar and three side terminals on each side of each jacket. This does not measure the width of the entire breech, the heads of the barrel pins or mechanical travel.

**At 10× on the amber section** a bright long edge continues over short, irregular pools. The model separates seven glass shells, seven honey cores and six gold joints per barrel. The changing highlights come from a transparent outer layer, a lighter edge around each pool and finer mottling in ship coordinates. The lower faces receive less light. In the proposed recoil cycle a piston would force honey through a restricted return and the crew would inspect the fill through the panes before resetting the gun. No fluid flow or piston movement was simulated here.

**Earlier three-stage Solis trial.** Mean sRGB on the 1344 × 756 grid shows a closer cyan pair and far chamber. The middle row became brighter than painted. The band over the lower collars is still too blue where the extra stage changes the silhouette. The glass has more even seams, and the far row needs more atmospheric separation.

| Region | Origin and size | Concept | Solis before | Solis after |
|---|---|---|---|---|
| Near cyan pair | 679,292 · 56 × 31 | 103 / 114 / 108 | 99 / 96 / 84 | 97 / 115 / 110 |
| Lower collars | 680,340 · 47 × 27 | 133 / 101 / 68 | 83 / 86 / 73 | 94 / 111 / 101 |
| Near glass | 803,339 · 33 × 14 | 212 / 136 / 49 | 199 / 126 / 59 | 208 / 133 / 57 |
| Middle glass | 725,366 · 36 × 14 | 204 / 126 / 46 | 203 / 125 / 46 | 219 / 132 / 46 |
| Far glass | 656,393 · 40 × 12 | 195 / 122 / 57 | 162 / 93 / 14 | 205 / 126 / 48 |

In that trial the L11 sample lay on a broader area of the same collar at (749, 328). L43 moved off the junction with the corner return to (561, 455) on the same rail. The earlier guardrail patch split between the two pieces. The new one hits the rail on 23 of 25 rays in both studies.

#### Aft battery and counter

Start with the [full-frame study](../assets/concept/leviathan-study.html). Switch between the two 120-block ships and keep the same frame alignment while judging the overhang. L61–L63 below describe the earlier 96-block ship.

| Scale | Evidence in the painting | Reconstruction and proposed operation |
|---|---|---|
| Full frame | The stern lifts out of the dark belly in two stages. The silhouette carries weight well beyond the last gun. | Both hulls lose depth before they lose the last broad deck courses. Full blocks carry the load. Shorter strakes and shoes wrap the outer corner. Inspect stations 70, 89, 103 and 113 for the transition to the counter. |
| 3× | An upper gun breaks the skyline beside the bridge. A second, lower group projects over a pitched face. The regular third tier in the earlier study extended the staircase too far aft. | Two levels of enclosed side mounts leave the center for the uptakes. Each shield covers a pair of tubes on a common bearing above a deck plinth. The pairs and mirrored far bank are design inferences. Crews would feed local ready rounds from below, aim outward and return to a loading angle. The still fixes elevation and train. Magazine access, recoil space and safe arcs need separate motion tests. |
| 6× | A red vertical fitting interrupts the dark side. Short highlights follow the curve above the step in the keel. | A copper service pipe with accessible unions marks the end of the plated belt. The lower return turns back into the hull. These are proposed cooling connections. The image cannot establish fluid type or flow direction. |
| 10× | A dark framed opening contains one pale upright mark beside a short horizontal projection. The light edge beneath it is thicker than a rail. | Model the frame and sill in partial blocks. Recess a pilot lamp in the service opening so the jamb casts a shadow. Bracket a short inspection walk against the outer plating for access to the strakes. A figure or reflected sky could also explain the pale mark. The walk has no demonstrated crew route yet. |

**Why the gun looked short.** The original model put the muzzle tips close to the painted marks, but at L61 the first visible surface was the raised side plating. Lowering it exposed a bridge brace on Solis. The revised Solis gallery keeps three pointed bays over a shorter run. Both studies carry the upper mounts farther forward and inboard. Their tubes extend beyond the gallery. The lower pair has a pitched end plate beside its sloping side shield. At (1197, 475) the camera now sees that face on both ships, with 23 of the surrounding 25 rays landing on the same panel. The upper tubes still overlap each other. The lower shield reads as two different planes where the painted highlight is almost continuous.

**Counter and hatch.** Follow the line from the low gun through the copper downpipe to the hatch. The thinner recessed light at (1245, 527) sits next to a dark mullion above a projecting sill. The bracketed ledge starts beside the frame. The L62 sample on the ledge is still 13 pixels right of the painted mark. The ten short outer plates now end in rising shoes, with ties spanning the gap back to the narrower hull. The original 120 structural sections stay fixed. At x = 1270 a ray hits a shoe at y = 560 and clears the ship at y = 565. The painted edge uses finer steps. These rays test the view in the saved pose. They cannot establish crew access or a safe moving gun arc.

The Solis samples below use the same mean sRGB method as the discharge study. The extra fill under the overhang brings back the corner. The hatch still looks brighter and more regular than the pale mark in the painting. The discharge table above records the earlier pass. After the stern lighting change its lower hull and middle plate samples are 31 / 29 / 28 and 156 / 115 / 82.

| Region | Origin and size | Concept | Before stern pass | After stern pass |
|---|---|---|---|---|
| Lower turret | 1189,457 · 32 × 17 | 120 / 91 / 75 | 82 / 68 / 59 | 99 / 83 / 73 |
| Framed opening | 1226,513 · 39 × 26 | 91 / 69 / 58 | 94 / 75 / 59 | 95 / 80 / 68 |
| Under the ledge | 1257,539 · 27 × 19 | 104 / 77 / 57 | 26 / 19 / 13 | 107 / 85 / 68 |

#### Following the loads through the ship

In both 120-block studies the receiver sits ahead of the wheel. The original bore datum stays at ship-local X 2, Z 8.3. The new saddle pivots at X 3.68, Z 7.42 beneath the bore line. This offset is an inference from the side view. The tilted battery, three square jackets and three pairs of braces under the receivers sit above the fixed platform. An offset drive would also load the elevation lock during recoil. In play, check lock engagement before discharge and hold elevation until the carriage returns to battery.

**Earlier bearing lighting check at d7ee749 on the 1344 × 756 grid.** Each mean uses 8-bit sRGB. The before column is Solis at 1022694. L26 locates the lower edge of the collar. Its center still projects around 1015,403. At 10× the iron face is cooler than the painting and the near receiver still exposes too much bright honey. At 6× the thinner plume no longer covers the entire diagonal bed. The dark platform and the gap under the far glass still need attention.

| Patch at x,y | Art | Before | Two stages | Solis |
|---|---|---|---|---|
| Bearing shadow 45 × 25 at 955,391 | 62/43/37 | 93/68/53 | 46/44/42 | 47/45/43 |
| Lit receiver edge 30 × 29 at 867,354 | 102/67/40 | 202/125/43 | 209/132/56 | 216/137/60 |
| Vent 40 × 22 at 772,433 | 75/54/45 | 78/63/56 | 81/50/29 | 83/53/32 |
| Hull control 86 × 49 at 825,592 | 30/27/27 | 31/29/28 | 33/31/30 | 33/31/30 |

At full size the reference reads as one heavy machine from the amber sleeves down to the side belt. At 3× the brightest gap in the earlier study was open sky between the inclined legs. At 10× the painting has a dark vertical plate there, a narrow edge catching light and a succession of ledges across the foot.

| Assembly | Interpretation and build | Review limit |
|---|---|---|
| Glass to breech | A four-sided bronze surround seats the damper at the moving receiver. Shallow side plates clear the reduction gear. The upper and lower lips stand proud to give a shadow around the glass. Treat this as a fitted part of the receiver, outside the straight barrel run. | The first deep side plates crossed several teeth. Lowering the axle also caught a tooth on a foot band. Both wheels now have a 4% smaller radius and narrower hubs. The revised mesh check tests the surfaces of both gears against the new guards in the saved firing pose. A full elevation sweep still needs testing. |
| Elevation bearing | The wheel turns the battery about its transverse axle. Two inclined legs spread the force onto the projecting platform. A stepped iron web and a split central post stiffen each support. Shoes and struts carry the reaction into the side structure. | Alternate full plates and shorter ledges across the web. At 6× the dark mass should read through steam while the teeth remain distinct above it. Static members do not prove a working drive or a structural rating. |
| Command tower | Three bracketed lookout levels put the watch above the working deck. Narrow rails and dark undersides separate the floors. The existing signal yard stays with the tower, behind the hoist. | Check the two hoist loads against the rail silhouette. The human refit keeps its pointed arches. The source is too small to establish the glazing pattern. |
| Forward shoulder | Half courses soften the largest drops below the blunt deck lip. The two diamond lights share an armored seat below the short pipe. Both would be serviced from inside the hull. | These slabs are outer plating and remain outside the structural station count. The light placement is a visual cue. No source establishes a navigation code. |

**Earlier bearing review at f8cef8d.** At 3× the bearing was solid below the axle. At 6× the lamp pair was about ten reference pixels to the right with less spill on the adjacent blocks. At 10× the refit had brighter, more regular panes and a weaker red signal hood than the painting. The purple lower hull, thin steam and bare distant ridges prompted the valley and lighting pass above.

#### Hull and main battery

Open the [study and interactive cross-sections](../assets/concept/leviathan-study.html) or [editable scene](../../studio/studies/Leviathan-120.blend). The numbered results remain tied to the 96-block baseline. The new study uses a 120 × 17 × 13 structural grid. It scales the machinery and camera distance together to hold the composition. A camera match alone cannot establish in-world size. The keel reaches its full depth under the forward machinery, narrows to five blocks and rises toward the stern. The section viewer measures the hull mesh without the outer ribs and accessories.

**Caliber and recoil.** In the enlarged reference, the muzzle has a thick return around a recessed opening. The honey housing shows an upright wall, a broad diagonal and a narrower underside. A square box lost the diagonal in the test render. Rotating a square 45 degrees lost the wall. The study keeps four flat faces and cuts back each corner. The dry opening is 1.50 blocks square. Both studies keep the steel jacket 2.775 blocks across. The collar spans 3.35, the energized ring 2.70, the induction cover 2.89 and the sight glass 2.60. These are proposed dimensions. The three bores share one transverse trunnion with centers 6.4375 blocks apart. Each jacket can be placed as a manufactured segment with its own trim.

**Reading the firing study.** The full image comes first. Keep both crops at the same frame coordinates to check aim and foreshortening. Switch to centered views to compare the stepped lips, chamber values and bronze edges at 10×. The following coordinates use the 1344 × 756 reference grid. The art points are visual estimates. The render points project each muzzle frame and the fourth glass section in the saved study.

| Part | Concept center | Study center | Offset in pixels |
|---|---|---|---|
| Near muzzle | 325,154 | 326,158 | 1 right, 4 down |
| Middle muzzle | 267,224 | 264,216 | 3 left, 8 up |
| Far muzzle | 210,276 | 217,261 | 7 right, 15 up |
| Near damper | 814,342 | 828,361 | 14 right, 19 down |
| Middle damper | 750,373 | 742,382 | 8 left, 9 down |
| Far damper | 663,392 | 671,399 | 8 right, 7 down |

**Camera test.** The first camera, saved as `Siege`, gave 91 pixels of vertical muzzle separation. The art suggests 122. Fitting just the six gun points reached 121 but displaced a ship landmark by nearly 70 pixels. A 106-pixel trial put a reduction gear tooth across the sightline to the smaller load.

The active `Battery and hoists` camera gives 103 pixels of spread. Across the six gun points, root mean square distance fell from 16.8 to 13.9 pixels. The greatest shift among eight projected hull extremes and six machinery landmarks was 3.1 pixels. Two sightlines to each load remain clear. The shared trunnion and muzzle station stay fixed. Check the far lip against the flash before assuming its painted center is exact.

Each damper has seven glazed sections and six gold joints with four longitudinal rails. The glass indicates hydraulic fill. The bands retain the adjoining sections. A bronze lip on each side of a cyan strip separates the emitter from the surrounding jacket. The pressure fronts, sparks and drifting steam describe a single instant. Their positions are authored for the firing pose.

**Bridge and handling.** The wide signal yard crosses behind the crane chains. Its paired chords and knees attach to the upper lookout. The open center bay beneath the pilothouse preserves the deck sightline between recessed watch windows. Check the [loading cycle and missing handoff](ship-operations.md#leviathan) before animating either hoist. Run `just ship-inspect --scene super-cannon` to check both packed scenes, including the new hull stations, cut corners and nine dry passage rays per bore. A full motion or loading test is still open.

### Solis-Ferrum refit

The human study is an art proposal. In the current working design, Karaz-Grom leads the Leviathan class and supplies the honey damper tradition. Solis-Ferrum fields cathedral battleships and the Ferrum-Sanctum manufactorums build railguns. The refit combines that human electrical engineering with a heavy naval gun. It leaves the named Karaz-Grom flagship in the balance data unchanged.

| Reference | Implication for the shot |
|---|---|
| `vision.md` on caliber, cooling and empire specialties | An 800 mm-plus class has very long barrels, massive recoil and a costly support structure. Reserve space around the 3.35-block collars for access. |
| `empires-politics-and-trade.md` on the High Admiralty and Ordo Manufactorum | Repeating pointed hoods, warm vertical watch windows, iron buttresses, spires and copper services distinguish the human superstructure. Keep the projecting bridge yard separate from the lifting gear. |
| `ships.toml` in the working balance data | The human missile-rail cruiser and the Karaz-Grom Leviathan are separate archetypes. A human Leviathan refit is an extrapolation. |

**Accelerator.** The blue bands encircle a straight passage. The painting alone cannot tell us whether they cool, charge or accelerate. This version interprets each pair as a powered coil stage. Both ships space their three collars 4.3125 blocks apart. The two stages span 8.625 blocks from the first collar center to the last. The earlier pitch was 3.2 blocks. Fourteen plain segments fill the remaining distance so the three muzzles, support, receiver and shell path stay put. The stages accelerate a physical round. The faint trail is a visual cue for the departing projectile. No continuous beam connects gun and target.

**Mount and bridge.** A heavy casting and dark wheel carry the gun visually. Copper pipe runs turn up at the service valves below the mount. Narrow bronze straps follow the sloping bearing braces. The pilot house repeats the shape on a taller scale with buttressed walls, tiny warm lights and stepped signal spires. Keep the contrast between large slabs and small fittings. At full frame the gun should command attention before the spires.

**Firing pose.** Each bore has its own compact pressure front in addition to the broad overlapping waves. Fire spreads around the opening while the cool projectile wake continues ahead. Vapor breaks up the wake and a narrow stream of hot particles sweeps back beneath the far jacket. The paint suggests a supersonic event. A still cannot establish shell velocity or the timing of the report. The smoke, sparks and pressure fronts are authored effects. They need separate moving sources for trailer animation.

**Review status.** In the [human refit](../assets/concept/leviathan-solis.png) the pressure arcs remain more evenly spaced than the painted wisps. The copper teeth read redder and the blue wakes hold their color farther from the gun. At 10× check the lower spray and warm reflections against the same frame in the [two-study viewer](../assets/concept/leviathan-study.html#parts). The [editable refit](../../studio/studies/Leviathan-Solis.blend) uses the same camera. Render the packed scene directly. The numbered 96-block generator remains separate.

### Reading the triple discharge

Open the [full comparison and crop viewer](../assets/concept/leviathan-study.html#parts). The supplied close-up is a 343 × 331 cut from the original beginning at (134,60). Positions below are local to that cut. The upper right mouth is nearest. Trace each dark lower edge back toward the three separate cyan collar sets before counting barrels. In the full painting three pale blue streaks continue left. Their color and spacing are much easier to see outside this crop.

**Barrel section.** Compare the [four isolated Blender tests](../assets/concept/leviathan-study.html#profiles). At the lower near corner, follow the outer wall to the narrow ledge, then the vertical return, then the underside. The two changes of direction make a small inward corner. A convex hexagon or octagon fills that corner in. The earlier interpretation mistook a foreshortened ledge for a bevel.

The proposed four-plate box section has a shallow cruciform exterior. Two upright cheeks project past narrower top and bottom plates. The long jacket and muzzle frame each measure 2.775 × 2.775 blocks. A 1.625-block cap leaves a 0.575-block ledge at each side. Each plate is 0.6375 blocks thick. Both enclose the proposed 1.5-block square liner. The player fits a jacket module with all four plates, straps and studs. The hidden faces mirror the visible ones. The faceted honey sleeve remains a separate component.

**Width check.** In the [isolated refit](../assets/concept/leviathan-study.html#width), measure the vertex span perpendicular to the projected near bore axis on a 1344 × 756 grid. The last steel module spans 71.1 pixels. The first collar jumps to 82.1, then the clear cover narrows to 69.8. The next collar spans 77.0, the next cover 65.5, the last collar 72.4 and the first damper pane 55.6. The three collars share a physical diameter across the flats. Their projected widths diminish with distance. The local increases at the collars need a change in profile. The dimensions are a reconstruction from a single painting. Hidden surfaces and the inside of the muzzle are inferred.

**What is solid at 6× and 10×**

| Landmark | Painted evidence | Proposed construction and purpose |
|---|---|---|
| Near face, around (190,94) | The forward rim has a bright outer edge, a darker setback and another warm edge inside it. Dark triangular gaps remain above and below the white core. The lower toe projects left. | Fit four square-edged plates around an inset replaceable liner. Preserve the bottom return. Keep the innermost opening clear. The fire hides the exact bore profile. |
| Upper side, (210–315,72–145) | A narrow strip follows the top. Broad, nearly square dark plates repeat below it. Vertical breaks and small corner dots continue under the translucent wave. | A single manufactured jacket segment carries a top strap, recessed plate and corner studs. Expose a removable service face. Check the studs with the flash off. |
| Lower side, (190–270,108–171) | The main plate ends in a hard diagonal in screen space. Below it is a thinner second course with its own vertical breaks, followed by a much darker flat underside. | Expose the upright edge of the lower cap below the projecting side plate. Test the effect of staggered seams separately. Preserve one continuous axial ledge. Perspective makes the level courses slope in the picture. A four-sided diamond would lose the large flat side. |
| Middle exit, (134,164) | A warm rectangular cheek and a dark lower rim remain between the two nearer flares. A long copper-colored edge runs along the second jacket. | Use the same iron jacket on each bore. Light the middle one from the adjacent flash and keep a shadow underneath. Check the color with a single flash enabled before assigning copper. |
| Far exit, (76,216) | A small dark corner and long underside survive beneath a cloud of flame. A hot streak runs along its lower edge near (265,278). | Give the third bore a separate exit, discharge and return path. The streak follows a surface and disperses into flecks. Treat it as a grazing effect, with no fourth bore. |

**What the effects communicate**

| Layer | Evidence and interpretation | Shot test |
|---|---|---|
| Three pale cyan tracks | Narrow blue-white trails persist well beyond the yellow flash. They carry the eye in the firing direction. A tracer or energized projectile wake is plausible. The painting cannot identify a projectile or its speed. | Extend each track backward to its own opening. A single-bore test should leave only one track. Keep the tracks cooler and straighter than the fire. |
| White cores and amber fringes | White burns out the center of each lip. Yellow-orange lobes spread sideways and overlap into a ragged mass. This suggests a short burst of luminous gas leaving the muzzle. | Anchor the brightest patch just outside the lip. Allow the outer flames to meet while leaving the stepped lower corners visible. Bloom alone cannot produce the silhouettes. |
| Pale ellipses | Several partial arcs cross the sky, plate faces and smoke. At the lower left near (83,270), the edge separates into uneven filaments. Parts disappear against the fire. | Use thin translucent shells around the discharge axes with a soft, irregular outer skirt. The arcs suggest a compression front made visible by changing air density or condensation. Their number and overlap do not prove one closed ring per barrel. |
| Sparks and rearward spill | The painting has small, dim, sparse flecks beyond the flash. A brighter narrow spray trails right under the far tube. The supplied render scatters large yellow dashes over the foreground plates. | Separate outward powder spray from a smaller stream swept back along the jacket. Keep both short-lived. Rivets should stay still as sparks move past them. |
| Soot and reflected light | A grey veil softens the far barrel near its collar. The middle cheek is warm, the nearest underside nearly black. The nearest plate stays readable behind the pale arcs. | Light each muzzle locally. Use side spill and shadow to separate depth planes. Leave smoke behind the departing shot and let it obscure the far tube first. |

**Proposed timing.** First the projectile clears the lip. Its wake travels onward while the white core blooms and illuminates the neighboring plates. The pale front expands beyond the fire. Sparks fade and the flash collapses, leaving drifting smoke as the jacket returns. This is a proposed trailer sequence inferred from a single still. No frame count, firing order or measured timing follows from the image. The packed scene captures one pose.

**Remaining difference.** In the supplied render the jacket reads as one tall plate row with a broad lit underside. The reference gives more space to the lower course and less to that underside. The painted wave has a wider translucent skirt and less even spacing. The revised shot restores the stepped underside, and thin filaments now break up the wave edges. At 10× the studs are still brighter than the painted fasteners. The brightest rearward spray belongs under the far barrel. Verify that the silhouette survives against the cloud. The three cyan tracks remain cleaner and more saturated than the painted trails. The middle cheek needs a broader soft reflection. Check these in isolation before changing the jacket material.

### Perspective and apparent scale

The earlier 81-block model matched total width within one pixel. Its gap from bow plating to wheel measured 463 pixels against 537 in the painting. The revised gap is about 520 pixels. The L58 window marker moved from 65% to 76% of the span, close to the painted 76%. These screen measurements cannot determine absolute block spacing. The gun elevates independently and the cloud bank hides the horizon. The painting may combine local viewpoints.

**Previous camera trial.** Hold the original model and viewing direction fixed. Move the camera along its sightline from (−43, −41, −4) aimed at (−5.22, 0, 7.65). Project the bounding corners of one-block hull sections from the inspection CSV. Scale around frame center and shift horizontally to fit x = 423–1288. The estimates assume a 36 mm sensor.

| View on 1344 × 756 grid | Near muzzle center | Bridge glazing | Lowest hull y |
|---|---|---|---|
| Painted targets L01 and L58 | 325,154 | 1083,422 | ~716 |
| 12 blocks farther, 36.2 mm | 385,174 | 962,414 | 714 |
| Original distance, reframed at 31.1 mm | 371,152 | 978,414 | 730 |
| 12 blocks closer, 25.8 mm | 345,114 | 1001,413 | 753 |
| 18 blocks closer, 23.0 mm | 319,82 | 1017,413 | 769 |

The previous trial used the origins of `Muzzle frame` and `Glazing bar.025`. Moving closer pushed the keel out of frame while leaving the bridge too far forward. The revised camera at (−37.66, −29.45, −1) aims at (−9.83, 0, 8.23) with a 24.23 mm lens. Compare the visible upper glazing at L58 with `Pilot window.049`. The revised bridge has different window counts, so a matching object suffix would select another pane.

**Gantry and bridge at 10×.** With the camera fixed, the old far fork started at (863,262) against (816,270). The near leg already tracked the painting. Extending the span and moving the rear support outboard put the upper post at (816,271). A solid underside initially hid the sky. Twenty open bays now have crossed webs between the front and rear chords. The trolley roofs touch both lower rails in the bounding-box test. The small load remains 18 pixels high to preserve the gap above the teeth. Do not infer available trolley travel from this pose.

Moving every bridge tier three blocks forward put the tracked pilot pane at (1069,400), above its intended range. The lower three levels keep that extension. The upper three move forward by two, one and one blocks. The tracked pane projects to (1080,403). A separate ray at the painted L58 point reaches the next band of glass below it. Check the chart room above the upper balcony and the lower haze behind the suspended load separately. Warm light still gives the window rows more contrast than the painting.

**Review at 10×.** Inspect L13–L16 for amber pools crossing the joins and L23 for the quieter brass wheel. Use L35 and L59 to check occlusion. Compare L44 and L48 for plate wear, lamp borders and the shadow under the overhang. Preserve the projected bow and stern while testing the height of the flying bridge and mast.

### Barrels

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L01 | Near muzzle | 325,154 | 338,166 | Close | The large dark square underlip survives below the luminous mouth and the discharge clears the lip. The corners stand out between flare fragments. | Use the same muzzle station when changing the depth of the rim. |
| L02 | Middle muzzle | 267,224 | 272,217 | Close | A second bright square sits behind and lower in projection, with dark plating visible along the bottom. | Keep it on the middle parallel axis. Use the camera to control separation. |
| L03 | Far muzzle | 210,276 | 220,257 | Partial | The independent ignition volume reaches the hot lip. The frame center still sits 19 pixels high and the lower corner stays darker than the painted opening. | Keep the third plume centered on this opening through recoil. |
| L04 | Upper barrel skin | 487,205 | 494,214 | Close | Fourteen square iron panels carry dark edge lines and small paired pins. The near surface is warmer toward the flash. | Retain a single centerline through all sections and preserve a dark boundary per segment. |
| L05 | Longitudinal seam | 466,224 | 476,229 | Close | A thin straight ledge separates the plated face from the dark underside all the way to the coils. | Check longeron termination against the bronze shoulder after changing barrel length. |
| L06 | Plate fasteners | 541,218 | 534,218 | Close | Small bronze pins repeat near both margins. The upper row catches a much brighter edge light than painted. | Keep the pins outside the .96-block opening. |
| L07 | Intermediate tube | 414,278 | 417,263 | Close | A bright strip runs along the upper edge between the jackets. It is narrower and whiter than the painted flare. | Check neighboring silhouettes before changing the light spread. |
| L08 | Far barrel | 405,317 | 405,302 | Close | A strong dark lower strip remains visible between the flash and the far collar despite the compressed angle. | Keep the longest dark edge continuous through the mist. |

### Coils and recoil

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L09 | First transition | 672,281 | 707,306 | Close | A thick bronze transition wraps the square iron tube. Broad clipped corners carry separate shaded faces. | Retain the seat and the common internal opening when adjusting the outer profile. |
| L10 | Cyan ring pair | 702,302 | 737,330 | Close | Two slim cyan lines wrap the chamfered corners around three dark raised ribs. The edges are cleaner and brighter than painted. | Preserve separate emissive paths and four flat clamp faces. |
| L11 | Collar housing | 736,319 | 750,330 | Close | The middle brass housing has a narrow raised clamp. Three stops keep the two cyan pairs distinct. | Keep the housing independent of its neighboring coil and end seal. |
| L12 | Lower collar row | 660,354 | 679,363 | Close | Two pairs of bands repeat on each lower tube. The overlap hides some of their top surfaces. | Retain equal coil pitch on all three runs and verify the far row after exposure changes. |
| L13 | Near gold chamber | 814,342 | 838,359 | Close | Amber pools reach both long edges inside a distinct gold frame. The darker islands have squarer outlines than the painted mottling. | Keep the dark metal seals distinct from the continuous amber fill across all seven sleeves. Honey is a proposed medium. |
| L14 | Middle gold chamber | 750,373 | 770,388 | Close | The middle panel has a continuous lower gold edge beneath warm patches. Its pale centers are brighter and less orange than painted. | Keep the sleeve variation aligned with the ship and the guides attached to this receiver. |
| L15 | Far gold chamber | 663,392 | 680,399 | Close | The far run is appreciably darker under the middle jacket. Its amber shade is still more orange than the painted honey. | Check the last joint against its own receiver in the overhead view. |
| L16 | Chamber edge | 826,364 | 843,378 | Partial | The retaining rail catches yellow light above the bronze shoe. The patch contains 46 gold, 32 bronze and three glass samples. The lit edge is still paler than the reference. | Check the full slide path against both end glands before assigning a recoil distance. |

### Receivers and mounting

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L17 | Receiver frame | 862,360 | 883,377 | Close | Nested gold and bronze steps narrow into the dark chest beside the wheel. The upper outside corner meets a tooth in projection. | Inspect the side gap with the gear isolated before increasing rim depth. |
| L18 | Breech housing | 904,348 | 877,347 | Obscured | The gear and socket conceal most of the housing. An isolated rear view shows two strapped caps, side ribs and a single broad iron face with stretched texels. | Keep the rear face accessible. There is no working loading aperture in this study. |
| L19 | Middle receiver | 791,399 | 801,397 | Close | The middle recess terminates in a stepped lip with a warm lower edge and a darker vertical border. | Keep this socket independent of the near guide in a rear section. |
| L20 | Far receiver | 706,410 | 724,414 | Close | The last sleeve ends in a small dark framed projection beneath the middle run. | Check the underside attachment when changing the width of the cradle. |
| L21 | Diagonal bed | 850,425 | 850,425 | Close | A continuous andesite knee now descends from a bronze shoe under the near sleeve. Vapor covers the foot. The beam is narrower than painted. | Trace the inner knee to the platform separately from the outboard A-frame. |
| L22 | Vapor at the base | 789,450 | 789,443 | Partial | Separate clouds gather beside the two hot grates. The steam under the receiver is brighter and more compact than painted. | Specify the vent source before tying this effect to a firing cycle. |
| L23 | Elevation wheel | 934,355 | 927,321 | Close | A toothed brass arc rises above the bearing. Its pale crown contrasts with the darker spokes. | Keep the gear center aligned with the common pivot. A mating drive remains unspecified. |
| L24 | Spokes and web | 958,368 | 933,350 | Close | Thick spokes frame irregular triangular holes between the hub and toothed perimeter. Backlight shows through the upper gaps. | Confirm mesh engagement over a full cycle before connecting a drive. |
| L25 | Bearing cap | 994,409 | 961,389 | Close | A square dark boss and small warm corner bolts close the apex of the outer frame. | Separate the stationary bearing from the rotating member in a rig. |
| L26 | Shaft end | 1014,416 | 992,384 | Close | The axle projects past the cheek as a stepped rectangular block with a narrow collar. | Keep its outboard end clear of the hoist envelope. |
| L27 | A-frame | 962,447 | 952,447 | Close | Two heavy angled legs converge on the projecting cap. Reflected light separates their edges from the black wheel interior. | Retain both planted feet on the supporting shelf during elevation. |
| L28 | Base race | 930,474 | 938,497 | Close | The dark shelf under the feet has a narrow warm horizontal break and diagonal knees below. | Decide how the fixed outer supports would move before permitting traverse. |

### Crane and stores

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L29 | Far crane post | 816,270 | 816,270 | Close | The brass post and fork now rise through smoke at the painted station. The receiver hides the lower section. | Check the far sill from above whenever moving the gantry. |
| L30 | Near crane leg | 1105,332 | 1106,332 | Close | Two vertical chords frame open diagonals and horizontal ties. The wider lattice faces the camera. | Keep the post shoe outboard of all round bodies and teeth. |
| L31 | Bridge truss | 951,253 | 951,253 | Close | Two pairs of long chords and crossed braces frame a visible lower lattice. Warm sky shines through the gaps. | Preserve continuous track contact under the bottom chord and the stops at both ends. |
| L32 | Overhanging cap | 1127,208 | 1127,208 | Close | The truss ends in a closed dark bronze box beyond the near upright. | Keep the trolley stop inboard of the closed end. |
| L33 | Upper chain | 907,237 | 906,241 | Close | Individual rectangular openings alternate with narrower links in a shallow sag between two raised posts. | Keep both posts in contact with the top chord. Check chain tension separately in animation. |
| L34 | Inner trolley | 933,284 | 932,279 | Close | The square iron carriage sits above the wheel with a dark center and warm lip. Its face is darker than the painted plate. | Keep the brake and spreader clear of the outer carriage during travel. |
| L35 | Small suspended weight | 930,321 | 933,303 | Close | Two short falls hold the compact weight just above the teeth. Its center sits 18 pixels high. The brass body and bronze end are darker than painted. | Preserve the compact load length and unlock its rigid retainers only for a handling pose. |
| L36 | Outer trolley | 1024,263 | 1022,255 | Close | A recessed hatch marks the outer trolley just beyond the gear, clear of the near post. | Keep the outer travel limit between the trolley and the upright. |
| L37 | Twin chains | 1030,302 | 1029,302 | Close | Two dark runs with small alternating links descend to the spreader. The thin anti-sway members sit behind them. | Test the eyes and straps as a connected assembly in a side view before any lifting animation. |
| L38 | Suspended load | 1036,347 | 1039,350 | Close | Both iron slings cross a stepped brass drum. The loaded profile overlaps the signal yard in projection. Its warm flank stands out against the tower. | Both eyes sit directly over their respective bands. The transit locks describe the static pose only. |
| L39 | Ready rack | 1079,489 | 1079,489 | Partial | Three stepped brass noses rise above dark bands on each shelf. Each ends in two smaller gold steps. The tips separate but the near cases still meet in projection. | Use the shelf for the scale study. Define a separate receiving tray and pickup sequence before moving the rounds. |
| L40 | Crane foot | 1134,510 | 1134,510 | Close | A dark boxed foot and diagonal brace meet the outer shelf at belt level. | Check both the sill and knee against the attachment plane after any adjustment to beam. |
| L41 | Aft stays | 1181,381 | 1174,379 | Close | The finer iron diagonal below the boom follows the painted cable past the tower. The marker now sits a pixel left on the stay. | Keep the mast stay and separate boom stay attached at both ends. |

### Plating and services

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L42 | Forecastle lip | 448,482 | 437,488 | Close | Dark corner caps interrupt the bronze deck edge. The shadowed setbacks below are deeper than in the painting. | Keep the two leading courses clear of the forward pipe. |
| L43 | Guardrail | 573,457 | 574,466 | Close | Two continuous brown rails follow the changes in beam with posts rising at the turns. | Check the corner returns stay connected after altering the width profile. |
| L44 | Bronze gunwale | 611,494 | 612,490 | Close | Each bronze tile has a diagonal light and dark split and a narrow border. The strokes remain more regular than painted. | Keep its finish distinct from the brighter honey behind the seals. |
| L45 | Corner studs | 694,492 | 682,485 | Close | Small warm corner studs break the dark plate seams in pairs at the deck edge. | Keep the pin size below the width of a rail so it reads as hardware. |
| L46 | Embedded lamp | 758,499 | 776,494 | Close | Two warm diamonds sit behind an iron lattice in the bronze belt. The upper panes read dimmer than the bilge pair. Their centers are still flatter than painted. | Maintain both framed faces and room for access behind them. |
| L47 | Forward pipe | 593,550 | 607,550 | Close | The short copper run turns into the hull behind two dark valve faces. Two brass rings catch the light near the aft elbow. The red is stronger than painted. | Verify the turn into the bow and preserve the forward inlet. |
| L48 | Lower lamp pair | 664,612 | 688,627 | Close | The paired hot diamonds sit in one stepped recess. The lamp centers are paler and less yellow than the painting. | Keep the supporting seat continuous with the stepped plating. |
| L49 | Vertical ribs | 732,566 | 729,522 | Close | Narrow dark ribs descend under the warm band with a lighter edge against the recessed armor. | Keep pipe crossings outside the supporting members. |
| L50 | Service boxes | 851,513 | 851,513 | Close | Three framed wooden boxes with dark offset latches sit above the copper return. The fronts are lighter than the painted recesses. | Reserve outward clearance for each door beside the nearest riser. |
| L51 | Main return line | 852,556 | 852,556 | Close | A second copper return crosses below the cupboards at the painted height and rises into the valve box. Its long red stretch lacks the small central pipe seams. | Trace each inlet into a future internal manifold before treating the system as functional. |
| L52 | Deck flame | 880,492 | 856,478 | Partial | Two short yellow-white plumes light the open grates. The aft flame sits about 24 pixels left and 14 pixels above the painted flare. | Treat these as furnace light in this shot. A damage event would need separate timing. |
| L53 | Caged side lamp | 1015,575 | 1019,574 | Close | A diagonal metal cage encloses the small warm lamp on a dark bracket between ribs. | Keep the bracket independent of the passing return pipe. |
| L54 | Aft line | 1145,584 | 1161,585 | Close | A red line continues aft past warm joints and climbs at the stern riser, losing contrast in haze. | Retain the vertical branch at the final inlet and check its path around the lamp bracket. |
| L55 | Bilge steps | 858,657 | 858,650 | Close | Dark staggered courses and proud side plates pull inward to a deep lower hull. The shadow is strongest under the forward overhang. | Preserve the course depth when varying the faces and inspect from below. |
| L56 | Keel recess | 818,692 | 908,695 | Close | Small timber frames and dark louvers form a narrow recessed-looking strip inside the lowest steps. | The frames sit on the keel flank. Cutting a through vent would require a separate section. |

### Bridge and stern

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L57 | Bridge decks | 1054,403 | 1056,398 | Partial | The pilot house projects above a broad dark support. Open balconies are concentrated at the base and pilot level. The projecting corners are squarer than painted. The deck marker sits beside a visible diagonal corbel. | Reserve a stair or ladder route inside the pillars before assigning crew access. |
| L58 | Bridge windows | 1083,422 | 1083,422 | Close | Dark glazing, small warm slots, vertical piers and a copper service hood break up the lower face. The signal bay is an interpretation of the small red patch. | Preserve an open forward view from the lookout position. |
| L59 | Mast and yards | 1056,292 | 1055,294 | Close | The mast projects to (1055,294). Light mist separates its thin iron upright from the warmer yard. The roof is more sharply outlined than painted. | Keep the rigging attachment below the upper yard. |
| L60 | Rear boom | 1180,344 | 1181,342 | Close | A narrow open truss passes behind the crane. Twenty-six diagonal webs cross two continuous chords. The revised marker hits iron between the openings. | Keep the boom pivot and the crane track separate if adding a second hoist. |
| L61 | Secondary gun | 1197,475 | 1197,474 | Close | Three stepped plinths lift the aft tubes above the gallery. The forward gun breaks the skyline near the intended station. The repeated tubes are more evenly spaced than painted. | Check all secondary arcs against the gallery and neighbors before assigning traverse. |
| L62 | Stern projection | 1264,525 | 1269,528 | Close | A small lit pane sits beneath a projecting iron walk with a knee at the outer end. The lower ledge adds an extra horizontal line. | Keep the opening in the transom brace clear of the ledge knee. |
| L63 | Stern taper | 1238,571 | 1247,572 | Close | The upper gun deck extends over a stepped counter. A diagonal andesite brace at the marker joins the narrower lower courses. The silhouette still has a sharper corner than the hazy reference. | Retain the last supported gun platform when refining the tail. |
| L64 | Dark exhaust | 1212,185 | 1212,198 | Close | A second exhaust ribbon rises from the rear funnels below the dark crown of the high plume. The fringe over the boom is brighter and more diffuse than the painted charcoal. | Tie the high plume to the bridge chimneys and the separate lower plumes to the stack mouths. |

## Image identity

The viewer checks these SHA-256 digests before pairing crops. Reinspect changed images before replacing their digests.

- `banner-skybattle.jpg` `41f1af29d37059a67d5eafbfb3ea273475de42b22940e94683fca8963b25f69a`
- `render-blender-skybattle.png` `7d23990a6c4abf3bc979b4aedb852060905f7edf1cd75549a49d0b4fc80f61ee`
- `concept-super-cannon.jpg` `6aa930ca0fe680e1d2c9ba2c488a8da56ccddfe5f5a63370b4b775900f7c8e1e`
- `render-blender-super-cannon.png` `27da35b5896fd79728de4cfc9c99721a2396b2c73b3711001fcf49f93eaa22d4`
- `skybattle-13.png` `60d6e06611589b5937a27755250b14d43711b1a7cbf327fd8977cd1aa4ed3b71`
- `skybattle-15.png` `37c1a54f061ef0961017c03211fc6efecd8264f56ad224b8d6af8db880f7dac2`
