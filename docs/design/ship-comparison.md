---
kind: reference
area: assets
status: current
last_verified: 2026-12-18
---

# Ship comparison by component

Compare the [numbered anatomy, construction and proposed roles](ship-anatomy.md) with the two finished stills. Run `just ship-audit` from the checkout to generate a local HTML report with both enlarged crops, the reference description, role and suggested test for every ID. The [audit skill](../../.agents/skills/concept-art-audit/SKILL.md) defines how to repeat the inspection.

[Skybattle](#skybattle) · [Leviathan](#leviathan) · [Mechanical findings](#mechanical-findings) · [Image identity](#image-identity)

## Reading the findings

Each point uses a 1344 × 756 grid from the upper left. Multiply the render coordinates by 10/7 for the 1920 × 1080 PNG. Points locate corresponding regions independently. For a missing feature the right point marks the expected location. For repeated effects it marks an example of the same type. Use context around the point to identify the part.

**Close** means the identifying visual features survive at shot scale. **Partial** means a difference changes the read. **Missing** means the defining cue is absent in the still. **Obscured** means the camera, light or an overlapping part prevents a confident comparison. Only the mechanical findings below record specific checks. The last column of each table gives proposed work. Visual similarity alone cannot validate a moving mechanism.

| Shot | Close | Partial | Missing | Obscured | Reviewed |
|---|---|---|---|---|---|
| Skybattle | 10 | 41 | 8 | 1 | 60 |
| Leviathan | 9 | 45 | 4 | 6 | 64 |

## Mechanical findings

Inspect [the scene generator](../../scripts/cinematic_ships.py) alongside the original [mechanical interpretation](ship-anatomy.md#mechanical-audit). Prioritize connections and motion before brightening or adding detail.

1. **Resolve the lifting path first (L34–L40).** In ship coordinates both hanging chains have X = 7. Their lateral offsets from each trolley are ±0.46. The two bands run around the drum at X = 6.13 and 7.87. There is no modeled connection from the chain ends to those bands. A central lifting eye with a bridle is one possible interpretation. Neither the painting nor the pose establishes a safe pickup, transfer or stowage sequence. Park the load before a firing shot unless the scene deliberately depicts an unsafe state.
2. **Protect the corrected battery (L01–L21, L23–L28).** The three parallel bores share a transverse pivot at X = 2 and Z = 8.3 with Y = −5.15, 0 and +5.15. Front and overhead inspection and 27 unobstructed sample rays support the fixed pose. Deliberate bore, barrel and jacket offsets failed the alignment check. Rays sample space and cannot prove full bore volume, sliding seals or moving clearance. Sweep elevation and recoil with the receiver, feet, wheel and hoists present. Account for the solid breech behind the modeled openings before proposing loading.
3. **Trace the drive (S18–S20, S29–S38).** The gear center distances between neighbors are 3.6 and 2.6 blocks, consistent with pitch radii 2.0, 1.6 and 1.0. The coupling leaves the middle wheel transversely. Both propellers turn around a longitudinal axis. The missing explanation is the right-angle transfer inside the casing. Disc clearance against the gear bank does not establish torque transfer, tooth engagement, lift or yaw control.
4. **Anchor effects to machinery (S09–S10, S51–S60, L22, L52, L64).** The siege funnel boxes center at X = 15, 21 and 30 with top Z = 11.76 before trim. The first smoke center is at X = 26 and Z = 16.6 over the bridge. There are also two pilot-house chimneys at X = 25 and 27, capped at Z = 16.54. The first puff spans both. This could plausibly be shared chimney exhaust. Choose which outlets are active and start a distinct wisp at each. The skyship shell encloses the static mesh with 0.45 blocks of radial margin. Four contacts and eight incoming heads are consistent with the still. Shield permission for the outgoing beam and the timing of residual ripples remain open.
5. **Distinguish materials from systems (S15–S16, S22, S48, L13–L16, L47–L54).** Brass rims should carry narrow specular edges, copper should form connected red runs, and the proposed honey fill should show broad patches of amber behind seals. The lower siege pipe is built in straight sections at Z = −1.07 while the separate upper manifolds center at Z = 1.77. No exposed vertical connection explains that gap. An internal route remains possible. Trace a section before committing to the plumbing.

### Additions to check in the render

- **Skybattle.** The windowed pilot house at S08, bright scuttles along the belt, repeated straight pipe below S16 and broad river bend draw attention away from stores and the exposed drive. Keep the added crew space if needed, but check the silhouette with the roof lowered and window emission muted.
- **Leviathan.** The paired secondary tubes at five stations per side, the large open galleries and the regularly spaced bank of six caged lamps all amplify less prominent reference cues. Check the traverse volume at the forward secondary station beside the gantry. Reduce the contrast of distant lamps before changing their count.

## Skybattle

[Original painting](../assets/concept/banner-skybattle.jpg) · [Numbered key](../assets/concept/anatomy/sky-key.jpg) · [Cycles still](../assets/concept/render-blender-skybattle.png)

**Composition.** The painted transom to foredeck spans roughly X = 80–732. The still runs about 110–850, a larger projected ship shifted right. The rear face of the accelerator sits about 48 grid pixels higher. The foreground gains size but the upper missile fan has less sky. Preserve the gun length and test a small camera reframe before changing hull dimensions.

**Light and distance.** The original has warm light between multiple mountain ridges, terraced snow, a broken cloud ceiling and fine tree silhouettes. The still has a broad tan valley, a clear river, high-contrast snow at right and long cloud bars. Restore alternating dark tree bands and sunlit mist toward the horizon. Separate the distant fleet from the missile trails. The large white field lines currently compete with the narrow cyan conductors.

### Stern and cargo

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S01 | Transom | 91,565 | 130,549 | Partial | The stepped end survives, but bright belt tiles dominate the dark projecting lip. | Extend the closing iron course around both corners and check against the cleat and shield. |
| S02 | Slotted end box | 80,571 | 121,534 | Missing | The end face under the post is solid. The reference has a row of black slots. | Recess a slotted box clear of the winch. Keep intake versus rope guide unresolved until its path is drawn. |
| S03 | Stern post | 80,514 | 113,462 | Close | Short copper upright and overhanging brass T read clearly, even across a shield line. | Keep the head outside the stores. Check a line can pass under it without striking the drum. |
| S04 | Quarterdeck | 158,534 | 147,499 | Partial | A thin flat apron replaces the broad rising timber terraces. | Build two walkable setbacks. Trace access from the winch to the cargo lane. |
| S05 | Crate stack | 159,493 | 181,488 | Partial | Cross-braced crates cluster at one height, brighter and more uniform than the staggered stack. | Break the skyline with one strapped upper crate and leave a lift path. |
| S06 | Brass chest | 225,480 | 197,483 | Missing | The yellow shapes are crate braces. No distinct latched gold chest stands out. | Seat a smaller framed locker beside the stack with lid clearance toward the aisle. |
| S07 | Red case | 231,504 | 171,497 | Missing | The little russet cargo cube has no clear counterpart among the tan boxes. | Reserve a removable bay beside the locker. Its color alone cannot establish contents. |
| S08 | Machinery bank | 286,480 | 299,451 | Partial | A taller lit cabin replaces the low grey bank and paired dark sockets. | Recess two connector faces below the vents and leave room to approach them. |
| S09 | Short funnels | 252,433 | 259,412 | Partial | Two tall straight stacks end in flat copper caps. The painting has unequal open throats. | Cut open mouths and step the collars. Trace each outlet above the roof. |
| S10 | Exhaust | 257,413 | 229,354 | Partial | A broad tan puff floats over the cabin where separate pale wisps rise in the painting. | Start a narrow plume at each open throat and check drift against the breech silhouette. |

### Hull and steering

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S11 | Deck edge | 321,518 | 343,486 | Partial | A thin gold stripe and regular fence replace several thick timber edges. | Carry a timber cap around each change of beam and check the rail feet sit on it. |
| S12 | Armor course | 301,545 | 297,521 | Close | Large charcoal squares and dark joints read well. The light square speckle repeats more often. | Keep plate size and vary finish across adjacent cells while leaving ports readable. |
| S13 | Brass belt | 265,584 | 291,564 | Partial | The belt wraps the stern but regularly spaced dark straps cut the gold into bright tiles. | Return the stripe through the corners. Check continuity in side view before adding straps. |
| S14 | Inspection ring | 235,563 | 269,537 | Missing | A gridded lamp occupies the area of the tiny hollow brass ring. | Give the inspection point a dark center and a reachable face away from the lamp. |
| S15 | Paired boxes | 366,562 | 357,502 | Partial | Two broad gold rims sit nearly flush. The source boxes stand proud on small necks. | Give both a projecting socket with a defined lower connection. |
| S16 | Pipe beneath boxes | 359,581 | 364,544 | Partial | A long straight copper line crosses the belt instead of looping locally under the pair. | Trace an elbow from each socket to one short shared return. Verify both ends meet. |
| S17 | Lower chine | 286,621 | 320,616 | Partial | The lower plating runs almost vertically to a long edge. The source cuts inward earlier. | Bring the shadow break up under the belt and check remaining volume around the trim drum. |
| S18 | Rudder blade | 171,687 | 219,660 | Close | The strapped brown fin projects below the stern. Its stock vanishes into shadow. | Expose the vertical bearing and sweep the blade past both trim positions before rigging. |
| S19 | Angled pod | 295,667 | 301,652 | Missing | The gap between rudder and horizontal drum is empty. No ribbed downturned nozzle appears. | Add a separate bracket only after checking the rudder envelope. Lift or vent duty remains uncertain. |
| S20 | Underbody drum | 389,642 | 416,627 | Partial | The dark tube and bands survive. The orange end and long blue inset are lost. | Separate the end cap from the side strip and show how the canister hangs from the keel. |

### Foredeck

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S21 | Service walkway | 438,484 | 432,459 | Partial | Thin rails survive but the broad weapon plinth pinches the dark passage beneath them. | Check a continuous crew route around the bed with a scale figure. |
| S22 | Copper header | 520,474 | 538,425 | Partial | The copper header blends into a nearly straight trim line above the gears. The raised bend is weak. | Lift the elbow above the rail and check both fittings clear the moving teeth. |
| S23 | Forward ports | 653,460 | 767,393 | Partial | Gold square ports repeat forward with overhead pipes. The source groups smaller dark plugs over a low return. | Group three sockets and follow their common connection around the bow step. |
| S24 | Bow taper | 695,436 | 821,401 | Partial | A longer straight side ends in a taller blunt stair. The painted stripe sweeps to a fine point. | Narrow the last courses in plan and retain space for the forward mount. |
| S25 | Bow projection | 714,493 | 831,445 | Missing | The dark lower bow ends cleanly without the little gold-ended shelf. | Add a supported bracket clear of the forward rotor. Keep docking duty provisional. |
| S26 | Raised chase gun | 555,400 | 605,399 | Partial | Low hood, orange base and narrow tube read, but the lead gun barely rises above its neighbors. | Raise its plinth and check a forward sightline over the next hood at minimum elevation. |
| S27 | Forward battery | 648,398 | 748,362 | Partial | Repeated parallel brass tubes share a similar height. The reference recedes in smaller tiers. | Separate each traverse envelope and test obstruction by rails, neighbors and main gun. |
| S28 | Foredeck rail | 732,385 | 836,343 | Partial | A heavy dark rail encloses the tip. The small pale handling fittings disappear. | Break the rail at a controlled handling point and show the tie-off beside it. |

### Propulsion

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S29 | Main gear | 487,532 | 485,500 | Close | Open brass teeth and hub read through a grey blade. The spokes look heavier and brighter. | Preserve the holes and check the 20-tooth wheel through a full mesh cycle. |
| S30 | Intermediate gears | 564,514 | 559,473 | Partial | The 16 and 10 tooth wheels recede in one level train. The far rim merges into the belt. | Check phase against both neighbors over rotation before changing center heights for the camera. |
| S31 | Outrigger | 509,542 | 509,514 | Obscured | The rotor and hub cover most of the square support. A diagonal reads more strongly than the horizontal beam. | Inspect the outrigger and coupling from above. Show where transverse drive turns into longitudinal thrust. |
| S32 | Bearing stack | 518,589 | 570,538 | Partial | Smooth concentric bands narrow to a dark boss. The stepped ribs of the reference are faint. | Separate the fixed housing from the moving hub and check axial space behind the blades. |
| S33 | Copper casing | 552,577 | 598,533 | Partial | Orange hatch squares replace the layered red-brown end blocks and small recessed bolts. | Lower the orange value and step the hatches outside the bearing seat. |
| S34 | Brass saddle | 587,563 | 620,498 | Partial | Bright striped top plates sit over a rounded gold center. The reference saddle wraps down the sides. | Carry the stepped band down to the plug without sealing the access panel. |
| S35 | Square access plug | 593,582 | 628,532 | Close | A dark square sits inside a gold frame. The finer inner lip is shallow. | Keep the plug removable outward and verify tool clearance with the rotor stopped. |
| S36 | Aft propeller | 465,620 | 534,546 | Partial | Four narrow straight grey arms meet a gold disk. Broad stepped paddles and copper hub are subdued. | Widen the tips and rerun the swept-disc check against the gearbox and hull. |
| S37 | Forward propeller | 644,547 | 662,512 | Partial | A second slender cross is visible against the hull. The far blade loses its edge in shadow. | Check coaxial placement and blade pitch from the end before assigning rotation direction. |
| S38 | Lower casing shadow | 529,623 | 600,564 | Partial | The lower shell stays warm brown down to its edge. The source has a deeper black undercut. | Narrow the reflected highlight to separate stationary casing from the shaft in silhouette. |

### Accelerator

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S39 | Foundation | 399,453 | 444,430 | Partial | A flat black slab with a red seam replaces layered, staggered red and black feet. | Carry the support down onto deck beams and keep the service passage open. |
| S40 | Cheek brace | 441,423 | 418,390 | Partial | A narrow diagonal and solid copper panel replace the broad stepped triangle. | Show a direct brace from bed to pivot on both sides and check elevation clearance. |
| S41 | Trunnion | 475,387 | 461,365 | Partial | The square reads as black inside gold, reversing the source's small gold center in a dark cheek. | Expose the axle end and align both bearing centers to the accelerator pivot. |
| S42 | Vertical instrument | 472,418 | 460,405 | Partial | One bright white stripe crosses copper ladder bars. The two thin cyan scales merge. | Split the channels inside a shadowed frame and check readability at shot size. |
| S43 | Rear face | 320,402 | 325,354 | Close | Dark nested disks surround a cyan center. Bloom rounds the square and enlarges it. | Reduce core spill until corners read. Keep the luminous rear face distinct from the firing end. |
| S44 | Breech bands | 353,395 | 377,346 | Close | Thick faceted gold bands bracket a dark receiver. The side keys are more prominent. | Retain the band spacing and check the latch has a clear withdrawal direction. |
| S45 | Crown plumbing | 404,332 | 386,299 | Partial | Four capped junctions are visible above a short copper strip. A continuous bent return is hard to follow. | Connect both ends over the crown and trace clearance at full tilt. |
| S46 | Guide rail | 433,354 | 403,346 | Partial | A grey bar has bright square latches. The blue thread runs above it with a wide dark gap. | Seat the conductor in a shallow channel and keep the keys outside its run. |
| S47 | Field collars | 554,336 | 555,307 | Close | Gold polygons repeat with convincing foreshortening. Their shaded faces turn brown near the tip. | Keep the pitch consistent in model space and recover narrow warm edge highlights. |
| S48 | Copper windings | 528,338 | 537,321 | Missing | Dark bays contain bright horizontal strips and isolated copper edges. The repeated red rib bundles are absent. | Fit grouped windings between collars with a break for the conductor and check at delivery scale. |
| S49 | Luminous bus | 556,350 | 554,324 | Close | Aligned cyan dashes read through successive bays. More parallel tracks show than in the source. | Follow one track across the joints and preserve its continuity behind each band. |
| S50 | Terminal collar | 697,295 | 739,274 | Partial | The end reads as a dark disk with sparse glints. Its gold lip blends into the last winding. | Separate the terminal rim and check its center against the beam axis. |

### Field and salvo

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| S51 | Muzzle scatter | 724,288 | 758,274 | Partial | Small blue dots and a few long spokes surround a clean beam exit. The source has a broad white burst. | Build a denser square spray at the mouth while retaining a visible rim. |
| S52 | Beam | 842,248 | 845,255 | Partial | A straight white bar reaches the target. Fine blue parallel filaments merge into its halo. | Separate the core and corona. Specify how outgoing fire crosses the field before depicting a gate. |
| S53 | Wave fronts | 864,256 | 871,262 | Partial | Clean complete hoops float on the beam. The reference mixes broken arcs, squares and faint echoes. | Keep each normal on the beam axis and let older fronts thin and fragment. |
| S54 | Shield rim | 300,179 | 312,147 | Close | The blue limb wraps past the stern and leaves the frame. The crown is higher in the shot. | The static fit reserves 0.45 blocks beyond the furthest vertex. Repeat after moving any fitting. |
| S55 | Cell pattern | 209,256 | 201,251 | Partial | Large bright cells retain hard edges near the limb and several cross machinery. The painting fades faster inward. | Fade by viewing angle and verify the deck stays readable through the field. |
| S56 | Impact rings | 721,630 | 1038,608 | Partial | Thin smooth loops enclose long sparse sparks. The original has broken blue steps and a compact hot center. | Keep the four contacts on the shell and concentrate sparks at each head. |
| S57 | Residual ripple | 807,524 | 1014,333 | Missing | The nearest small ring still has a live hot trail. No distinct cooling echo is legible. | Give a spent hit its own fading phase and remove the incoming head after contact. |
| S58 | Incoming round | 899,345 | 1135,409 | Partial | The approaching shape is a dark capsule with a pink tail. The stepped nose and tiny fins disappear. | Align fins with the path tangent and keep the eight approaching heads outside the shell. |
| S59 | Exhaust and wake | 1042,438 | 1197,480 | Partial | Bright beads turn abruptly into tightly packed grey blocks. The source wake spreads and warms in haze. | Increase spread with trail age and keep the fresh glowing section immediately behind each round. |
| S60 | Target impact | 1084,179 | 1104,208 | Partial | White sparks meet the ship, but several launch trails cross the impact. The dark chips and blue disk merge. | Separate the launch points from the hit and check beam termination on a target surface. |

## Leviathan

[Original painting](../assets/concept/concept-super-cannon.jpg) · [Numbered key](../assets/concept/anatomy/siege-key.jpg) · [Cycles still](../assets/concept/render-blender-super-cannon.png)

**Composition.** The near lip projects near 391,132 versus 325,154 in the painting. The far lip is also farther right. The gun reads higher and the painted clearance below the keel shrinks to about 30 grid pixels in the still. Recover more lower sky, show the submerged-looking armor steps and let the rear tower recede without staggering the barrels.

**Light and distance.** In the painting orange light grazes the barrel undersides, fragments catch the shock fronts, and warm mist separates crane, bridge and exhaust. In the still the hottest areas are the mouths, rings and a bright gap behind the inner trolley. Reduce that isolated glare, light the undersides locally and carry cooler cloud shadow behind the gold chambers. Restore the low snow shelves and distant ridges below the two escorts.

### Barrels

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L01 | Near muzzle | 325,154 | 391,132 | Partial | The near square lip reads cream all the way to the edge. The source keeps a dark underside around the white opening. | Retain the shared muzzle station. Mask the flash for one view to check recess depth and edge contrast. |
| L02 | Middle muzzle | 267,224 | 318,178 | Close | The second square is distinct behind the near flash and appears lower as painted. | Keep its axis level with both neighbors. Check separation by moving the camera alone. |
| L03 | Far muzzle | 210,276 | 249,218 | Partial | The smallest mouth is visible but its lower corner washes gold into the plume. | Restore the dark lower edge and verify that its plume starts inside its own opening. |
| L04 | Upper barrel skin | 487,205 | 493,157 | Close | Long square iron sections repeat in perspective. The exposed side is cooler and lighter than the smoky brown reference. | Keep the eleven segment boundaries and check the jacket against the continuous bore. |
| L05 | Longitudinal seam | 466,224 | 476,177 | Partial | The lower edge becomes a single dark underside. The painting separates a narrow lengthwise ledge from the row below. | Catch light on the longeron and inspect its termination at the first coil. |
| L06 | Plate fasteners | 541,218 | 536,174 | Close | Panel borders and small corner pins survive. A large lower dot repeats more regularly than the reference pairs. | Pair the keys across joints and keep their heads out of the interior opening. |
| L07 | Intermediate tube | 414,278 | 459,227 | Partial | The middle tube has a blue-grey face under sparse orange streaks. The painting carries a continuous warm strip. | Add grazing flash light to this face and preserve the dark underside between bores. |
| L08 | Far barrel | 405,317 | 420,271 | Partial | The far shaft is mostly a black strip. The source separates plate edges with a thin reflected band below. | Lift the lower edge locally and inspect the whole run without fire to exclude occlusion. |

### Coils and recoil

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L09 | First transition | 672,281 | 665,233 | Partial | A bright round ring meets the square iron almost immediately. The boxed bronze shoulder is too thin to read. | Insert a readable square-to-faceted seat around the same centerline and check the opening. |
| L10 | Cyan ring pair | 702,302 | 698,250 | Partial | Paired hoops survive but approach white and merge across narrow gaps. The painting retains blue edges and a dark spacer. | Reduce spill and resolve both rings around a nonluminous spacer at final size. |
| L11 | Collar housing | 736,319 | 742,261 | Partial | Segmented brass and grey ribs alternate. The source has a thicker bronze frame with inset panels. | Deepen the clamp seats and retain space between adjacent coil jackets. |
| L12 | Lower collar row | 660,354 | 555,299 | Close | The lower pairs track the other runs and compress with distance. The darkest intervals still separate them. | Retain identical module order on all three axes and check after changing bloom. |
| L13 | Near gold chamber | 814,342 | 827,292 | Partial | The near sleeve reads as speckled beige tiles. The painting has broad luminous honey-yellow pools below a thin rim. | Use larger irregular amber regions and distinct metal seals. Honey is a design inference. Test sliding clearance separately. |
| L14 | Middle gold chamber | 750,373 | 749,315 | Partial | The middle sleeve repeats the same bright motif despite shade from above. The reference has deeper orange facets. | Shade this run through occlusion and check that its guides belong to the middle receiver. |
| L15 | Far gold chamber | 663,392 | 664,342 | Partial | The lowest gold run is almost as exposed and sharp as the others. The painted end recedes into smoke. | Soften the far value with haze while retaining a traceable connection to its own socket. |
| L16 | Chamber edge | 826,364 | 827,312 | Partial | Dark corner rails and transverse seams interrupt the surface. A bright fine edge leads the eye in the original. | Light one continuous guide and confirm it clears the gland along the intended stroke. |

### Receivers and mounting

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L17 | Receiver frame | 862,360 | 875,307 | Obscured | The near frame disappears against the wheel teeth after one narrow gold step. Several nested rims show in the painting. | Inspect the seal and receiver from the opposite side before enlarging either. Check the rotating wheel envelope. |
| L18 | Breech housing | 904,348 | 865,268 | Partial | The black housing is visible as a plain flat wall. The stepped roof and small vertical fitting disappear. | Break up the roof and reserve access behind each breech before defining a loading cycle. |
| L19 | Middle receiver | 791,399 | 793,335 | Partial | The middle recess reads as a dark slot over a gold shelf. The reference has a clear doubled square border. | Expose the lower frame and check its rear face lines up with a loading position. |
| L20 | Far receiver | 706,410 | 715,353 | Partial | A small gold ledge floats above smoke where a dark stepped projection anchors the far unit. | Show the last support below the frame and verify attachment to the shared housing from below. |
| L21 | Diagonal bed | 850,425 | 811,362 | Obscured | Smoke hides the lower center while the outer A-frame reads strongly. The painted inner diagonals are distinct. | Inspect a section from receiver to turntable. Outer carriage legs alone cannot establish a central load path. |
| L22 | Vapor at the base | 789,450 | 809,385 | Partial | One smooth peach cloud covers the base. The original has several cooler strands between supports. | Localize the source near a vent, leave gaps for the bed and avoid implying a leak without evidence. |
| L23 | Elevation wheel | 934,355 | 919,245 | Close | A large toothed bronze arc clears the dark roof visually. The rim is blockier and brighter than painted. | Keep the center at the trunnion and identify a mating drive before animating elevation. |
| L24 | Spokes and web | 958,368 | 931,279 | Partial | Heavy regular spokes close most of the gaps against the breech. The reference leaves slivers of sky through the web. | Inspect the web against a plain background and check hub-to-rim continuity before thinning it. |
| L25 | Bearing cap | 994,409 | 954,312 | Close | A dark square cap with four bright pins sits at the apex of the frame, as in the source silhouette. | Keep the cap centered through elevation and distinguish the stationary bearing from the rotating member. |
| L26 | Shaft end | 1014,416 | 969,315 | Partial | The axle ends in a nearly flush bolted plate. The painted square stub projects well past its cheek. | Extend a stepped boss only after checking clearance to the nearby hoist and support. |
| L27 | A-frame | 962,447 | 954,388 | Close | Both thick legs converge at the axle. Their outside edge is darker than the thin warm source bevel. | Retain two planted feet on the sponson and sweep the cradle between cheeks. |
| L28 | Base race | 930,474 | 942,438 | Partial | One flat shelf spans the feet. The source has a stepped horizontal race below the legs. | Show the bearing layers and decide whether the bed turns. The fixed outer legs would need to follow any traverse. |

### Crane and stores

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L29 | Far crane post | 816,270 | 757,239 | Obscured | A single post tip appears over the collars. The fork and lower supports disappear behind the tubes and glare. | Inspect the far leg from above and check its sill rests on the hull extension. |
| L30 | Near crane leg | 1105,332 | 1029,329 | Partial | Paired uprights survive as a narrow bright strip with sparse dark diagonals. The painting shows a deeper open lattice. | Open the viewing angle on the cross ties without moving the foot into the ammunition envelope. |
| L31 | Bridge truss | 951,253 | 906,201 | Partial | One row of large triangles spans two bars. The reference has denser cross bracing and a visible lower face. | Close the underside with transverse ties while leaving a continuous trolley track. |
| L32 | Overhanging cap | 1127,208 | 1032,163 | Partial | Two horizontal flanges project separately beyond the post. The reference joins them into a boxed tip. | Add an end plate and a visible travel stop before the trolley can overrun. |
| L33 | Upper chain | 907,237 | 890,176 | Partial | The top span looks like one dark segmented cable. Individual hanging link openings disappear. | Separate links at the crest and verify sag stays above the moving carriages. |
| L34 | Inner trolley | 933,284 | 826,249 | Obscured | The inner carriage aligns with a bright patch behind the truss. The inset cover loses its border. | Check the wheel or shoe contact from underneath and separate the cover from the glare. |
| L35 | Small suspended weight | 930,321 | 826,266 | Obscured | Only short chain ends show above the housing. Both modeled loads are identical drums despite the smaller painted silhouette. | Inspect end-on foreshortening before changing load type. Check clearance over the breech during travel. |
| L36 | Outer trolley | 1024,263 | 971,207 | Partial | The outer dark box has a flat brass plaque where the painting shows a deep inset face. | Recess the cover and limit travel before either chain reaches the near leg. |
| L37 | Twin chains | 1030,302 | 974,229 | Partial | Twin vertical chains read as solid beads. Their lower ends go to the middle of the drum, away from the sling bands. | Provide a visible attachment or spreader connecting each chain to the slings. Check in plan and under tension. |
| L38 | Suspended load | 1036,347 | 982,259 | Partial | A brown horizontal drum merges with the gear edge. The source separates a gold end and two dark straps. | Expose the end cap, secure the load for the firing pose and check travel against the gear. |
| L39 | Ready rack | 1079,489 | 1002,411 | Obscured | The leg and smoke hide the rack. The model places two rounds per side while three pointed profiles appear together in the art. | Inspect from the deck before choosing capacity. Trace a pickup route to a receiving tray and keep recoil clear. |
| L40 | Crane foot | 1134,510 | 1040,436 | Partial | A narrow diagonal lands on a projecting shelf. A deeper stepped shoe surrounds the painted foot. | Show the sill and knee meeting the plated hull and check the foot against both shell rows. |
| L41 | Aft stays | 1181,381 | 1046,279 | Partial | A fine bright line runs toward the mast. The source has faint dark diagonals beneath a rear lattice. | Trace each stay to its anchor. A mast tie cannot establish support for a separate boom. |

### Plating and services

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L42 | Forecastle lip | 448,482 | 467,441 | Partial | A bright cap projects above a dark stair, with less dark mass at the tip than the painted double course. | Carry a second dark lip under the cap and keep the leading edge clear of the pipe. |
| L43 | Guardrail | 573,457 | 550,393 | Partial | The rail breaks into short repeated T shapes. The painting has continuous paired bars turning the corners. | Join the free ends around setbacks and reserve intentional openings for access. |
| L44 | Bronze gunwale | 611,494 | 595,417 | Partial | Dark mottled squares step around the deck. The original has broad ochre plates with a quieter diagonal sheen. | Keep the corner returns, reduce texture repetition and distinguish the cap from the honey material. |
| L45 | Corner studs | 694,492 | 679,418 | Partial | Irregular bright speckles compete with seams. The paired corner dots are hard to isolate. | Place fastener pairs at consistent plate margins and check visibility after downsampling. |
| L46 | Embedded lamp | 758,499 | 736,440 | Partial | A small gridded square sits below the cap. The art embeds two diamonds directly in the belt. | Seat a paired grille flush with the course and check it avoids the valve behind it. |
| L47 | Forward pipe | 593,550 | 643,447 | Partial | A long bright red run projects with large gold joints. The source tucks a short section into shadow. | Recess the exposed run and trace its turn into the bow manifold. |
| L48 | Lower lamp pair | 664,612 | 687,526 | Partial | Two cream lights turn a corner with square grids. The painted pair shares a face with diagonal bars. | Set them side by side under one ledge and preserve a common service recess. |
| L49 | Vertical ribs | 732,566 | 744,471 | Partial | Dark vertical members blend with bright fittings. The painted recesses form a clearer rhythm below the belt. | Expose the rib edges and check where the continuous pipe crosses the supports. |
| L50 | Service boxes | 851,513 | 822,448 | Missing | One square valve and a lamp occupy the bay. The row of framed service doors is absent. | Reserve a recess with outward opening panels clear of the riser and the crew route. |
| L51 | Main return line | 852,556 | 899,520 | Partial | A red horizontal pipe crosses repeated gold couplings. The painted end rises toward the doors. | Connect the lower run to a visible riser and follow both ends into named fittings. |
| L52 | Deck flame | 880,492 | 849,405 | Missing | The smoke has a warm tint but neither small flame tip reads above the rail. Grates supply light in the model. | Decide whether this is furnace light or damage. Anchor any visible tongues to the chosen source. |
| L53 | Caged side lamp | 1015,575 | 1038,524 | Close | A bright diagonal cage stands off the dark hull. It repeats more evenly than the single painted accent. | Keep the cage depth and check the bracket can be removed without disturbing the pipe. |
| L54 | Aft line | 1145,584 | 1149,541 | Partial | The long red line stays level past each lamp. The reference steps around vertical hardware. | Route the bends around brackets and show the aft termination before the taper. |
| L55 | Bilge steps | 858,657 | 866,639 | Close | Dark courses step inward to a deep keel. The long horizontal rows are more regular than the interlocked painting. | Preserve the depth and vary a few seams without creating unsupported ledges. |
| L56 | Keel recess | 818,692 | 870,700 | Missing | The bottom is a solid dark point. No recessed brown frames or underside channel read. | Inspect from below and add a framed recess without cutting the keel spine. Vent duty is uncertain. |

### Bridge and stern

| ID | Part | Art | Render | Result | Comparison | Mechanical or visual follow-up |
|---|---|---|---|---|---|---|
| L57 | Bridge decks | 1054,403 | 1078,340 | Partial | Open rectangular galleries repeat at uniform width. The original tiers draw inward toward the mast. | Step the upper platforms back and trace access between levels inside the pillars. |
| L58 | Bridge windows | 1083,422 | 1062,355 | Partial | Rows of identical white grids dominate the bridge. The source mixes dim orange slots with dark windows. | Vary occupancy by room and maintain a forward lookout past the crane. |
| L59 | Mast and yards | 1056,292 | 1059,253 | Partial | One strong crossbar reads against the plume. The finer upper platform and multiple yards merge into the roof. | Expose the upper silhouette and check the stay lands on the mast clear of the yard ends. |
| L60 | Rear boom | 1180,344 | 1131,286 | Missing | Open sky sits behind the bridge where a thin rear lattice crosses the smoke. A stay is the only nearby line. | Resolve a separate support and pivot before adding an auxiliary hoist. Its duty is unconfirmed. |
| L61 | Secondary gun | 1197,475 | 1150,425 | Partial | Several long paired tubes project from dark boxes. A single smaller hood and short tube dominate the painted stern. | Reduce overlap in projection and test each traverse sector against adjacent mounts and bridge. |
| L62 | Stern projection | 1264,525 | 1243,441 | Partial | Repeated dark gun ends dominate the tip. The pale square opening beneath the extension is lost. | Separate the structural ledge from the weapons and show a recessed opening before assigning a role. |
| L63 | Stern taper | 1238,571 | 1188,553 | Partial | The side ends in a short dark stair with hard contrast. The painted afterbody continues farther into haze. | Lengthen the visible taper through framing first and check support for the last turret in plan. |
| L64 | Dark exhaust | 1212,185 | 1147,218 | Partial | A small diffuse brown patch climbs from the tower area. The painted plume is darker and spreads beyond the crane. | Distinguish bridge chimney exhaust from lower funnel smoke and confirm a common wind direction. |

## Image identity

The viewer checks these SHA-256 digests before pairing crops. Reinspect changed images before replacing their digests.

- `banner-skybattle.jpg` `41f1af29d37059a67d5eafbfb3ea273475de42b22940e94683fca8963b25f69a`
- `render-blender-skybattle.png` `18f02a80151302c0b3ccbeca89bc73b31cba22fc9ba86c2d9cb2333bad312148`
- `concept-super-cannon.jpg` `6aa930ca0fe680e1d2c9ba2c488a8da56ccddfe5f5a63370b4b775900f7c8e1e`
- `render-blender-super-cannon.png` `0ab423cba14a9e64ff5b536588e839bb84450c476e29641a60359d1584c4b1ef`
