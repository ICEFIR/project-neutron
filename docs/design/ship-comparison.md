---
kind: reference
area: assets
status: current
last_verified: 2026-12-18
---

# Ship comparison by component

Compare the [numbered anatomy, construction and proposed roles](ship-anatomy.md) with one selected still. Start with Skybattle. Run `just ship-audit` for a local HTML report with the paired crops, the reference description, role and suggested test for every ID in that shot. The Skybattle viewer includes [material targets and evidence](ship-materials.md). Use 6× to locate a face and 10× to compare its edges and grain. Click each pane separately to refine the patch. The viewer starts at full frame and stops at the last part. For a later Leviathan session append `--scene super-cannon` to each inspection command. The [concept art to 3D skill](../../.agents/skills/concept-art-to-3d/SKILL.md) defines how to repeat the inspection.

[Skybattle](#skybattle) · [Leviathan](#leviathan) · [Mechanical findings](#mechanical-findings) · [Image identity](#image-identity)

## Reading the findings

Each point uses a 1344 × 756 grid from the upper left. Multiply the render coordinates by 10/7 for the 1920 × 1080 PNG. Points locate corresponding regions independently. For a missing feature the right point marks the expected location. For repeated effects it marks an example of the same type. Use context around the point to identify the part.

**Close** means the identifying visual features survive at shot scale. **Partial** means a difference changes the read. **Missing** means the defining cue is absent in the still. **Obscured** means the camera, light or an overlapping part prevents a confident comparison. Only the mechanical findings below record specific checks. The last column of each table gives proposed work. Visual similarity alone cannot validate a moving mechanism.

| Shot | Close | Partial | Missing | Obscured | Reviewed |
|---|---|---|---|---|---|
| Skybattle | 52 | 8 | 0 | 0 | 60 |
| Leviathan | 49 | 14 | 0 | 1 | 64 |

## Check the hull first

These are retrospective measurements. For a fresh build use the [blockout procedure](../../.agents/skills/concept-art-to-3d/references/proportions.md) before detailing. The component totals describe local cues. They cannot establish a silhouette match.

Run `just ship-inspect` for the plan and side profiles in `.agent-tmp/ship-audit/skybattle-hull.png` and one section per block in the adjacent CSV. Measure horizontal limits along the visible plating on the 1344 grid. Allow several pixels for haze. The structural dimensions below exclude attachments outside the Citadel mesh. Neither painting gives a calibrated plan.

## Mechanical findings

Use [the scene generator](../../scripts/cinematic_ships.py) and [inspection script](../../scripts/inspect_ships.py) alongside the [reference interpretation](ship-anatomy.md#mechanical-audit). The checks below describe an authored firing pose. They establish neither gameplay behavior nor a working reload cycle.

1. **Hoists (L29–L40).** The two carriages hang from the lower chord at ship X = 19. Each has two linked falls, a transverse spreader, two sling eyes above the bands and two rigid transit locks for this pose. The bounds check follows each assembly back to the beam and checks both upper chain posts against the top chord. It catches separated parts. Overlapping boxes alone cannot prove mesh contact, load capacity or safe travel. Three upright rounds sit on each shelf. A route from that shelf to a loading tray remains a design question.
2. **Battery (L01–L28).** The three parallel bores share a transverse pivot at X = 2 and Z = 8.3 with Y = −5.15, 0 and +5.15. Each uses eleven iron sections, two pairs of cyan rings between three bronze collars and seven amber sleeves. Nine sample rays per tube pass from just forward of the breech through the lip. The alignment check compares every sleeve with its parent bore and all three mouths with the shared station. The modeled breech closes behind the samples. These checks cannot establish a full open volume, a recoil stroke, clearance throughout elevation or ammunition transfer.
3. **Drive and trim (S18–S20, S29–S38).** Neighboring centers are 3.6 and 2.6 blocks apart for pitch radii 2, 1.6 and 1. The middle gear feeds a transverse coupling into a boxed right-angle drive. The exterior shows where direction changes. Internal bevel teeth, engagement, propeller thrust, lift and yaw control remain unmodeled. The rotor check compares the swept radius of every blade corner against the outermost gear extent.
4. **Skyship weapon and field (S26–S28, S39–S60).** Eight chase tubes rise over the tiered deck. Each forward centerline is sampled to 30 blocks. These rays leave traverse and projectile width unresolved. Aiming the accelerator precedes fitting the sphere to the outermost hull vertex plus 0.45 blocks. Four contacts and eight incoming rounds share the frame with a separate cooling echo. Permission for the outgoing beam to cross the shield remains a gameplay question.
5. **Materials and connections (S15–S16, S22, S48, L13–L16, L47–L54).** Plate faces use a bordered pixel pattern. The profiled shafts use UVs on caps and sides. The accelerator has four diagonal shoulders between four broad flats. The siege collars have cut corners around a square opening. The three copper ribs in each accelerator bay are geometry. Amber variation follows a shared noise field sampled on a sixteenth-block grid across the segmented jackets. Honey remains a design interpretation. The lower return at Z = −1.07 meets vertical risers at X = −6, 3, 15, 25, 36 and 48 with inlets at Z = 1.27. The internal fluid circuit is unspecified.

### Additional details in the models

The stern winch, enclosed drive and transit locks explain handling and support in the still. Their exact mechanisms are proposals. The auxiliary battery has paired tubes at three stations per side. The bridge galleries taper above a bank of lit rooms. Read these additions against the original silhouettes before propagating them to another ship.

### Landscape and scale

Both scenes use original 16×16 textures on a culled valley mesh. A close camera study shows a jagged grass edge on the earth, gravel steps, a turquoise bank and darker blue channel. The ripple tile repeats visibly near the camera. The two opaque water finishes suggest depth through color and reflection. They do not model flow or refraction. At trailer distance the valley reads through the bank outline and snow line. Most fine texels disappear in haze. Skybattle exposes the channel below the keel. The siege shot mostly exposes the distant ridge.

## Skybattle

**Hull.** The painted plating spans roughly x = 64–759. The revised Citadel projects to x = 73–773, about 52% of frame. The stern gained one block and the bow lost three. The 49 × 9 × 7 block hull has a length to beam ratio of 5.44. From bow to stern the width × depth at stations 0, 12, 24, 36 and 48 is 3 × 2, 9 × 6, 9 × 7, 9 × 7 and 3 × 3. Full width runs from 6 through 45 and maximum depth from 16 through 36. These dimensions exclude applied quarter plates, the projecting intake and rudder.

**Width test.** Scaling the hull about local Y = 0.5 to beams of 7, 9 and 11 with the camera fixed gives horizontal spans of 694, 701 and 707 grid pixels. At x = 280 the vertical spans are 164, 177 and 188. The old nine-block hull occupied 208 there. These are unions of projected mesh faces with vertices rounded to pixels, including the exposed deck. The width is still an interpretation. The new lower courses step in by a block at each of the first two levels below the belt.

**Aft deck.** The horizontal interval from the stern cleat S03 to rear pilot S43 measures 240 pixels in the painting and 228 in the new frame, up from 206. Refit the containment field to the entire ship after moving the stern. The tall near stack at 309,440 is a different outlet from the marked far stack.

**Skybattle group verdict — partial.** The aft deck has more room and the rudder sits closer to the painted station. The near port housings still sit higher and the sheer is straighter. The shield line has moved off the intake, though the openings remain dark. The two rows of flues and the aisle between them are clear from above. In the shot the forward outlet nearly touches the breech silhouette. Each triangular support now has one inclined plane, a recessed panel and a square foot. At full frame the feet still read as blocks. The rear bell reads narrower and the new wear marks are more evenly distributed than the painted highlights. The shield crown is closer, though the right limb extends farther across the valley.

[Original painting](../assets/concept/banner-skybattle.jpg) · [Numbered key](../assets/concept/anatomy/sky-key.jpg) · [Cycles still](../assets/concept/render-blender-skybattle.png)

**Composition.** The projected accelerator axis measures about 392 pixels in the painting and 391 in the render. On the same camera the local pivot moved 1.25 blocks forward and 0.76 down. A longer receiver and 1.78-block forward collar pitch compensate for the shift. Compare the pilot, bearing and terminal separately. Their signed screen errors are (−5, +4), (+1, −5) and (−6, +4) on the review grid. These are projected object centers. The brightest point of the flare lies beyond the terminal.

**Material review.** S44 is gold by direction. The old clamps borrowed gear brass for the lugs and the band looked peach under warm fill. The revised stepped facing and lugs share a dedicated yellow 16 × 16 tile. Compare the yellow tread, shaded return and iron pad against S29 gear brass, S34 turbine brass and S48 red copper. S20 lost its bright cyan stripe after comparison with the muted reference. The changes to sky and lighting also affect the image. These frames cannot isolate the contribution of the new textures.

**Gold comparison.** Center the viewer on S44 at 357,369 in the painting and 351,374 in the still. The per-channel median across eight grid pixels on each axis is RGB 201/148/74 in the painting, 206/154/90 before the valley pass and 206/154/89 in the revised frame. A first yellow tile reached 223/183/129. Testing darker tile variants under the same lights helped recover the ochre return. The viewer samples source pixels before overlays. This measures one graded patch. The rear plate separation and edge texture remain partial at 10×.

**Rear profile correction.** At 6× the gold shoulders show alternating bright and dark strips across the band. At 10× the dark rims also show short square returns. The earlier smooth bevel captured the diagonal envelope but erased these smaller faces. Five steps per shoulder on each of the three rear bands, their insulators and the three closure plates approximate this rhythm. The exact count is uncertain. The first trial exposed the upper cyan rail through the steps. Widening the flats covered it again. The dark rims remain harder to distinguish than in the painting. Keep the continuous S40 mount slopes and S47 forward bevels separate from this decision.

**Hull and breech shadows.** The original low sun barely reached the visible flank. A hull-only trial showed the effect of recessing the shelf with the lights held fixed. The revised key comes from above the bow on the visible side. Its direction is an artistic offset from the bright horizon. Reduced fill preserves the shadow under the belt and between the three stepped rear plates. The square pilot stays dimmer than the firing end.

For each saved set, render the same 1344 × 756 crop at 12 samples with the key on, off, then on with only its shadows disabled. Compare the first and third passes using the mean absolute change in 8-bit grayscale. In the stern region (160,550)–(356,620) the change rose from 0.06 to 8.31. Across the receiver (304,362)–(404,447) it rose from 1.67 to 5.05. These screen regions include adjacent surfaces. The measurements demonstrate the influence of cast shadows in each setup. They cannot establish the painting's lighting or separate the contribution of every edit.

**Material study.** The first Skybattle trial held the lights, camera and grade fixed. Removing metalness, bump and shader bevels softened the shine on S22 and S47. The repeated triangular highlights on S13 remained. They came from a diagonal split in the color tile. The final belt carries a faint two-texel accent over mottled ochre. The forward accelerator retains continuous diagonal faces. The collar and dark gears use separate palettes. Compare the belt and stove plates with the shaded iron beside them before adding more fill.

**Light and distance.** The warm gold bands, copper ribs, cyan threads and warm cut across the valley separate at shot scale. The stepped clouds read as long shelves. A fine shore curves below the keel. Five oak crowns sit on a turf shelf with a bank and a stepped stone underside. The near ridge carries snow and dark conifers. Some leaves merge into one mass at trailer size. The painted sunset is yellower, with finer silhouettes at the horizon. The target and escorts still have sharper edges than the painted fleet.

In the low camera study the gravel steps and grass fringe remain distinct, but shallow water still ends abruptly at the dark channel. The wide shot has denser trees and less exposed pale gravel below the nacelle than the painting.

The first haze test flattened the river. A separate volume now starts behind the deck and grades from cool light on the left into amber on the right. Compare the per-channel image medians over fixed rectangles in the 1344 × 756 grid. The bounds include multiple surfaces. These measurements check broad color relationships and include the effect of moving the ridges.

| Region | Bounds | Painting | Before | Revised |
|---|---|---|---|---|
| Distant ridge | 918,384 to 998,421 | 193/137/98 | 101/73/41 | 178/136/98 |
| Island | 916,441 to 1007,501 | 113/83/57 | 64/49/28 | 108/86/45 |
| Snow and trees | 1170,464 to 1328,532 | 135/106/78 | 65/52/48 | 126/98/69 |
| Valley floor | 400,665 to 600,739 | 79/73/66 | 47/54/43 | 74/66/53 |

### Stern and cargo

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S01 | Transom | 91,565 | 106,568 | Close | The dark transom steps out beneath the winch. A single brass course now wraps below two iron rows. The rear face remains darker than painted. | Preserve the stepped closure when changing the stern width. |
| S02 | Slotted end box | 80,571 | 80,578 | Partial | The five slots are modeled on the lower intake. Low contrast in the dark recess makes the openings difficult to count in the still. | Keep the five slits separate at delivery size. The unseen duct remains unspecified. |
| S03 | Stern post | 80,514 | 89,514 | Close | The short red post supports an overhanging horizontal yellow head above the deck edge. | Keep the projecting head inside the measured shield envelope. |
| S04 | Quarterdeck | 158,534 | 145,531 | Close | Three staggered timber courses turn behind the cargo. The crates hide most of the inner treads. | Expose more of the second tread on a deck-level shot and check winch access. |
| S05 | Crate stack | 159,493 | 173,484 | Close | A raised strapped wood box sits on the cargo stack. The two low braces of the fence frame the lighter crates below. | Keep the lift path clear of the neighboring stack and locker lid. |
| S06 | Brass chest | 225,480 | 230,477 | Close | A separate gold lid and dark clasp stand above the russet case. The body sits partly behind it, as painted. | A future lid hinge should open away from the red case. |
| S07 | Red case | 231,504 | 248,502 | Close | The small warm red box has its own projecting lip and breaks the group of tan stores. | Preserve its separate footprint. Color provides no evidence of explosives. |
| S08 | Machinery bank | 286,480 | 289,491 | Close | Two rows of five grey plates frame two recessed dark sockets with a gold fitting between them. The plates now have a mottled grey face. The seams are heavier than the painted joints. | Keep a service aisle in front of the two sockets when dressing the deck. |
| S09 | Short funnels | 252,433 | 247,424 | Close | The foreground pair has a short open lip and a taller banded outlet. The second bank rises behind the cargo across the central aisle. Both pairs sit on stepped seats. | Keep the plume origins aligned with the individual rims. |
| S10 | Exhaust | 257,413 | 262,418 | Partial | Two pale plumes drift aft. The light catches a broader, smoother ribbon than the diffuse wisps in the painting. | Check common wind direction with the trails when animating. |

### Hull and steering

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S11 | Deck edge | 321,518 | 319,521 | Partial | The three boards extend under the service bank. The side still reads as a continuous strip of dark brown at shot size. | Maintain the cap over each step and keep the post feet supported. |
| S12 | Armor course | 301,545 | 311,552 | Close | Broad charcoal squares have dark seams and occasional pale dots around the service equipment. | Retain this plate size at distance and keep port sockets proud of the face. |
| S13 | Brass belt | 265,584 | 312,580 | Close | Warm mottled panels wrap the stern and follow the setbacks. A faint diagonal crosses the flat brass faces. Narrow straps interrupt the course locally. | Keep the gold line at a consistent structural layer through width changes. |
| S14 | Inspection ring | 235,563 | 290,561 | Close | A tiny dark center and warm raised rim are distinct on the armor. The outline is square at this scale. | Keep it separate from lit ports and reserve the opening for inspection. |
| S15 | Paired boxes | 366,562 | 387,514 | Close | Two square boxes project on deep dark bases and have individual framed insets above the short return. | Keep the sockets in reach of the same service position. |
| S16 | Pipe beneath boxes | 359,581 | 392,550 | Close | A short red U with two end unions bridges the pair. The lowest bend is in deep shade against the gold. | Keep both drops attached whenever the housing spacing changes. |
| S17 | Lower chine | 286,621 | 298,620 | Partial | Two setbacks and a timber shelf cast a narrow shadow under the quarter panels. The lower wall remains straighter and more regular than painted. | Check a tighter cross section against the drum hanger and fin stock before trimming. |
| S18 | Rudder blade | 171,687 | 181,687 | Close | A strapped timber fin projects below the stern with its forward stock in shadow. | Check rudder travel around the stock before posing a turn. |
| S19 | Angled pod | 295,667 | 294,681 | Close | The stepped dark nozzle slopes down and aft on its own mount between the fin and drum. | Retain separation from the rudder. A vent and a thrust pod both fit the evidence. |
| S20 | Underbody drum | 389,642 | 394,625 | Close | The long dark canister has three bands, a muted brass strip and a warm end plug. The painting has a cooler return. | Check the hanger carries the canister without piercing the side strip. |

### Foredeck

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S21 | Service walkway | 438,484 | 433,478 | Close | Thin dark rails run above the gold gears with individual bronze posts. Most of the space behind them is in shadow. | Verify crew width against the bed feet before assigning a walkable route. |
| S22 | Copper header | 520,474 | 525,471 | Close | The copper return sits below the mount above the gear teeth. Brass collars join two raised valves to a finer bypass. The two valves are a modeling choice. The painted rear connection is indistinct. | Follow the hidden connections into the machinery before defining a fluid loop. |
| S23 | Forward ports | 653,460 | 730,413 | Close | The forward frames repeat the aft plugs. A cyan seam crosses the last pair. | Preserve the paired spacing when shortening the foredeck. |
| S24 | Bow taper | 695,436 | 746,414 | Partial | The lower courses and gold line both climb toward the nose. The very tip stays darker and deeper than painted. | Compare the tip in plan against the two forward pedestals before narrowing it again. |
| S25 | Bow projection | 714,493 | 775,457 | Close | A separate knee carries a dark shelf and a small warm square end under the stem. A wedge of sky separates it from the hull. | Keep both side brackets clear of the terminal rail and of the cooling echo in projection. |
| S26 | Raised chase gun | 555,400 | 582,398 | Close | A raised stepped base supports the leading dark hood, brass sides and a thin upward tube. | Keep the raised station above its neighbor. The static forward ray clears. |
| S27 | Forward battery | 648,398 | 712,378 | Close | Paired receding stations diminish toward the bow. The dark hoods and longer tubes retain distinct outlines. | All eight centerlines clear in this pose. Test traverse and physical projectile width separately. |
| S28 | Foredeck rail | 732,385 | 754,370 | Partial | The narrowing railing reads clearly. With the two small horns projected against deck machinery the separate tips are difficult to resolve. | Keep the working end open between the cleats. |

### Propulsion

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S29 | Main gear | 487,532 | 476,499 | Close | A large open brass rim, dark hub and individual teeth dominate the flank behind the rotor. | Retain tooth pitch and check a full engagement cycle before driving the wheel. |
| S30 | Intermediate gears | 564,514 | 526,478 | Close | Two smaller wheels recede toward the bow, with individual teeth visible above the nacelle. | Preserve the 20, 16 and 10 tooth sequence and test phase over time. |
| S31 | Outrigger | 509,542 | 550,503 | Close | A square crosspiece leaves the middle wheel behind a blade and meets the top of the drive casing. | The box locates a right-angle transfer. A cutaway would require internal gearing. |
| S32 | Bearing stack | 518,589 | 554,548 | Close | Dark and grey stepped collars narrow to the aft shaft. The dark blade roots interrupt the last rim. | Keep the shaft separate from the fixed outer rims. |
| S33 | Copper casing | 552,577 | 589,547 | Close | Red-brown side plates, raised locks and darker surrounding ribs flank the central saddle. | Preserve the visible gap between each lock and the rotating hub. |
| S34 | Brass saddle | 587,563 | 602,530 | Close | A gold saddle crosses the top and steps down around the square central panel. | Keep the straps on the casing and preserve access to the plug. |
| S35 | Square access plug | 593,582 | 617,542 | Close | A dark square and two warm frames stand proud of the saddle face. | Check outward withdrawal with the rotors stopped. |
| S36 | Aft propeller | 465,620 | 516,588 | Close | Four stepped grey paddles meet a dark hub with a warm shaft key. The tips read clearly against the armor. | The full blade disc clears the gear bank. Verify pitch before assigning thrust. |
| S37 | Forward propeller | 644,547 | 658,521 | Close | A second cross of paddles projects beyond the forward housing. Its lower edge overlaps the dark flank. | Maintain the common shaft line and the independent forward disc clearance. |
| S38 | Lower casing shadow | 529,623 | 582,565 | Close | The underside recedes into deep brown-black with a thin warm lower edge against the valley. | Keep that small reflected edge visible through a camera move. |

### Accelerator

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S39 | Foundation | 399,453 | 412,453 | Close | Dark paving rests on a tiled red skirt with a thin projecting lip. The skirt is brighter red than the painted plinth. | Anchor the three feet into the deck while preserving passage along the bed. |
| S40 | Cheek brace | 441,423 | 445,423 | Close | The upper edge of each thick plate runs straight down from the post. A narrow dark rim frames a lighter triangular inset. The red inserts have narrow gold seams. | Check cheek clearance through elevation before rotating the gun. |
| S41 | Trunnion | 475,387 | 476,382 | Close | A dark inset surrounds a square gold head inside nested frames. Its center moved from 454,373 to 476,382. The cap projects farther than in the painting. | Keep the shafts centered at the common local mount height of 7.69. |
| S42 | Vertical instrument | 472,418 | 472,418 | Close | A bronze divider separates two dark channels. Short cyan ticks replace the exposed ladder. Their spacing is more regular than painted. | Keep the scale marks separate after bloom. |
| S43 | Rear face | 320,402 | 315,406 | Close | Three concentric plates with stair-shaped corners step back to a smaller dark boss and square cyan pilot. Two lighter iron lips alternate with a darker middle plate. The pilot spill follows gun elevation. The visible end face is narrower than painted. | Keep the rear pilot dimmer than the active muzzle. |
| S44 | Breech bands | 357,369 | 351,374 | Close | Two exposed gold bands have narrow treads above dark pads. The cyan rail disappears under each band. | Check the key withdrawal direction against adjacent rings. |
| S45 | Crown plumbing | 404,332 | 388,338 | Close | The raised return turns through angled bends and four gold straps. A narrow bronze line crosses the front of the junctions. The painted clips appear darker. | Preserve the return bends at both ends as the gun elevates. |
| S46 | Guide rail | 433,354 | 415,360 | Close | The upper cyan rail follows the shoulder above the lower interrupted guide. Warm clamps flank the dark pads. | Keep the channel aligned across the receiver joint. |
| S47 | Field collars | 554,336 | 553,338 | Close | The lit gold top turns through a broad diagonal to a vertical panel and a dark lower bevel. These faces narrow in projection. Raised square lugs interrupt the otherwise flat sides. | Maintain the 1.78-block pitch in model space. |
| S48 | Copper windings | 528,338 | 543,338 | Close | Three red raised ribs follow the sloping shoulder and vertical face of each bay. The shaded ribs nearest the flash merge more than in the painting. | Preserve space for the conductor beds through each winding group. |
| S49 | Luminous bus | 556,350 | 569,347 | Close | Two longitudinal cyan rows cross the upper bevels and side panels. Both disappear under successive bands along the barrel. | Check continuity at the final collar when changing run length. |
| S50 | Terminal collar | 697,295 | 691,299 | Close | A dark terminal rim carries a narrow gold lip and a cyan edge immediately before the burst. | Keep the terminal seal concentric with the muzzle flash. |

### Field and salvo

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S51 | Muzzle scatter | 724,288 | 709,297 | Close | White-blue scatter and square flecks cluster at the narrow beam origin. The spray reaches farther above the muzzle but remains concentrated near the flash. | Retain a legible rim behind the fragments at full exposure. |
| S52 | Beam | 842,248 | 820,261 | Close | A white core crosses the field with a cool halo and fine parallel edges. The endpoint coincides with the distant ship. | Treat outgoing shield permission as an unresolved gameplay rule. |
| S53 | Wave fronts | 864,256 | 851,267 | Close | Broken blue loops with distinct square segments decrease in diameter along the beam. | Keep loop normals on the beam axis when changing aim. |
| S54 | Shield rim | 300,179 | 307,159 | Partial | Refitting the sphere moves the crown down from about y = 130 to 146 against 166 in the painting. Its right edge at y = 600 is near x = 920 against 903. | Recompute the radial fit after every change to the fittings. |
| S55 | Cell pattern | 209,256 | 211,249 | Close | Small square steps trace the curved hexagonal seams. The rear lattice is suppressed. Cells compress near the rim and fade above the gun. The near seams look sharper than the painted glow. | Preserve the central fade in motion to avoid lines cutting across the receiver. |
| S56 | Impact rings | 721,630 | 719,632 | Close | A stepped blue ring surrounds a second thinner loop and a white-orange spark at the end of the pink path. | Keep the four hot contacts on the sphere and avoid duplicating the incoming bodies. |
| S57 | Residual ripple | 807,524 | 813,518 | Close | Two isolated dotted rings sit in the gap below a hot strike with no incoming head. | Use this as a cooling phase, with lower intensity and a separate lifetime. |
| S58 | Incoming round | 899,345 | 905,371 | Close | A small dark nose and short finned body precede the pink exhaust. The metal is darker than painted. | Keep the tail tangent to the curved path and the incoming head outside the shell. |
| S59 | Exhaust and wake | 1042,438 | 1077,452 | Partial | Pink and peach square fragments break into wider smoke trails. Smaller flecks bridge the lower paths. Six translucent voxel clusters alternate along the smoke. The upper paths still overlap near launch. | Break up the exhaust spacing by age and vary smoke opacity in a moving shot. |
| S60 | Target impact | 1084,179 | 1039,201 | Close | Small cyan rings and fine sparks surround the white contact on the distant hull. Some dark fragments disappear against the ship. | Check the target surface at every frame before tying the strike to a moving vessel. |

## Leviathan

**Hull.** Plating spans approximately x = 423–1288 in the painting and 415–1281 in the render, about 64% of the frame. The model measures 81 × 13 × 12 blocks with a length to beam ratio of 6.23. Increasing beam at fixed camera would widen the visible underside.

**Leviathan group verdict — partial.** The bottom of the keel reaches about y = 725 against 716. The elevation wheel center sits around x = 878 against 960. The near crane leg is around x = 1075 against 1120. Matching total hull span leaves the machinery too far forward in projection. The bridge steps from a 24-block foundation at X = 18–42 to a six-block upper room. Its lit decks are distinguishable from the open lattice, but the inner hoist overlaps the windows. Check the wheel, rack and suspended loads together before moving any one station.

[Original painting](../assets/concept/concept-super-cannon.jpg) · [Numbered key](../assets/concept/anatomy/siege-key.jpg) · [Cycles still](../assets/concept/render-blender-super-cannon.png)

**Composition.** The near lip projects near 362,152 against 325,154 in the painting. The far lip is higher and farther right. Keep the common pivot. The stair under the bow and the lowered camera leave less landscape below the keel than in the painting.

**Light and distance.** Warm reflected streaks under the dark tubes, two cyan pairs and amber pooling separate the stages. The painting has a denser plume, deeper shadow under the clouds and more distant terrain beneath the ship. Haze at the stern separates the secondary tubes from the tower, but reduces contrast on the aft pipes.

### Perspective and apparent scale

The hull widths differ by one pixel, yet the gap from the bow plating to the wheel is about 537 pixels in the painting and 463 in the still. The L58 window marker sits at 76% of the painted span and 65% of the rendered span. These are horizontal screen positions. They cannot determine block spacing. The gun can elevate independently, the gunwale changes direction and the cloud bank hides the distant ground. Leave the painted horizon unresolved. The source may combine local viewpoints.

**Camera trial.** Hold the 81-block model and viewing direction fixed. Move the Siege camera along its sightline, starting at (−43, −41, −4) aimed at (−5.22, 0, 7.65). Project the corners of each one-block hull section's bounding box from the inspection CSV. Uniformly scale around frame center and shift horizontally to fit x = 423–1288, keeping y centered at 378. The lens equivalents assume a 36 mm sensor width. Rounding and bounding boxes make this an estimate. These are projections, not new renders.

| View on 1344 × 756 grid | Near muzzle center | Bridge glazing | Lowest hull y |
|---|---|---|---|
| Painted targets L01 and L58 | 325,154 | 1083,422 | ~716 |
| 12 blocks farther, 36.2 mm | 385,174 | 962,414 | 714 |
| Original distance, reframed at 31.1 mm | 371,152 | 978,414 | 730 |
| 12 blocks closer, 25.8 mm | 345,114 | 1001,413 | 753 |
| 18 blocks closer, 23.0 mm | 319,82 | 1017,413 | 769 |

Use the origins of `Muzzle frame` and `Glazing bar.025` as proxies. The latter projects to 971,414 before reframing, near the L58 sample at 974,414. Moving closer makes the foreground gun more imposing but pushes the keel out of frame in the closest trial. The bridge still falls well short horizontally. No tested distance resolves both axes.

**Direction for the next blockout.** Preserve the dominant muzzle, a long exposed forecastle, the deep keel against a strip of landscape and a tiered bridge receding into haze behind the crane. Keep the window rows readable between the hoists. Test yaw and camera height next, then compare moving the wheel and bridge aft with extending the foredeck. Judge the crane silhouette and spacing of the three muzzles independently. Check that the arrangement still works in a side view before committing to a longer hull.

### Barrels

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L01 | Near muzzle | 325,154 | 362,152 | Close | The large dark square underlip survives below the luminous mouth and the discharge clears the lip. The corners stand out between flare fragments. | Use the same muzzle station when changing the depth of the rim. |
| L02 | Middle muzzle | 267,224 | 297,190 | Close | A second bright square sits behind and lower in projection, with dark plating visible along the bottom. | Keep it on the middle parallel axis. Use the camera to control separation. |
| L03 | Far muzzle | 210,276 | 247,238 | Partial | The lower lip survives below a bright burst. Smoke and fragments obscure more of the rim than in the painting. | Keep the third plume centered on this opening through recoil. |
| L04 | Upper barrel skin | 487,205 | 484,188 | Close | Eleven iron sections form one broad, tiled box. Warm reflected flecks cross a cooler grey side face. | Retain a single centerline through all sections and preserve a dark boundary per segment. |
| L05 | Longitudinal seam | 466,224 | 468,198 | Close | A thin straight ledge separates the plated face from the dark underside all the way to the coils. | Check longeron termination against the bronze shoulder after changing barrel length. |
| L06 | Plate fasteners | 541,218 | 443,168 | Close | Small warm pins repeat near the upper and lower plate margins. They are finer than the bright sparks crossing them. | Keep the pins outside the .96-block opening. |
| L07 | Intermediate tube | 414,278 | 428,229 | Close | Reflected amber picks out the second tube against a dark lower plane. The strip brightens toward the flash. | Check neighboring silhouettes before changing the light spread. |
| L08 | Far barrel | 405,317 | 403,272 | Close | A strong dark lower strip remains visible between the flash and the far collar despite the compressed angle. | Keep the longest dark edge continuous through the mist. |

### Coils and recoil

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L09 | First transition | 672,281 | 620,265 | Close | A thick bronze transition wraps the square iron tube. Broad clipped corners carry separate shaded faces. | Retain the seat and the common internal opening when adjusting the outer profile. |
| L10 | Cyan ring pair | 702,302 | 642,279 | Close | Two slim cyan lines wrap the chamfered corners around three dark raised ribs. The edges are cleaner and brighter than painted. | Preserve separate emissive paths and four flat clamp faces. |
| L11 | Collar housing | 736,319 | 667,284 | Close | The center bronze housing has recessed-looking inset plates. Three housings separate and terminate two cyan pairs per bore. | Keep the housing independent of its neighboring coil and end seal. |
| L12 | Lower collar row | 660,354 | 522,336 | Close | Two pairs of bands repeat on each lower tube. The overlap hides some of their top surfaces. | Retain equal coil pitch on all three runs and verify the far row after exposure changes. |
| L13 | Near gold chamber | 814,342 | 763,324 | Partial | Square amber chambers carry pale patches across both faces. The patches are flatter and the rails darker than the painted translucent gold. | Keep the dark metal seals distinct from the continuous amber fill across all seven sleeves. Honey is a proposed medium. |
| L14 | Middle gold chamber | 750,373 | 688,347 | Partial | The middle run remains visible below the top barrel but a bank of steam masks its rear color and seam. | Keep the sleeve variation aligned with the ship and the guides attached to this receiver. |
| L15 | Far gold chamber | 663,392 | 611,366 | Close | The low orange strip is partly overlapped by the middle row and loses contrast toward the smoke. | Check the last joint against its own receiver in the overhead view. |
| L16 | Chamber edge | 826,364 | 781,345 | Partial | Dark metal separates the amber panels. The painted longitudinal edges catch more yellow light. | Check the full slide path against both end glands before assigning a recoil distance. |

### Receivers and mounting

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L17 | Receiver frame | 862,360 | 815,355 | Close | Nested gold and bronze steps narrow into the dark chest beside the wheel. The upper outside corner meets a tooth in projection. | Inspect the side gap with the gear isolated before increasing rim depth. |
| L18 | Breech housing | 904,348 | 808,311 | Obscured | The wheel and near sleeve hide the side fitting. Only the upper edge of the dark box is clear. | Keep the rear face accessible. There is no working loading aperture in this study. |
| L19 | Middle receiver | 791,399 | 737,374 | Close | The middle recess terminates in a stepped lip with a warm lower edge and a darker vertical border. | Keep this socket independent of the near guide in a rear section. |
| L20 | Far receiver | 706,410 | 662,400 | Close | The last sleeve ends in a small dark framed projection beneath the middle run. | Check the underside attachment when changing the width of the cradle. |
| L21 | Diagonal bed | 850,425 | 805,443 | Partial | A diagonal support appears in front of vapor beneath the chest. Overlap makes it hard to distinguish from the main frame. | Trace the inner knee to the platform separately from the outboard A-frame. |
| L22 | Vapor at the base | 789,450 | 749,424 | Close | Low warm vapor leaves openings around the supports. It is smoother and less grey than the original wisps. | Specify the vent source before tying this effect to a firing cycle. |
| L23 | Elevation wheel | 934,355 | 848,286 | Close | A coarse bronze arc rises above the breech with dark gaps between large rectangular teeth. | Keep the gear center aligned with the common pivot. A mating drive remains unspecified. |
| L24 | Spokes and web | 958,368 | 860,327 | Close | Thick spokes frame irregular triangular holes between the hub and toothed perimeter. Backlight shows through the upper gaps. | Confirm mesh engagement over a full cycle before connecting a drive. |
| L25 | Bearing cap | 994,409 | 880,362 | Close | A square dark boss and small warm corner bolts close the apex of the outer frame. | Separate the stationary bearing from the rotating member in a rig. |
| L26 | Shaft end | 1014,416 | 908,356 | Close | The axle projects past the cheek as a stepped rectangular block with a narrow collar. | Keep its outboard end clear of the hoist envelope. |
| L27 | A-frame | 962,447 | 879,427 | Close | Two heavy angled legs converge on the projecting cap. Reflected light separates their edges from the black wheel interior. | Retain both planted feet on the supporting shelf during elevation. |
| L28 | Base race | 930,474 | 894,472 | Close | The dark shelf under the feet has a narrow warm horizontal break and diagonal knees below. | Decide how the fixed outer supports would move before permitting traverse. |

### Crane and stores

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L29 | Far crane post | 816,270 | 839,275 | Close | A small fork joins the sagging chain above the far truss. The wheel hides the lower post. | Check the far sill from above whenever moving the gantry. |
| L30 | Near crane leg | 1105,332 | 1070,359 | Close | Two vertical chords frame open diagonals and horizontal ties. The wider lattice faces the camera. | Keep the post shoe outboard of all round bodies and teeth. |
| L31 | Bridge truss | 951,253 | 924,272 | Close | Two long chords and repeating triangles frame a visible lower lattice. Warm sky shines through the gaps. | Preserve continuous track contact under the bottom chord and the stops at both ends. |
| L32 | Overhanging cap | 1127,208 | 1088,233 | Close | The truss ends in a closed dark bronze box beyond the near upright. | Keep the trolley stop inboard of the closed end. |
| L33 | Upper chain | 907,237 | 922,250 | Close | Individual rectangular openings alternate with narrower links in a shallow sag between two raised posts. | Keep both posts in contact with the top chord. Check chain tension separately in animation. |
| L34 | Inner trolley | 933,284 | 990,272 | Close | The inner trolley sits above the windowed house. Its inset cover is in shadow under the truss. | Keep the brake and spreader clear of the outer carriage during travel. |
| L35 | Small suspended weight | 930,321 | 990,319 | Partial | The smaller suspended load overlaps the windows instead of clearing the gear against sky. Its square cap remains visible. | Preserve the compact load length and unlock its rigid retainers only for a handling pose. |
| L36 | Outer trolley | 1024,263 | 1042,257 | Close | The larger-looking outer carriage has a projecting gold cover with a dark recessed center beside the leg. | Keep the outer travel limit between the trolley and the upright. |
| L37 | Twin chains | 1030,302 | 1047,286 | Close | Two dark runs with small alternating links descend to the spreader. The thin anti-sway members sit behind them. | Test the eyes and straps as a connected assembly in a side view before any lifting animation. |
| L38 | Suspended load | 1036,347 | 1048,311 | Partial | The longer stepped load hangs beside the leg. Its two bands and square end are darker and less distinct against the tower. | Both eyes sit directly over their respective bands. The transit locks describe the static pose only. |
| L39 | Ready rack | 1079,489 | 1024,421 | Partial | Three upright rounds stand on the raised rack. The gold tips merge into the dark bridge and the bodies read as square columns. | Use the shelf for the scale study. Define a separate receiving tray and pickup sequence before moving the rounds. |
| L40 | Crane foot | 1134,510 | 1083,494 | Close | A dark boxed foot and diagonal brace meet the outer shelf at belt level. | Check both the sill and knee against the attachment plane after any adjustment to beam. |
| L41 | Aft stays | 1181,381 | 1112,308 | Partial | Fine slanting ties lead from the crane toward the mast and across the rear boom. They catch brighter light than the painted lines. | Keep the mast stay and separate boom stay attached at both ends. |

### Plating and services

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L42 | Forecastle lip | 448,482 | 431,483 | Close | The leading edge has a short projected block lip above successive dark setbacks. The cap is warmer than the original tip. | Keep the two leading courses clear of the forward pipe. |
| L43 | Guardrail | 573,457 | 524,437 | Close | Two continuous brown rails follow the changes in beam with posts rising at the turns. | Check the corner returns stay connected after altering the width profile. |
| L44 | Bronze gunwale | 611,494 | 548,463 | Close | Square ochre plates have dark rolled edges and a broad diagonal tone shift. The band sits in deeper shadow under the gun. | Keep its finish distinct from the brighter honey behind the seals. |
| L45 | Corner studs | 694,492 | 638,463 | Close | Small warm corner studs break the dark plate seams in pairs at the deck edge. | Keep the pin size below the width of a rail so it reads as hardware. |
| L46 | Embedded lamp | 758,499 | 737,469 | Close | Two bright diagonal grilles share one recessed bay below the flames, just inside the upper course. | Maintain both framed faces and room for access behind them. |
| L47 | Forward pipe | 593,550 | 625,491 | Close | A short copper run sits under the lip between square joints. The center coupling catches a narrow yellow highlight. | Verify the turn into the bow and preserve the forward inlet. |
| L48 | Lower lamp pair | 664,612 | 674,558 | Close | Two hot amber diamonds now occupy one plane within the lower dark step. | Keep the supporting seat continuous with the stepped plating. |
| L49 | Vertical ribs | 732,566 | 715,517 | Close | Narrow dark ribs descend under the warm band with a lighter edge against the recessed armor. | Keep pipe crossings outside the supporting members. |
| L50 | Service boxes | 851,513 | 794,477 | Close | Three framed brown doors with small offset latches sit together above the copper run. | Reserve outward clearance for each door beside the nearest riser. |
| L51 | Main return line | 852,556 | 819,554 | Close | The copper return crosses the recessed side through square bosses and meets a vertical riser at the bay boundary. | Trace each inlet into a future internal manifold before treating the system as functional. |
| L52 | Deck flame | 880,492 | 735,441 | Close | Two separate orange tips rise through low vapor behind the rail. The underlying grates are partially visible. | Treat these as furnace light in this shot. A damage event would need separate timing. |
| L53 | Caged side lamp | 1015,575 | 996,552 | Close | A diagonal metal cage encloses the small warm lamp on a dark bracket between ribs. | Keep the bracket independent of the passing return pipe. |
| L54 | Aft line | 1145,584 | 1183,542 | Close | A red line continues aft past warm joints and climbs at the stern riser, losing contrast in haze. | Retain the vertical branch at the final inlet and check its path around the lamp bracket. |
| L55 | Bilge steps | 858,657 | 828,660 | Close | Dark staggered courses and proud side plates pull inward to a deep lower hull. The shadow is strongest under the forward overhang. | Preserve the course depth when varying the faces and inspect from below. |
| L56 | Keel recess | 818,692 | 841,712 | Close | Small timber frames and dark louvers form a narrow recessed-looking strip inside the lowest steps. | The frames sit on the keel flank. Cutting a through vent would require a separate section. |

### Bridge and stern

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L57 | Bridge decks | 1054,403 | 1000,380 | Close | Six stacked levels step inward. The lower front sits behind the gear and the rear wall extends beyond the crane. The painted upper decks have denser rigging. | Reserve a stair or ladder route inside the pillars before assigning crew access. |
| L58 | Bridge windows | 1083,422 | 974,414 | Partial | Repeated window bays wrap the front and near wall. The lit squares are brighter and more regular than painted. | Preserve an open forward view from the lookout position. |
| L59 | Mast and yards | 1056,292 | 1005,293 | Partial | The dark mast is visible between the suspended loads but the small platform overlaps a yard and the truss. | Keep the rigging attachment below the upper yard. |
| L60 | Rear boom | 1180,344 | 1151,331 | Close | A narrow triangular lattice projects to the right through the smoke, with a single fine diagonal stay. | Keep the boom pivot and the crane track separate if adding a second hoist. |
| L61 | Secondary gun | 1197,475 | 1234,499 | Partial | The aft turret and paired tubes project above the ledge. Strong backlight hides the gun hood details. | Check all secondary arcs against the gallery and neighbors before assigning traverse. |
| L62 | Stern projection | 1264,525 | 1291,545 | Close | A small pale square opening now sits beneath a distinct thin projecting ledge, separated from the gun above. | Keep the opening in the transom brace clear of the ledge knee. |
| L63 | Stern taper | 1238,571 | 1254,588 | Partial | The extended hull steps up under the last gun platform. The final cutback is still more abrupt than the painted stern. | Retain the last supported gun platform when refining the tail. |
| L64 | Dark exhaust | 1212,185 | 1133,303 | Partial | A dark plume rises behind the boom. The mass is smaller and less turbulent than the cloud in the painting. | Tie the high plume to the bridge chimneys and the separate lower plumes to the stack mouths. |

## Image identity

The viewer checks these SHA-256 digests before pairing crops. Reinspect changed images before replacing their digests.

- `banner-skybattle.jpg` `41f1af29d37059a67d5eafbfb3ea273475de42b22940e94683fca8963b25f69a`
- `render-blender-skybattle.png` `ae16285ddb0258ceb402225cf768a10988d9382b66d4327d8fd47c179272d0fb`
- `concept-super-cannon.jpg` `6aa930ca0fe680e1d2c9ba2c488a8da56ccddfe5f5a63370b4b775900f7c8e1e`
- `render-blender-super-cannon.png` `d0dd3b3e41f474e6d1cc05520cb030e0b8a7e9814cf01a39b8637dd7ccae7807`
