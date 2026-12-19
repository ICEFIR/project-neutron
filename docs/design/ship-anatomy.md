---
kind: design
area: assets
status: draft
last_verified: 2026-12-18
---

# Ship anatomy and operating roles

[Compare every numbered component with the Cycles stills](ship-comparison.md).

Use the original [Skybattle](../assets/concept/banner-skybattle.jpg) and [Super Cannon](../assets/concept/concept-super-cannon.jpg) paintings as the shape references. The [machine sheet](../assets/concept/concept-blocks-sheet.jpg) clarifies the honey, pipe and coil materials. The [turret sheet](../assets/concept/concept-naval-turrets-sheet.jpg) shows how smaller guns use similar bearings, collars, feed rails and dark bores. Follow the [weapons design](vision.md), [fleet roles](world-and-gameloop.md) and [material palette](assets-and-models.md) for interpretation.

[Skybattle](#skybattle) · [Leviathan siege ship](#leviathan-siege-ship) · [Mechanical audit](#mechanical-audit) · [Material interpretation](#material-interpretation) · [Review sequence](#review-sequence)

## Reading the drawings

Use the [Skybattle key](../assets/concept/anatomy/sky-key.jpg) for S01–S60 and the [Leviathan key](../assets/concept/anatomy/siege-key.jpg) for L01–L64. Open each key at full size to follow the white dots. The unmarked close-ups below retain the underlying detail. Use the table for precise sampling. The S54 key locates the rim region. The revised point seven pixels lower is on the cyan edge. For S46 sample seven pixels above its old dot to reach the guide light.

The visual column records what survives enlargement. The function column proposes how to build, operate or animate it. Exact interiors, crew numbers, faction ownership, pressures, fuel and ammunition types cannot be read from the images. Repeated fittings share an entry. Coordinates give a point on the original 1344 × 756 image, measured from the upper left. Each crop is enlarged twofold from the source. Enlargement preserves the existing evidence and cannot recover hidden detail.

| Class | Suggested construction | What survives at distance |
|---|---|---|
| Block | Full structural cells, stairs and slabs. Keep the large steps. | Hull profile, deck levels and armor belt |
| Module | One functional placement or a connected run. Use several cuboids inside its footprint. | The outline, recesses and attachment points |
| Moving | A rigid part with its own pivot or slide inside a reserved envelope. | Motion, major teeth, clearances and shafts |
| Fine | Fractional geometry on its parent. Aim for 1/4 to 1/16 block, with 1/32 reserved for close work. | Merge into larger shapes as the camera recedes |
| Surface | Pixel material, UV layout, roughness or emission. | Color breaks and broad highlights |
| Effect | Light, particles, volume, transparent surface or trail driven by an event. | Direction, timing and intensity |

These are modeling recommendations. A painted seam may indicate a whole block, an inset panel or simply a brush mark. Measure repeated plates locally. Perspective makes the near and far ends of the same ship poor rulers for each other.

## Skybattle

![Skybattle reference](../assets/concept/banner-skybattle.jpg)

### Mission and layout

The [beam battlecruiser and battleship](ship-comparison.md#beam-fleet) share this hull family. The 13-block battlecruiser is the reference build. The 15-block battleship adds sixteen missile cells and a heavier accelerator as a separate design. The painting suggests a shielded, forward-firing escort. The narrow bow points right toward a distant opponent. The broad flat stern, cargo and exhaust are at left. The camera sees the deck and one flank. A single large weapon occupies the centerline while smaller forward guns have clear lanes below it. The ship could cover a convoy crossing a valley, hold a firing corridor or force an attacker to spend missiles against the dome. Its profile fits the Resonant Order's beam and shield doctrine. No insignia confirms that assignment.

The silhouette has three long lines. The timber deck rises gently toward a fine bow, the brass stripe follows the stepped hull, and the bright rail above climbs toward the target. The propulsion assembly hangs below and outside the hull, leaving a dark gap under the gears. The aft machinery is squat enough to keep the circular rear of the weapon visible. Preserve those gaps before adding small fittings.

![Stern to bow with the entire main gun, deck and underslung drive](../assets/concept/anatomy/sky-profile.jpg)

![Skybattle detail key S01 through S60](../assets/concept/anatomy/sky-key.jpg)

### Hull, stern and deck

![Timber steps, crates, service fittings, stacks and rudder](../assets/concept/anatomy/sky-stern.jpg)
![Deck battery, increasingly fine rails, ports and tapered stem](../assets/concept/anatomy/sky-bow.jpg)

| ID | Point | Assembly | Class | Visible evidence | Proposed function and treatment |
|---|---|---|---|---|---|
| S01 | 91,565 | Transom | Block | Blunt stepped iron end with a dark projecting lip. | Closes the aft structure. Return the plate rows around both corners. |
| S02 | 80,571 | Slotted end box | Module | Several black vertical gaps under the post. | Possible intake or fairlead. Recess the slots and leave the duct destination unspecified. |
| S03 | 80,514 | Stern post | Fine | Red upright with a short horizontal brass head. | A cleat, signal or handling fitting is plausible. Give the head a true overhang. |
| S04 | 158,534 | Quarterdeck | Block | Dark timber steps spread toward the middle of the hull. | Raised cargo platform. Vary the footprint by course and run planks lengthwise. |
| S05 | 159,493 | Crate stack | Module | Small framed brown boxes above a low fence. | Removable stores. Give boxes straps, lids and slightly different heights. |
| S06 | 225,480 | Brass chest | Module | Yellow framed box with a bright latch among dark stores. | A candidate tool or spares locker. Keep its latch on the accessible face. |
| S07 | 231,504 | Red case | Module | A single russet cube breaks up the wood. | Removable cargo. The color alone does not identify explosives. |
| S08 | 286,480 | Machinery bank | Module | Low grey panel row behind cargo with two small dark sockets. | Proposed local service station. Leave working space in front of the sockets. |
| S09 | 252,433 | Short funnels | Module | A foreground outlet with a stepped seat, a taller banded stack and a second group behind the aisle rise at different heights. | Vent the machinery space. Use hollow tops, collars and independent outlets. |
| S10 | 257,413 | Exhaust | Effect | Pale wisps disperse behind the gun. | Steam or exhaust. Let wind carry plumes aft without covering the breech. |
| S11 | 321,518 | Deck edge | Fine | Thin alternating dark and warm horizontal wood layers. | Cap exposed hull plates with half slabs and an overhanging lip. |
| S12 | 301,545 | Armor course | Block | Large charcoal squares with sparse corner dots. | Primary shell. Keep faces broad and reserve real recesses for equipment. |
| S13 | 265,584 | Brass belt | Block | One continuous gold course steps around the widening stern. | Visual waterline and structural trim. Follow each hull setback without gaps. |
| S14 | 235,563 | Inspection ring | Fine | Tiny gold rim around a black center. | Small port or fastener. Model the rim only for a near view. |
| S15 | 366,562 | Paired boxes | Module | Two square housings sit proud of the side above a short pipe. | Possible paired service valves. Embed a dark socket in each face. |
| S16 | 359,581 | Pipe beneath boxes | Fine | Narrow red line with short returns and lighter joints. | Bridge the paired housings. Use discrete elbows and wider couplers. |
| S17 | 286,621 | Lower chine | Block | Dark inward steps below the gold band leave a shadow under the stern. | Taper the hull to house machinery while keeping the deck broad. |
| S18 | 171,687 | Rudder blade | Moving | Deep brown rectangular fin with dark straps and an exposed hinge line. | Possible yaw surface. Pivot on the vertical stock and clear the trim pods. |
| S19 | 295,667 | Angled pod | Moving | Short dark ribbed cylinder points down and aft. | A trim thruster or vent is plausible. Keep its mount separate until confirmed. |
| S20 | 389,642 | Underbody drum | Module | Long dark canister with bright bands, muted blue-grey strip and orange end. | Possible auxiliary drive or reservoir. Retain the bands and end cap without inventing plumbing. |
| S21 | 438,484 | Service walkway | Fine | Long dark slot framed by posts and a thin handrail. | Crew access around the weapon base. Keep it open between stanchions. |
| S22 | 520,474 | Copper header | Module | An elbow climbs from a brass box and turns down beside the gears. | Candidate lubricant or coolant manifold. Preserve its bends and clamped ends. |
| S23 | 653,460 | Forward ports | Module | Repeat of the stern housings over a short copper return. | Forward service points. Repeat the fitting family at smaller projected scale. |
| S24 | 695,436 | Bow taper | Block | The gold course climbs under a narrowing dark edge. | Reduce beam and depth toward a fine stem. Preserve the long clear foredeck. |
| S25 | 714,493 | Bow projection | Module | Small brass-ended bracket beneath the nose. | Possible docking or trim fitting. Avoid assigning a weapon without a visible bore. |
| S26 | 555,400 | Raised chase gun | Moving | Dark low turret on a stepped square plinth with a brass cheek and narrow tube. | Limited forward defense. Separate yaw, barrel and fixed base. Check fire beneath the main beam. |
| S27 | 648,398 | Forward battery | Moving | A lower hood and a sequence of thinner tubes toward the bow. | Cover the forward arc. Stagger heights to prevent mutual obstruction. |
| S28 | 732,385 | Foredeck rail | Fine | Discontinuous thin railing and small pale fittings at the tip. | Guard the perimeter and leave a handling gap at the end. |

### Exposed propulsion

![Open gears and paired propellers around a brass and copper nacelle](../assets/concept/anatomy/sky-motor.jpg)

| ID | Point | Assembly | Class | Visible evidence | Proposed function and treatment |
|---|---|---|---|---|---|
| S29 | 487,532 | Main gear | Moving | Large open brass wheel with rectangular teeth, dark hub and visible spokes. | Transfer shaft torque to the outboard drive. Preserve gaps between spokes. |
| S30 | 564,514 | Intermediate gears | Moving | Smaller overlapping wheels climb toward the bow. | A reduction train is plausible. Verify pitch, center distances and alternating directions before animation. |
| S31 | 509,542 | Outrigger | Block | Dark square beams run out from the hull behind the propeller. | Carry nacelle mass and thrust into the hull. Keep them behind the blade sweep. |
| S32 | 518,589 | Bearing stack | Moving | Several concentric, stepped iron rings narrow toward the aft propeller. | Support the shaft. Rotate the hub inside fixed bearing covers. |
| S33 | 552,577 | Copper casing | Module | Red-brown layered end housings with raised square plugs. | Removable service covers. Use actual overlapping edges and a few bright screw heads. |
| S34 | 587,563 | Gold-faced saddle | Module | Broad gold band steps over the middle of the engine. | Clamp the casing. Give its crown a second narrower step. |
| S35 | 593,582 | Square access plug | Fine | Black square recess within nested gold frames. | Maintenance socket. Carry its silhouette from medium distance and paint the tiny center pin. |
| S36 | 465,620 | Aft propeller | Moving | Four broad grey paddles with stair-stepped tips and a copper hub. | Axial propulsion. Pitch the blades and test their entire swept disc against the gear train. |
| S37 | 644,547 | Forward propeller | Moving | Four visible tips span roughly half the forward disc. A six-blade rotor fits this partial arc. | A second rotor on the same nacelle. Rotation direction and shaft linkage are unresolved. |
| S38 | 529,623 | Lower casing shadow | Surface | The underside drops almost to black with a thin reflected edge. | Preserve metal volume with a narrow bounce highlight. Avoid a glowing motor body. |

### Accelerator and shield

![Rear face, crown pipes, side rail, trunnion and gauge](../assets/concept/anatomy/sky-breech.jpg)
![Repeated field rings, narrow conductors, terminal and beam](../assets/concept/anatomy/sky-barrel.jpg)

| ID | Point | Assembly | Class | Visible evidence | Proposed function and treatment |
|---|---|---|---|---|---|
| S39 | 399,453 | Foundation | Block | Red-brown and black slabs form a wide plinth below the breech. | Transfer the weapon load into longitudinal girders. Keep deck clearance on both sides. |
| S40 | 441,423 | Cheek brace | Module | A triangular plate rises from a square foot to the center post. A dark edge follows the incline. | Support the pivot. Interpret the incline as one flat cut with a recessed panel. The pixels alone leave the exact profile uncertain. |
| S41 | 475,387 | Trunnion | Moving | Gold square inset inside a much darker square cheek. | Likely elevation bearing. Align the far bearing on the same transverse axis. Traverse is unclear. |
| S42 | 472,418 | Vertical instrument | Fine | Two thin cyan lines inside a tall copper and black recess. | Possible charge indicator or service connection. Keep the housing stationary as the tube elevates. |
| S43 | 320,402 | Rear face | Module | Nested dark plates with small square setbacks around a small cyan square. | Read as a rear closure or charge indicator. Keep the concentric depth and central glow distinct from the firing end. |
| S44 | 357,369 | Breech bands | Module | Thick gold rings sandwich a short charcoal receiver. | Retain the rear unit. Build the diagonal with narrow treads and risers over the inset body. |
| S45 | 404,332 | Crown plumbing | Fine | A narrow red return bends over the top through several short clips. | Possible cooling or electrical service. Show an elbow at each end and dark clamps between. |
| S46 | 433,347 | Guide rail | Fine | Long parallel grey strips flank a bright blue thread. | Align and protect the feed path. Keep a shadow gap under each raised runner. |
| S47 | 562,336 | Field collars | Module | Gold rings narrow toward the right. Each flat crown turns through a broad diagonal into a vertical side and another diagonal below. | Modular focusing stations. Preserve equal physical pitch and let perspective compress the spacing. |
| S48 | 521,344 | Copper windings | Fine | Several red ribs follow the sloping shoulders and turn down the vertical sides between collars. | Wound conductors are a plausible reading. Use real ribs nearby and a striped material at fleet distance. |
| S49 | 547,345 | Luminous bus | Surface | Bright cyan dashes line up in two rows along the upper shoulder and side. Both disappear behind the gold. | Convey charge continuity. Let the gold occlude the line instead of drawing it over the clamps. |
| S50 | 697,295 | Terminal collar | Module | Last heavy dark ring has a gold rim and cyan edge. | Hold a focusing element. Keep a definite lip visible beside the bright effect. |
| S51 | 724,288 | Muzzle scatter | Effect | White center surrounded by square blue fragments and fine radial flecks. | Brief ionization or field interaction. Emit locally from the terminal and fade before the first large ring. |
| S52 | 842,248 | Beam | Effect | A nearly white straight line with finer parallel blue streaks. | Sustain a directed shot. Use a narrow hot center, softer cyan fringe and a definite endpoint. |
| S53 | 864,256 | Wave fronts | Effect | Thin blue loops cross the beam. Larger, more broken arcs sit nearer the gun. | Suggest propagation. Center rings on the beam axis and vary their phase. |
| S54 | 300,186 | Shield rim | Effect | A translucent blue dome continues outside the frame and wraps the stern. | Show coverage. Maximize grazing brightness and preserve the ship through the front face. |
| S55 | 209,256 | Cell pattern | Effect | Hexagons compress at the limb and almost disappear over the deck. | Bend the mesh in 3D. Reduce rear-face repetition and thicken edges locally at hits. |
| S56 | 721,630 | Impact rings | Effect | Broken concentric cyan circles around an orange-white star. | Place expanding rings tangent to the shield. Trigger only at contact and decay between hits. |
| S57 | 807,524 | Residual ripple | Effect | A smaller pale ring remains between two much brighter events. | Offset shield responses in time to show successive hits. |
| S58 | 899,345 | Incoming round | Moving | A short grey body, dark nose and brighter tail lead an arcing trail. | Align the missile nose with its tangent. Reuse a single detailed mesh across the salvo. |
| S59 | 1042,438 | Exhaust and wake | Effect | Pink and orange fire fades into chunky grey puffs that spread and darken. | Separate active exhaust from older smoke. Color alone does not identify the payload. |
| S60 | 1084,179 | Target impact | Effect | A blue disk overlaps the distant ship with stray dark fragments around it. | Terminate the beam here. A shield hit and an armor strike remain possible readings. |

### Flight and firing sequence

1. **Approach.** The pilot would align the hull with the firing lane and use differential thrust for small corrections. The propellers have roughly horizontal axes. The painting leaves sustained lift unresolved. A future flight design needs a lift source, center of mass and trim test before assigning carrying capacity.
2. **Prepare.** Route shaft power to propulsion and the project’s kinetic generator. Charge the crystal and buffer system. Give propulsion, shield maintenance and beam charging separate demands so a gunner cannot silently starve the ship of maneuver power. Internal generator placement is unknown.
3. **Aim.** Check the beam against the bow, chase guns, own shield, friendly ships and terrain in ship-local space. The visible beam exits the dome. A firing aperture, a friendly-fire rule and a brief shield gate are different possible mechanics. The picture does not choose one.
4. **Fire.** Bring up the rear indicator and longitudinal buses, then the muzzle and target contact. The thin beam should stay straight as the ship moves. Its wave rings and fragment bursts may move without changing the firing direction.
5. **Defend.** Incoming missiles are at different phases. Show some noses clear of the field, a few active strikes and dimming older ripples. A shield operator would trade sustained beam time against defensive reserve. The visible arcs do not prove which tubes launched them.
6. **Recover.** Wind down the beam. Leave the service lines and pressure indicator readable as the engineer checks heat and the pilot turns clear. A jammed rotor threatens yaw control, a broken winding threatens beam coherence and a coolant breach calls for isolation. These are design scenarios for testing, not measured performance.

**Crew route.** A plausible path runs from the aft stores past the vent bank, alongside the breech to the control cheek, then forward to the small turrets. Preserve a continuous walking strip, a safe maintenance position on the inboard side of the drive and a way to lock the rotors. The drawing shows neither a complete helm nor an engine room. Do not turn the whole stern into a tall bridge.

### Skybattle composition and lighting

![Incoming arcs, bright exhaust and aged smoke](../assets/concept/anatomy/sky-salvo.jpg)
![Contact rings, fragments and the neutral transparent center of the dome](../assets/concept/anatomy/sky-shield.jpg)

The camera looks slightly down from behind the stern. The hull spans roughly x = 60–760, about 52% of the frame width. The beam climbs from about (710, 290) to (1085, 180), roughly 16° on the image. This angle includes perspective. It cannot be copied directly into a gun elevation setting. The dome reaches the top of its arc around y = 165 and exits the lower frame. The negative space above the gun belongs to the inbound rounds. Keep the upper trails off the bright beam for most of their flight.

![Far fleet in warm haze with a cool strike against the target](../assets/concept/anatomy/sky-light.jpg)
![Flying island, terraced cliffs, snow shelves, valley and missile smoke](../assets/concept/anatomy/sky-valley.jpg)

- **Sky and light.** The brightest broad patch is behind the right-hand fleet. Cloud tops and edges are cream while undersides are dusty mauve. The nearest hull has a dark belly, narrow gold edges and readable warm timber. There is enough frontal fill to show teeth and hinges. Reserve near-white for the beam and short-lived hits. The blue shield should tint edges without turning the brass green.
- **Distance.** The target has a recognizable mast and a narrow tail. The escorts farther right collapse into soft brown silhouettes. The small tree-covered island below the missiles has a green cap and exposed vertical underside. Behind it, ridges repeat in paler tones. In front, a darker snow-stepped crag and individual conifers interrupt the smoke trails.
- **Scale and motion.** Big near puffs cross the lower edge. Smaller puffs recede toward the launch area. The nearest terrain should show the fastest parallax, the island less, and the far ships very little. A river bend below the stern gives a stable reference for drift. Keep terrain edges stepped and use soft atmospheric depth between ridges.

## Leviathan siege ship

![Super Cannon reference](../assets/concept/concept-super-cannon.jpg)

### Mission and layout

This reads as an airborne siege battery built around a triple main gun. The barrels point left and the high command structure sits aft on the right. The low camera exposes the underside and emphasizes the overhang beyond the bow. Unlike a conventional broadside ship, most of the visible handling equipment serves a single concentrated battery. The deep hull could carry shell storage, power buffers and longitudinal structure. None of those compartments is visible in section.

The [naval design](vision.md) describes the Leviathan family as 800 mm and above, with extra-long barrels and heavy mounts. Those are project categories. There is no reliable ruler in the painting. The [faction design](world-and-gameloop.md) associates such batteries with the Iron Bastion. A plausible mission is to hold outside a fortress, fire into one sector and let screens deal with flankers. The large crane and exposed shell rack make replenishment and protection central to the design.

![Hull depth, long operating deck, overhanging gun and aft tower](../assets/concept/anatomy/siege-profile.jpg)

**Why three barrels.** Trace the three square receiver frames at the right ends of the amber runs. Follow the runs into three collar groups and along the dark tubes toward three distinct flashes on the left. The project caption also says triple. The image does not settle the true transverse spacing or whether the axes share one elevation cradle. Apparent vertical separation can come from a low camera looking across parallel bores.

![Leviathan detail key L01 through L64](../assets/concept/anatomy/siege-key.jpg)

### Firing end and recoil train

![Three white-hot plumes, thin sparks, pale streaks and overlapping translucent fronts](../assets/concept/anatomy/siege-fire.jpg)
![Open separation between the plated tubes and individual cyan collar groups](../assets/concept/anatomy/siege-barrels.jpg)
![Three amber runs, dark frames and separate brass-edged luminous rings](../assets/concept/anatomy/siege-dampers.jpg)

| ID | Point | Assembly | Class | Visible evidence | Proposed function and treatment |
|---|---|---|---|---|---|
| L01 | 325,154 | Near muzzle | Module | Square dark lip around a brilliant recessed opening. A bright rim separates the opening from the dark underside. | Terminate the bore with a thick jacket and inset liner. Keep an actual opening for an unfired close-up. |
| L02 | 267,224 | Middle muzzle | Module | A second squared rim sits behind and lower in the image. | Keep a separate barrel axis and independent flash origin. |
| L03 | 210,276 | Far muzzle | Module | Small dark lower corner partly obscured by fire. | Preserve the third opening even where bloom conceals its upper edge. |
| L04 | 487,205 | Upper barrel skin | Block | A long iron box with repeated square and rectangular tiles. | Build repeating structural segments. Maintain constant cross-section along the bore. |
| L05 | 466,224 | Longitudinal seam | Fine | Continuous narrow dark ledge along the lower edge. | Raised guide, seam or stiffener. Model the edge so it picks up a fine reflection. |
| L06 | 541,218 | Plate fasteners | Surface | Light corner dots, tonal mottling and dark panel boundaries. | Use sparse rivet heads in the material. Keep broad areas of quiet iron. |
| L07 | 414,278 | Intermediate tube | Module | A warm upper stripe lies over a dark lower row. | Repeat the barrel material and let flash light create the color difference. |
| L08 | 405,317 | Far barrel | Module | Narrowest dark run against the sky and smoke. | Maintain visible space between runs. Avoid a common solid shroud. |
| L09 | 672,281 | First transition | Module | Brass square collar with cut corners wraps the iron tube. | Couple the jacket to a wider field unit. Step the outside diameter and recess its inner edge. |
| L10 | 702,302 | Cyan ring pair | Effect | Two slim turquoise hoops separated by a darker ribbed strip. | Indicate an energized sleeve. Restrict light to the insets and retain the dark strip. |
| L11 | 736,319 | Collar housing | Module | Three bronze-edged housings appear to bound two dark gaps, each crossed by two cyan rings. | A removable acceleration or cooling stage. Register the halves along the same axis. |
| L12 | 660,354 | Lower collar row | Module | Similar blue pairs repeat lower and farther left. | Give every bore its own collar train. Use the same physical spacing despite perspective. |
| L13 | 814,342 | Near gold chamber | Module | An upright amber wall meets a diagonal facet above a narrow underside. Pale edges separate the faces. | Candidate honey hydraulic recoil cylinder with a hollow square jacket and broad cut corners. Give the liquid a luminous depth gradient. |
| L14 | 750,373 | Middle gold chamber | Module | Second gold run in partial shade, bounded by thin straight rails. | A separate damper for the middle tube. Its housing can share a service manifold. |
| L15 | 663,392 | Far gold chamber | Module | Lowest warm run mostly hidden behind the second. | Preserve the third return path and sight line through the gaps. |
| L16 | 826,364 | Chamber edge | Fine | A fine bright longitudinal strip frames darker amber. | Use a rigid corner rail, seal and narrow highlight. Avoid turning the entire face into brass. |
| L17 | 862,360 | Receiver frame | Module | Several nested square gold and dark rims step into a black chest. | Seat the sliding assembly. Keep clearance between the moving jacket and fixed guide. |
| L18 | 904,348 | Breech housing | Block | Tall dark box with stepped top and a narrow side fitting. | Contain the closing mechanism and transfer load into the mount. Internal closure type is unknown. |
| L19 | 791,399 | Middle receiver | Module | A second framed recess projects from below the near run. | Independent sealing and service access. Match its position to the middle bore. |
| L20 | 706,410 | Far receiver | Module | Short dark projection beneath the far amber run. | Third barrel seat. Smoke obscures its rear connection. |
| L21 | 850,425 | Diagonal bed | Block | Sloping black members descend beneath the receivers. | Guide residual load into the turntable and hull. Use deep beams with narrow wear strips. |
| L22 | 789,450 | Vapor at the base | Effect | Pale low smoke threads through the supports. | Possible venting, blowback or steam. Keep transparent gaps to reveal the load path. |

### Elevation, lifting and loading

![Receiver seats, exposed gear web, axle and A-frame](../assets/concept/anatomy/siege-drive.jpg)
![Overhead truss, fine upper chain, two hoists and different suspended loads](../assets/concept/anatomy/siege-crane.jpg)

| ID | Point | Assembly | Class | Visible evidence | Proposed function and treatment |
|---|---|---|---|---|---|
| L23 | 934,355 | Elevation wheel | Moving | A large brown-gold toothed arc rises above the breech. | Likely elevation gearing. Align the wheel center with the transverse pivot. Keep the teeth duller than the honey. |
| L24 | 958,368 | Spokes and web | Fine | The sky and nearby structure show through irregular triangular gaps. | Use an open spoked wheel. Let background light pass between the spokes. |
| L25 | 994,409 | Bearing cap | Moving | A broad square boss emerges through the outboard support. | Carry the trunnion. The rotating shaft passes through a fixed bearing shell. |
| L26 | 1014,416 | Shaft end | Fine | Dark rectangular stub with a stepped end face. | Possible drive coupling or removable cover. Keep the end darker than the tooth tips. |
| L27 | 962,447 | A-frame | Block | Two heavy sloping legs meet at the axle. A lighter edge follows each leg. | Carry the pivot load down to spaced deck mounts and resist overturning. |
| L28 | 930,474 | Base race | Moving | Layered dark horizontal plates beneath the A-frame. | A traverse ring is plausible, but full rotation would conflict with the crane and tower. Test the clear sector. |
| L29 | 816,270 | Far crane post | Module | Small forked frame rises out of smoke behind the tubes. | Far support for the loading bridge. Preserve clearance over the receivers. |
| L30 | 1105,332 | Near crane leg | Module | Tall double bronze channels tied by many small diagonals. | Support the crane on the outer deck edge. Model true openings between the ties. |
| L31 | 951,253 | Bridge truss | Module | Long paired chords with repeating triangles and a visible lower face. | Carry movable hoists across the handling area. The angle on screen comes partly from perspective. |
| L32 | 1127,208 | Overhanging cap | Fine | Boxed tip projects past the upright. | Candidate trolley stop or end service cover. Keep the small overhang. |
| L33 | 907,237 | Upper chain | Fine | Distinct dark links form shallow hanging spans above the truss. | Possible tension or service line. Preserve sag and avoid a solid iron bar. |
| L34 | 933,284 | Inner trolley | Moving | Dark square carriage with a recessed bronze side face. | Travel along the lower chord. Keep wheels or guides inside the carriage. |
| L35 | 930,321 | Small suspended weight | Moving | Short chain ending in a compact gold shape above the wheel. | Likely hook block or small lift. Its payload cannot be identified. |
| L36 | 1024,263 | Outer trolley | Moving | Larger boxed carriage just inboard of the near post. | Hold the paired chains. Leave clearance for travel past the inner hoist. |
| L37 | 1030,302 | Twin chains | Moving | Two near-vertical runs of alternating dark links. | Support a balanced sling. Move both ends together to limit load swing. |
| L38 | 1036,347 | Suspended load | Moving | Short gold drum with dark circumferential bands and a visible end. | A shell, hydraulic cartridge or supply drum could fit. Keep the sling independent from the load. |
| L39 | 1079,489 | Ready rack | Module | Three upright gold pointed shapes with broad dark bands stand behind a thin rail. | Probable ready ammunition. Model individual rounds and restraints, including an empty-rack state. |
| L40 | 1134,510 | Crane foot | Block | Upright disappears into a dark stepped housing at the armor belt. | Spread lifting load into the hull. Keep the foot clear of shell extraction and gear teeth. |
| L41 | 1181,381 | Aft stays | Fine | Faint diagonals descend from the rear boom. | Possible rigging. Use tensioned cables and keep them outside the main truss silhouette. |

### Hull, lights and command structure

![Stepped bow, timber rails, plate joints, recesses and diamond lamps](../assets/concept/anatomy/siege-bow.jpg)
![Deep keel, alternating armor courses, paired pipes and underside fittings](../assets/concept/anatomy/siege-keel.jpg)
![Rear tower, shell rack, rigging, auxiliary weapons and narrowing stern](../assets/concept/anatomy/siege-bridge.jpg)

| ID | Point | Assembly | Class | Visible evidence | Proposed function and treatment |
|---|---|---|---|---|---|
| L42 | 448,482 | Forecastle lip | Block | Two dark courses project forward, above a stair-step cutback. | Bow overhang and working platform. Keep the underside exposed. |
| L43 | 573,457 | Guardrail | Fine | Two brown rails with posts and several changes in direction. | Crew protection and a human scale cue. Leave open cells between posts. |
| L44 | 611,494 | Bronze gunwale | Block | Continuous ochre plates with dark borders and diagonal changes in tone. | Cap the armor and follow the deck edge. Use one large plate per repeat. |
| L45 | 694,492 | Corner studs | Surface | Tiny pairs of dots interrupt the metal faces. | Paint restrained rivets and a diagonal wear gradient. Avoid repeating a large central emblem. |
| L46 | 758,499 | Embedded lamp | Module | Two warm diamonds sit flush in the upper belt. | Working light at the bow. Use a bright core behind a non-emissive crossed cage. |
| L47 | 593,550 | Forward pipe | Fine | Short red horizontal tube is set into a shadowed slot. | Possible fluid crossover. Widen it at the ends and recess the backing plate. |
| L48 | 664,612 | Lower lamp pair | Module | Two amber lozenges interrupt a dark stair of armor. | Mark the bow edge from below. Keep the surrounding iron dark and show a little light spill. |
| L49 | 732,566 | Vertical ribs | Block | Projecting dark strips descend under the brass course. | Reinforce side plating. Vary rib depth while keeping a regular construction grid. |
| L50 | 851,513 | Service boxes | Module | Several wooden or bronze doors in a dark projecting frame. | Access panels or storage. Put latches on the working side and leave a lip over the top. |
| L51 | 852,556 | Main return line | Fine | Copper pipe between square mounts with a vertical riser at the right end. | Service the deck machinery. Each elbow, union and wall penetration should have a clear destination. |
| L52 | 880,492 | Deck flame | Effect | Two small orange tongues appear behind the service boxes amid grey vapor. | Local heat, vent flare or damage. Keep ambiguity unless a shot establishes its cause. |
| L53 | 1015,575 | Caged side lamp | Module | Single warm diamond with a framed housing below a recessed bay. | Illuminate a service point. Let its housing cast a small occlusion shadow. |
| L54 | 1145,584 | Aft line | Fine | Long red pipe rises and falls around dark vertical brackets. | Possible return branch around the crane foot. Use couplers where the route changes. |
| L55 | 858,657 | Bilge steps | Block | Interlocking dark blocks project in alternating courses toward the center. | Make a deep armored belly. Shift joints from row to row to break a smooth triangular wedge. |
| L56 | 818,692 | Keel recess | Module | Brown square frames or vents sit inside a black underside channel. | Possible service or exhaust apertures. The image gives no clear propulsion mechanism. |
| L57 | 1054,403 | Bridge decks | Block | Thin stacked ledges grow smaller toward the mast. | Command and observation stations. Keep them subordinate to the gun and slightly softened by haze. |
| L58 | 1083,422 | Bridge windows | Surface | Small horizontal orange rectangles at different intensities. | Occupied interiors and deck spacing. Group the windows into bands with dark gaps. |
| L59 | 1056,292 | Mast and yards | Fine | Narrow vertical pole, short crosspieces and a tiny upper platform. | Tie the yard lattice into the bridge behind the separate hoist chains. Spotting or communication is plausible. The sensor type is unknown. |
| L60 | 1180,344 | Rear boom | Module | Fainter lattice projects right behind the upright. | Likely auxiliary handling gear. Keep it low contrast to separate the two crane planes. |
| L61 | 1197,475 | Secondary gun | Moving | Small stepped hood with a narrow barrel pointing right. | Cover the aft sector. Reserve an arc outside the crane stays and bridge. |
| L62 | 1264,525 | Stern projection | Module | Narrow horizontal extension and a square pale opening in dark plating. | Possible firing port or service projection. The angle hides its attachment. |
| L63 | 1238,571 | Stern taper | Block | Armor steps curve inward through haze rather than ending at the tower. | Preserve a visible length of hull behind the crane so the ship reads as a vessel. |
| L64 | 1212,185 | Dark exhaust | Effect | A dense brown-black plume rises behind the crane. | Likely stack exhaust. The outlet is hidden. Separate it from pale vapor near the breeches. |

### How the siege ship could operate

**Before firing.** A spotter in the stepped tower chooses a target and the pilot brings the main axis onto it. Aft and side batteries cover the slow turn. A loader selects a compatible round and charge. The crane is most credible for replenishment and maintenance. It is slow, exposed and directly above the mechanism. A protected lift or rail from the magazine to each receiver would suit repeated fire. No continuous feed route is visible, so the report leaves that route open.

| Phase | Crew action and mechanism | What should be visible | Failure to check |
|---|---|---|---|
| Replenish | Secure the ship, hoist a restrained load, lower into a receiving cradle and park the trolley. | Chains go taut under load and slacken only after support takes the weight. | Load crosses the wheel, crew passage or barrel sweep. |
| Load | Select a ready round, transfer it to the bore axis, seat it and close the breech. | A rack slot empties and the closure reaches its seated position. | Wrong caliber, double feed or a missing lock. |
| Elevate | Drive the toothed wheel and hold the barrel group on the trunnions. | Barrel, receiver and attached collars move together. The legs remain planted. | The long rear overhang or a suspended load obstructs travel. |
| Prepare | Confirm a return path for recoil, establish cooling and charge any powered stages. | Gold remains warm while the cyan insets brighten. | Loss of damper fluid, plugged return, heat limit or inadequate power. |
| Fire | Release one channel at a time or synchronize the three if permitted. | One flash per firing bore. Each shot has a distinct origin, smoke front and recoil phase. | Summed impulse exceeds the mount or ship’s ability to hold aim. |
| Absorb | The moving tube pushes its slide rearward. A piston displaces viscous fluid through a restriction. | A visible gap closes at the slide. The outer frame, bearing and feet carry the residual reaction. | A bottomed slide or leak transfers a sharp load into the hull. |
| Return | Restore the slide to battery, manage residual heat and verify the closure before reopening. | The return is slower than the initial impulse. Gas drifts away from the ports. | A damaged guide binds or the mechanism fails to reseat. |
| Service | Isolate the affected channel, de-energize the collar, bleed pressure and replace the failed section. | A crew route connects the stores, hoist and removable component. | A failed bore blocks safe access to its neighbors. |

The honey circuit would dissipate energy as heat and spread the impulse over time. It cannot eliminate momentum. The [simulation architecture](architecture.md) assigns recoil and torque to the ship and couples heat to fluid loops. A return spring, pressurized accumulator or powered return still needs a design. The artwork does not reveal which one is fitted. Likewise, the blue collars could represent powered acceleration or cooling. The presence of physical rounds and muzzle fire makes a hybrid gun plausible, without establishing its propellant or muzzle velocity.

### Siege composition and lighting

![Muted escorts, low cloud slabs and alpine relief below the bow](../assets/concept/anatomy/siege-horizon.jpg)
![Storm layers, warm shafts of light, thin upper chain and dense smoke](../assets/concept/anatomy/siege-light.jpg)

- **Framing.** The bow begins around x = 425 and the stern ends near x = 1300. The hull alone spans about 65% of the image. Its visible deck-to-keel depth near the middle is about 220–240 pixels. The rail is only about 25–35 pixels tall. That contrast makes the vessel feel heavy. The highest muzzle sits around (330, 150), well outside the bow. Keep a wedge of sky visible between the lower tube and the deck.
- **Perspective.** The near tube grows toward the upper left, while the gunwale recedes toward the right. The crown of the crane climbs rightward and visually braces the opposing diagonal. A low lens position reveals the bottom of the barrels, launcher frames and deep keel at once. The taper aft is gradual. An almost square view of the bow would hide the aft battery and shorten the perceived ship.
- **Atmosphere.** The upper sky contains large blue-grey storm masses with copper undersides and pale gaps. Narrow shafts fan upward behind the crane. The cloud bank goes warm at the horizon. Thin white stepped slabs sit below the hull at several distances, with small escorts above them and snow-edged ridges below. The painted clouds establish weather. The slab clouds and mountain steps establish the world’s block scale.
- **Light order.** The muzzle is the hottest point. The next strongest accents are the sunlit gaps and the blue ring edges. Honey is luminous but still has internal color. Lamp cages read as dark shapes against amber glass. The truss should retain its diagonal openings even against a bright patch. Let dark iron occupy much of the frame.
- **Time.** The pale blue streaks lead away from the three mouths. Fire wraps the rims, short sparks scatter outward, and a few particles run back along the tube. The overlapping elliptical pressure fronts are broad, faint and broken. Their edges should fade into smoke. The low deck vapor, dark funnel plume and burning discharge each have a different origin and lifetime.

## Mechanical audit

A convincing view can hide a disconnected mechanism. Use the side, end and overhead views together. Treat the picture as evidence for what the viewer should see. Use a consistent physical arrangement to explain it.

### Three bores on one elevation axis

Look at the [muzzles](../assets/concept/anatomy/siege-fire.jpg) and [receiver ends](../assets/concept/anatomy/siege-dampers.jpg) together. In image coordinates, the near muzzle sits above and to the right of the far one. The near receiver also sits above and to the right of the far receiver. The separation is more pronounced at the muzzles, closer to the camera. This is consistent with viewing a side-by-side row from below. Those screen coordinates are insufficient to deduce three different heights in the ship.

Adopt a common elevating cradle for this shot. Each bore has a separate longitudinal centerline. The three centerlines are parallel and meet the same transverse trunnion axis at equally spaced points. The array is centered between the cheeks. Rotating the whole cradle about its axle leaves all three tubes at the same elevation. The project's wider naval design can support independent elevation on other mounts.

| Inspection | Required reading | Fault it exposes |
|---|---|---|
| Straight down the firing direction | Three openings in one horizontal row in the cradle frame, with matching gaps | A stair-step arrangement, roll error or shifted liner |
| Overhead | Parallel rails with the three muzzle faces on one transverse line at rest | Toe-in, splayed tubes or a different length used to fake perspective |
| Side | All three centerlines coincide in profile at equal recoil travel | Different mounting heights or an individually tilted tube |
| Section through each barrel | One clear passage from the open receiver face to the muzzle, enclosed by the liner | A solid block behind a cosmetic hole or a glowing ring blocking its own bore |
| Elevation sweep | The pivot stays fixed while the muzzle rises and the rear approaches the deck | A floating hinge, clipped deck or colliding crane load |
| Recoil stroke | The inner tube can move along its own axis and return within the guide envelope | A rigid decorative rod locked between two fixed plates |

If all three barrels overlap on screen, first move the camera lower or more toward the muzzle end. If the bores need more spacing, widen the receiver, bearings, side supports and working platform together. Do not change individual heights to reveal a hidden barrel. A full elevation sweep and recoil stroke require moving assemblies and limit tests. A still can establish only the posed clearances.

### Which connections are plausible

| Reading to challenge | Evidence and conflict | Mechanical interpretation or open test |
|---|---|---|
| The gold section is a solid piston on the firing axis | L13–L19 put it directly between the muzzle and receiver. A solid member there obstructs the projectile. | Use a hollow jacket around a dry liner. A visible amber window could expose an annular damper or a side reservoir. The moving seal, fluid path and return device remain unspecified. |
| The big wheel drives itself | L23–L27 show a wheel, shaft and supports. The power input is hidden. | Anchor the bearings to both cheeks and couple the rotating member to the cradle. Leave room for a driven pinion, reduction stage and brake. The visible wheel alone proves no gearing ratio. |
| A crane can feed a firing gun continuously | L29–L40 show an exposed hoist directly above the mechanism. A free load can swing through the elevation path. | Treat the pictured load as a handling study. For an operating shot show it latched in a parking cradle or grounded before firing. Prove the load path to each receiver separately. |
| The rack identifies the rounds and their scale | L39 shows three pointed objects, while L38 is short and banded. Neither has a reliable size reference. | Treat rack contents and sling load separately. Check a proposed round against its bore, feed path, lift capacity and turning envelope before labeling it main ammunition. |
| The mount can slew through a full circle | The forward barrels, rear tower, stays and bridge occupy overlapping sectors in plan. | Assume hull aiming with limited traverse until a sweep clears all fixed structures, including the rear of the breech. |
| All visible wheels can mesh as drawn | S29–S30 show unequal diameters. Equal tooth counts on unequal wheels give unequal tooth spacing. | Use common tooth pitch, center spacing equal to the sum of pitch radii, complementary tooth phase and alternating rotation. A styled block gear still needs a full-cycle interference test. |
| The outboard drive is mechanically complete | S31–S37 put the gear shafts across the ship and the propeller shafts along it. | Account for a right-angle drive or a separate motor in the nacelle. Give the bracket a load path to the hull and leave both blade discs clear. Two visible rotors do not prove counter-rotation. |
| The stern fin alone steers a hovering craft | S18 suggests a rudder but gives no evidence of airflow at zero speed. | Provide prop wash, differential thrust or another control source. The angled pod could help, but the drawing does not establish that. |
| A circular field drawn around the deck covers the ship | S54–S57 show a partial sphere. The stern post, underside and rotor tips can extend past the apparent edge. | Check the furthest point in three dimensions, then sweep the moving equipment. Place each impact on the same surface. A beam passing through it still needs a gameplay rule. |
| Hot color identifies every pipe | Both paintings use orange on fluid, brass, copper, reflected fire and lamps. | Follow connections and compare shaded faces. Tag an unknown pipe by its endpoints until a consistent service loop identifies its contents. |

## Material interpretation

![Honey reservoir with bright liquid, clear boundary, brass frame, copper joints and shaft](../assets/concept/anatomy/materials-honey.jpg)
![Smaller naval mount with stepped roof, paired feed tracks, gears, amber supports and open bores](../assets/concept/anatomy/materials-turret.jpg)

The machine sheet gives an independent reference for liquid and metal. The turret sheet provides a second look at circular mechanisms inside a block-built frame. Neither image labels the long gold part in the siege painting. Calling it a **honey hydraulic recoil cylinder** is a design interpretation supported by the [viscous damper concept](vision.md). The square shell could enclose a round piston. The artwork does not expose a cross-section.

| Material | Evidence in the paintings | Close-view construction | Common misreading |
|---|---|---|---|
| Dark iron and andesite | Cool flat plates, scattered bright dots, deep overlap shadows | Large stepped faces, fine edge bevel, sparse corner marks, slightly varied roughness | Patterning every face like a machine panel makes a large plate look like a small crate. |
| Brass | Narrow edge flashes, broad ochre planes and brown undersides | Raised bands, faceted corners, recessed screw heads and reflected sky | Uniform yellow emission removes the distinction between a ring and a light. |
| Copper | Rust-red pipe runs with warm elbows and darker joins | Smaller cross-section than the sockets, hard bends, clamped seams | Bright orange on every edge makes an ordinary return pipe look energized. |
| Honey and sight glass | Marbled amber body, lighter patches, thin pale edge, darker saturated interior | An inner fluid volume or textured core, outer guide rails, glass highlights and end seals | Opaque gold plate or a repeated turbine logo loses the impression of depth. |
| Timber | Deep brown horizontal strata, warm top faces, short end grain | Deck courses, low steps, thinner rail beams, subtle grain | Scaling a single crate texture across the entire deck destroys plank scale. |
| Energy and coolant | Narrow cyan traces framed in dark metal, nearly white at the beam center | Recessed strips, independent circuit brightness and restrained spill | Turning every cyan surface white erases the separation of winding, housing and core. |
| Lamp glass | Small hot diamonds behind a near-black frame | Warm core, separate physical grille and a weak local pool | Large unshaded squares flatten the hull. |
| Soot, steam and fire | Soot obscures distant shapes, steam reveals silhouettes through it, flame illuminates neighboring surfaces | Separate emitters with different densities, drift and lifetimes | A continuous opaque layer conceals the very mechanisms that explain the shot. |

## Review sequence

1. **Silhouette.** At thumbnail size, identify the heading, primary weapon, largest moving assembly and keel. Check the hull span separately from the much longer beam or muzzle flare.
2. **Negative space.** Look through the gear spokes, under the accelerator, between the three tubes and through the gantry. The artwork leaves space around the dominant parts.
3. **Local scale.** Compare one neighboring plate, one rail and one fastener in the same depth plane. Build a block for a change in mass, a smaller solid for a cast shadow or gap, a joint for motion and a texture for a flush mark.
4. **Functional path.** Trace one torque path, one charge or ammunition path, one heat or recoil path and one crew route. Mark any unseen connection as a proposal. Do not assume an external copper line carries honey solely because it is warm colored.
5. **Light and timing.** Check that gold fluid, brass, copper and flame remain distinct in the same crop. Compare the lit edge and shaded face together. Check that the beam terminates, the missiles have leading noses and only actual shield contacts spark.
6. **Unresolved design.** Both ships need a lift explanation and tested control layout. The escort needs a shield firing rule. The battery needs a feed route, a return mechanism, a safe traverse envelope and a way to secure the hoist under recoil. Keep those decisions open until the gameplay prototype can test them.
