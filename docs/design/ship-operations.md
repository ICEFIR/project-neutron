---
kind: design
area: gameplay
status: draft
last_verified: 2026-12-18
---

# Ship operating cycles and component checks

Use the [numbered anatomy](ship-anatomy.md) for what is visible, [materials](ship-materials.md) for fabrication and [comparison](ship-comparison.md) for what the current still proves. The functions and failure tests below are proposals for playable modules. A model can show clearance in one pose. Testing motion, resources and damage needs gameplay evidence.

Build hull courses from blocks and service surfaces from slabs or stairs. Make each bearing, valve bank, accelerator stage or hoist a placeable module. Its small trim, bolts and internal shapes come with the model. Keep emitters and indicators tied to their parent. The [architecture](architecture.md) and [weapon design](vision.md) govern server authority, ship-local coordinates and energy accounting. Client particles visualize an event once.

## Skybattle

**Cruiser cycle.** Support the mount on the thirteen-block waist, engage the drive and verify steering authority. Route energy from storage to the receiver and coolant through the jackets. Check charge, heat, a clear firing line and permission to cross the friendly field. Aim, energize the guide, sustain the beam while resources permit, cut off and cool. The picture shows an outgoing beam and intercepted incoming rounds. The exact friendly-field rule and source of stored power remain open.

### Outgoing missile cycle

The painting supplies two direct approaches and five flanking tips. Their early paths and the launcher type are inferred. The baseline image does not establish their sources. Both class files now show vertical banks beside the chase guns. Each tube has a recessed floor, four walls with a brass lip and an outward-opening door. Empty throats show dark interiors. Copper caps mark the rounds still aboard.

| Saved pose | Capacity | Tubes for outbound rounds 1 through 7, in order | Still loaded |
|---|---|---|---|
| [Battlecruiser deck](../assets/concept/skybattle-cruiser-deck.png) | Two banks of four | 04, 08, 03, 02, 01, 07, 06 | 05 |
| [Battleship deck](../assets/concept/skybattle-deck.png) | Four banks of four | 04, 12, 08, 07, 03, 11, 06 | 01, 02, 05, 09, 10, 13, 14, 15, 16 |

Read the lower row of each overhead view first, left to right, then the upper row. The gun and effects are hidden for inspection. In Blender reveal **Launch path 1** through **Launch path 7** in the Outliner. Each curve references its round, which references the source tube. The guide rises along the tube axis, bends outboard and ends at the current nose aimed toward the struck ship. The visible terminal trails are illustrative. The seven paths express a proposed history of this still.

Reserve a loaded cell, open the door, check the moving launch volume and friendly field permission, then release exactly one round. Close the door after tail clearance. A jam isolates that cell. Replenishment needs a compatible round and access to the magazine. No hidden reload is required to explain the frame. The cruiser has one shot left in this loadout.

Run `just ship-inspect` to compare both packed inventories, tube mouths, initial directions, nose positions, final headings and clearance against the firing ship. The static envelope uses a conservative fin radius along each polyline. It excludes moving hardware, round-to-round timing, shield authorization, terminal guidance and gameplay simulation.

| ID | Part | Proposed operation and connection | Failure or verification check |
|---|---|---|---|
| S01 | Transom | Tie the stepped transom into the keel and carry the rudder stock. | Check the stock still has a mounting face when replacing the outer armor. |
| S02 | Slotted end box | Let the machinery compartment breathe through five slots between six vertical bars. | Cover one slot. Only model a cooling penalty if the intake actually joins a duct. |
| S03 | Stern post | Take a mooring line on the capped post and transmit its pull to the deck. | Release the line before departure. No thrust comes from this post. |
| S04 | Quarterdeck | Carry the service aisle from cargo to boilers over stepped timber. | Walk a replacement part past the cases without climbing the rail. |
| S05 | Crate stack | Stage spare plates beside the machinery they repair. | An empty crate changes the supply count only if backed by inventory. |
| S06 | Brass chest | Store precision fittings separately from bulk plates under the brass lid. | Check lid sweep and access from the aisle before allowing a repair. |
| S07 | Red case | Keep a conspicuous emergency kit near the crew route. | Treat the red paint as identification. An empty case cannot repair the engine. |
| S08 | Machinery bank | Feed the paired uptake banks from one service aisle. Convert supplied heat and water to steam if fitted as boilers. | Shut off water and check that steam output falls before the shaft runs down. |
| S09 | Short funnels | Mirror both casings, service fittings and 1.40-block shafts across the deck centerline. Each uptake vents above its own boiler. | Block one outlet and inspect its own route before reducing capacity. |
| S10 | Exhaust | Show steam drifting aft from the active outlet with the local airflow. | Stop flow. Existing puffs disperse while new emission stops. |
| S11 | Deck edge | Carry the three-step oak sill over the wider boiler shoulder and keep the walkway level. | Check replacement boards leave the valve faces and chest lids clear. |
| S12 | Armor course | Attach iron courses to the hull frame to protect the machinery behind them. | Remove one plate and expose the actual backing rather than a second painted surface. |
| S13 | Brass belt | Mark the armored waterline with warm gold trim on a structural backing. | Changing the finish alone must not change armor strength or mass of the backing. |
| S14 | Inspection ring | Mark a maintenance socket on a removable plate. | Test a tool approach from the side. Keep it decorative if no socket exists. |
| S15 | Paired boxes | Isolate the two ends of the service loop with paired valve boxes above the belt. | Close both before replacing the short exposed run. Leave the adjacent header live. |
| S16 | Pipe beneath boxes | Connect the valve drops with a red return and ferrules that permit removal. | Disconnect a union and check that flow cannot cross the gap. |
| S17 | Lower chine | Step the lower courses inward to carry the armor around the keel and clear the drive. | Inspect the gap at the widest part of the rotating blade sweep. |
| S18 | Rudder blade | Turn the fin around its vertical stock to redirect airflow and generate yaw. | At zero airspeed test for propeller wash. Use differential thrust if the fin has no authority. |
| S19 | Angled pod | Aim the angled booster down and aft to lift the stern and trim pitch. | Pulse it alone and check the sign of pitch and clearance behind the nozzle. |
| S20 | Underbody drum | Clamp a replaceable canister to the underbody. Its contents are uncertain. | Keep it inert until a connected reservoir or drive role is selected. |
| S21 | Service walkway | Let a crew member reach the trunnion and shutoff hardware from the boiler terrace. | Walk both ends with the turret in its extreme poses. |
| S22 | Copper header | Split the service feed over the gears into two branches with isolation handles. | Operate one branch and verify pipes stay outside the gear teeth. |
| S23 | Forward ports | Give the forward service circuit accessible couplings under the gun deck. | Check that replacing a coupling leaves the adjacent gun foundation intact. |
| S24 | Bow taper | Narrow the structural stations into a light stem while retaining support under the bow guns. | Inspect the final three courses from below for floating fittings. |
| S25 | Bow projection | Let a reinforced jaw under the stem take a docking load if a partner socket exists. | Check approach and disengagement. A brass tip alone supplies no weapon function. |
| S26 | Raised chase gun | Raise the aft chase pair so both tubes can fire over the lower mounts. | Trace both bores at minimum elevation before accepting a firing order. |
| S27 | Forward battery | Cover the forward sector with three lower twin mounts stepping down toward the stem. | Check all six rays against rails, neighboring mounts and launcher doors. |
| S28 | Foredeck rail | Guard the crew route while leaving the fairlead between the horns open. | Keep the caps below the lowest permitted firing line. |
| S29 | Main gear | Pick up drive torque from the ship shaft and turn the outboard transmission. | Disconnect the input and verify the visible gear follows the shaft state. |
| S30 | Intermediate gears | Transfer rotation between offset shafts with meshing gears. | Check every mesh reverses direction and that tooth counts give the intended speed ratio. |
| S31 | Outrigger | Carry propeller thrust into the hull through a fixed outrigger. | Removing the support invalidates its attached drive until remounted. |
| S32 | Bearing stack | Center the rotating shaft in a stationary stack of bearings. | Spin the shaft and verify the outer races stay seated. |
| S33 | Copper casing | Protect the transmission with removable copper covers. | Service the shaft with the rotor stopped and the casing accessible. |
| S34 | Gold-faced saddle | Clamp the drive casing to its support with the stepped gold saddle. | Check the clamp stays fixed while both propellers turn. |
| S35 | Square access plug | Expose the shaft inspection point through the center plug. | Test tool clearance outside the blade disc with the drive locked. |
| S36 | Aft propeller | Produce axial thrust from the aft rotor and pass it through the bearing stack. | Sweep a whole revolution and check the rudder and drum. |
| S37 | Forward propeller | Use the forward rotor to share the drive load. Counter-rotation requires a reversing stage. | Check blade handedness against actual shaft direction before summing thrust. |
| S38 | Lower casing shadow | Read the dark underside as clearance between housing and lower plates. | Inspect with fill light. A shadow does not justify a new component. |
| S39 | Foundation | Spread turning and elevation loads across the wide deck foundation. | Remove a supporting course and check the mount reports its missing footprint. |
| S40 | Cheek brace | Brace the elevation cheeks with sloped plates between square feet and the pivot. | Sweep the receiver through elevation and keep the brace stationary. |
| S41 | Trunnion | Support the accelerator on a transverse axle through both bearings. | Compare the two pin centers and check the firing axis rotates around their common line. |
| S42 | Vertical instrument | Display local charge or heat on the vertical instrument beside the axle. | Drop power and verify the reading follows stored charge rather than beam brightness. |
| S43 | Rear face | Close the rear receiver with stepped dark caps and a small charge indicator. | Power down the guide and check the center goes dark while the cap remains solid. |
| S44 | Breech bands | Retain the receiver with two stepped gold bands around the breech. | Check the bands stay concentric during elevation and clear the service aisle. |
| S45 | Crown plumbing | Route the cooling circuit across the receiver through protected bends. | Interrupt flow and watch heat accumulate at the active receiver. |
| S46 | Guide rail | Align each field stage on the longitudinal rail so the centerline remains straight. | Reject a rotated or offset segment before energizing the bus. |
| S47 | Field collars | Register the repeated focusing stages around the same bore. | Remove a collar and inspect the broken stage boundary before allowing charge. |
| S48 | Copper windings | Place conducting turns between the collars to energize the field and generate heat. | Check unpowered copper retains its material while the insets fade. |
| S49 | Luminous bus | Distribute stored energy along the cyan guide from receiver toward terminal. | Break the guide and verify downstream stages no longer indicate ready. |
| S50 | Terminal collar | Center the outgoing beam on the terminal seal and retain the final winding. | Trace from the seal face to check the core clears the projecting lip. |
| S51 | Muzzle scatter | Show ion chips and short streaks leaving the live terminal, strongest at ignition. | Stop emission on cutoff. Particles have no separate hit or collision. |
| S52 | Beam | Carry the firing solution from the muzzle to the first authoritative contact. | Shorten the ray with an obstruction. Core, sheath and particles must end together. |
| S53 | Wave fronts | Suggest propagation with stepped expanding wave fronts perpendicular to the beam. | Move the muzzle and check both rings follow its axis without inflicting damage. |
| S54 | Shield rim | Mark the shield boundary around the hull, gun and outriggers. | Compare the most distant fitting with the field radius throughout the permitted aim sector. |
| S55 | Cell pattern | Show local shield state with a stepped cellular pattern on the field surface. | Move the camera and verify cells remain attached to the dome. |
| S56 | Impact rings | Place paired contact rings tangent to the field at an intercepted missile. | Compare the ring center with the authoritative contact normal and position. |
| S57 | Residual ripple | Fade the older contact outward after its bright core disappears. | Replaying a visual echo must not consume shield charge again. |
| S58 | Incoming round | Track the incoming round by its nose and flight direction until interception or impact. | Check the motor trails the nose and a stopped round cannot hit twice. |
| S59 | Exhaust and wake | Emit a bright motor plume followed by older, cooler particles along the traveled curve. | Cut thrust and let the old wake disperse independently of the motor. |
| S60 | Target impact | Heat the opposing armor at the beam endpoint and eject a short spray from that face. | Move the target and verify the flare follows the contact instead of a fixed world point. |

## Leviathan

### Human accelerator refit

The Solis-Ferrum proposal retains a physical naval shell. The copper taps and blue bands represent the local accelerator hardware. The [visual study](ship-comparison.md#solis-ferrum-refit) distinguishes this proposal from the named Karaz-Grom flagship.

| Assembly | Proposed operating cycle | Failure to test in gameplay |
|---|---|---|
| Alternator and capacitor bank | Reserve stored energy for the selected bore. The crew sees the charge climb on the bridge. | A power interruption cancels the reservation and inhibits discharge. |
| Three coil stages per bore | A loaded, locked gun pulses the rings from receiver to muzzle as the round passes. The glow decays behind it. | A quenched stage reports its position. Reject the assisted shot before launch if the bank is unavailable. |
| Copper returns, valves and vents | Circulate coolant past the coil housing and return heat to the ship. A relief plume can linger above the deck after the muzzle flash fades. | Isolate a branch and check that only its connected stage loses cooling. |
| Elevation drive and damper | The wheel sets elevation. The trunnion transmits the reaction through the braced mount as honey slows the sliding jacket. | Test full movement against the gantry and feed before authorizing a reload. |
| Bridge galleries and signal spires | The crew reads charge, heat, lock and target state from the protected watch position. The yard carries fleet signals above the crane. | Disable the bridge link. The local crew should retain a safe stop. |

The capacitor bank, plumbing internals, crew controls and timing above are design proposals. The Blender studies show external fittings and a fixed volley. The server would own the shot, resource use, recoil and hits. The client would render short-lived illumination, wake turbulence, sparks and a delayed report from the shot event.

### Honey recoil damper

The concept shows a pale continuous outline, narrow bright joints and darker amber patches behind them. The proposed module has a metal load path, a honey-filled working chamber and protected sight windows. The gold bands retain the windows. The long rails guide the moving jacket. The window shows a low-pressure return gallery so a cracked pane can drain the visible reserve while the metal cylinder still carries the recoil load. The cutaway and plumbing are design proposals.

1. **Ready.** The jacket rests forward. Check the return latch, fill and temperature. One damper serves each bore. The seven windows show sections along a common circuit.
2. **Shot.** The jacket slides back relative to its cradle and drives a piston. The piston forces honey through a restriction. Resistance slows the stroke and turns some motion into heat. The reaction still reaches the hull through the receiver and trunnion.
3. **Visible response.** Send an amber pulse toward the receiver behind the fixed glass. Keep the reflection on the window as the liquid moves. A normal shot circulates the fill. Reserve a persistent drop in level for a leak or maintenance.
4. **Recovery.** A separate return spring or accumulator brings the jacket forward. Meter the return flow to prevent a hard stop. Confirm the forward lock before allowing the next shot. Damping by itself cannot reset the gun.
5. **Failure.** A dry return gallery, excessive heat, blocked bypass or failed lock inhibits that bore. Check the other two independently. The player services a cartridge with a fluid port and replaceable window assembly.

This is a proposed Minecraft mechanic. The scene models the amber core, glass, retaining bands and rails in a fixed firing pose. It does not simulate the piston stroke, circulation, leaks or reset.

**Visual priority.** From below, the ship reads as a moving industrial yard. Start with the keel, forecastle, gun overhang and crane span. Preserve open lattice against the amber clouds and read the command tower through smoke. The bearing, suspended load and lookout constrain perspective independently. The bright gap under the gear and the nearly featureless window band need attention before more rivets.

**Loading cycle.** At a safe loading angle, reserve a rack slot, hoist and receiver. Take weight before releasing the restraint. Lift, traverse and lower onto a transfer cradle. Tip the upright round to the bore axis, seat it with a rammer, withdraw the tool, close the breech and park the sling. The painting does not establish the hidden tray, rammer, breech pattern or identity of the hoisted load. A physical layout must show room for these motions before accepting this interpretation. A failed handoff leaves the round with its last confirmed holder.

**Reach in the [120-block study](../assets/concept/leviathan-study.html).** Both trolleys run across the ship at local X = 23.75. The three rack positions on each flank are at X = 17.89, 19.90 and 21.91. Even the nearest pickup needs a 1.84-block shift to the rail. The large suspended load is 1.425 blocks across, while the rack base rim is 1.188. A carrier could explain the difference. The 1.50-block square passage leaves only 0.0375 blocks per side around a centered load of that width, before accounting for the sling. Do not assume the whole suspended assembly can enter the gun. Model a handoff, an opening receiver and a rammer before testing a complete loading cycle.

**Firing cycle.** Verify a locked receiver, clear crane, aligned stages, charged collars, available cooling and room for the return stroke. The pictured bank uses three parallel bore axes on a common elevation pivot. Resolve each muzzle separately. A simultaneous discharge combines recoil on the hull. Staggering the order changes the timing of load and heat. Honey dampers spread the impulse over time. Service the hot stages and confirm the carriage is back in battery before another load.

| ID | Part | Proposed operation and connection | Failure or verification check |
|---|---|---|---|
| L01 | Near muzzle | Terminate the near bore at a recessed liner so the projectile and flash share a clear exit. | Sight down the unloaded tube and check the jacket never caps the opening. |
| L02 | Middle muzzle | Give the middle bore its own discharge origin at the same forward station. | Fire the middle tube alone. Only its muzzle should flash. |
| L03 | Far muzzle | Keep the far exit distinct behind the near blast even at full elevation. | Suppress the two nearer flashes and verify a third unobstructed exit. |
| L04 | Upper barrel skin | Carry the long barrel as replaceable, repeatable jacket sections over the liner. | Remove a section and block readiness until the bore is continuous again. |
| L05 | Longitudinal seam | Register the jacket edges along a common rail so segments align under recoil. | Slide the jacket and look for steps that snag the fixed guide. |
| L06 | Plate fasteners | Indicate bolted service plates with sparse rivets tied to each segment. | Replace the whole plate. Individual rivets need no inventory or damage state. |
| L07 | Intermediate tube | Connect the second muzzle to its own receiver with a continuous open liner. | Project the bore backward to the middle seat and inspect the gap to its neighbors. |
| L08 | Far barrel | Keep the far barrel independent of the center jacket to allow a separate return stroke. | Cycle it while the other two remain forward and inspect the intervening gap. |
| L09 | First transition | Step from the narrow jacket to the first energized unit through a locating seat. | Verify both diameters center on the same axis before attaching a collar. |
| L10 | Cyan ring pair | Show charge on two recessed cyan bands separated by a dark insulating strip. | Quench one stage. Both strips on that stage should dim together. |
| L11 | Collar housing | Enclose the field winding in a split sleeve so a damaged stage can be exchanged. | Open a service path beside the sleeve while the adjacent tube remains installed. |
| L12 | Lower collar row | Repeat the collar train on each lower bore with the same pitch in ship space. | Measure physical spacing and keep the apparent foreshortening in the shot. |
| L13 | Near gold chamber | Buffer the near sliding carriage by displacing honey through a restricted return path. | Check that a depleted damper inhibits full-power fire and that the hull still takes impulse. |
| L14 | Middle gold chamber | Damp the middle carriage separately so its return can lag a neighboring shot. | Fire a staggered salvo and observe each return position independently. |
| L15 | Far gold chamber | Take the far carriage load into its own cylinder and fixed receiver seat. | Check full rearward travel against the truss and the adjacent service manifold. |
| L16 | Chamber edge | Retain seals along the chamber edge with a rigid metal rail around the amber volume. | Inspect the rail at both stroke limits. The moving rod must stay inside its guide. |
| L17 | Receiver frame | Constrain the translating jacket with fixed guides that elevate with the gun. | Test the complete recoil stroke at both elevation limits without clipping the bed. |
| L18 | Breech housing | Seat and lock the near breech before transferring reaction force into the carriage. | With the closure open or the rammer engaged, inhibit discharge. |
| L19 | Middle receiver | Accept a round at the middle receiver and confirm its own lock state. | Jam this feed and verify neighboring loaded tubes retain their own status. |
| L20 | Far receiver | Align a third loading seat behind the far barrel even where smoke hides it. | Remove the smoke and trace a continuous path from transfer tray to bore. |
| L21 | Diagonal bed | Route bearing reactions through diagonal members to the deck foundation. | Follow each end into solid support and inspect the moving carriage above it. |
| L22 | Vapor at the base | Show a short vent plume when a cooling valve opens if steam is the chosen explanation. | Isolate the vent and check the plume stops. The painting alone cannot identify its fluid. |
| L23 | Elevation wheel | Turn the transverse trunnion from an elevation drive through the large toothed wheel. | Move the drive one increment and compare wheel angle with all supported barrels. |
| L24 | Spokes and web | Connect the outer teeth to the hub through open spokes to transmit torque. | Rotate the wheel through one turn. Fixed braces must stay out of every opening. |
| L25 | Bearing cap | Hold the shaft on a fixed bearing shell while the trunnion rotates inside it. | Inspect the bearing center under elevation and check the shell stays on its support. |
| L26 | Shaft end | Protect the outboard shaft end with a removable cap until a drive coupling is confirmed. | Remove the cap for inspection without detaching the bearing shell. |
| L27 | A-frame | Spread pivot loads through two angled legs into spaced feet that resist overturning. | Remove one foot and reject a loaded mount with an unsupported leg. |
| L28 | Base race | Allow limited traverse only within the clear angle between crane and command tower. | Sweep the complete gun and rear overhang. Stop before either structure is touched. |
| L29 | Far crane post | Support the far bridge end clear of receiver travel and service access. | Move both trolleys to that end and inspect the load path down to the hull. |
| L30 | Near crane leg | Carry the near truss end on an open lattice column outside the ready rack. | Lift a round vertically and check its sling misses the nearest diagonal. |
| L31 | Bridge truss | Span the loading area with a stiff truss carrying the trolley rails. | Traverse the hoists through their assigned ranges without crossing a truss member. |
| L32 | Overhanging cap | Stop a trolley before its wheels leave the rail at the overhanging end. | Command excess travel and verify the carriage halts before the cap. |
| L33 | Upper chain | Route a flexible service line over the truss with a visible sag between anchors. | Check the lowest sag clears the trolley and keep its purpose unassigned if unconnected. |
| L34 | Inner trolley | Position the smaller hoist along the inner rail for handling tools or a light load. | Reserve its rail interval before moving the outer hoist into a shared region. |
| L35 | Small suspended weight | Suspend a hook block beneath the small trolley to pick up service fixtures. | Check that an empty hook returns to a safe height before trolley travel. |
| L36 | Outer trolley | Carry the paired lifting chains along the outer rail to the transfer position. | Reserve the drop zone and stop short of the inner carriage. |
| L37 | Twin chains | Lift both ends of the sling together to hold a heavy load level. | Detect uneven payout and halt transfer before the load tips into the rack. |
| L38 | Suspended load | Deliver a captive load onto a supported cradle. Its identity is uncertain in the painting. | Require a matching load type and confirmed support before releasing the sling. |
| L39 | Ready rack | Hold rounds upright with individual restraints until a hoist takes their weight. | Remove one round and show an empty socket. A tilt cradle must align it before ramming. |
| L40 | Crane foot | Anchor the crane column to deck structure beyond the ammunition footprint. | Check that the foot stays attached while the nearest round clears its restraint. |
| L41 | Aft stays | Brace the rear rig with tensioned stays outside the main lifting corridor. | Sweep both crane and secondary gun against the cable envelope. |
| L42 | Forecastle lip | Extend the bow work platform beyond the lower courses while tying it back into the hull. | Inspect its underside for support and check that the muzzle line clears the deck. |
| L43 | Guardrail | Protect the bow walkway with spaced upright rails and leave access at working points. | Check crew passage and the lowest allowed firing angle. |
| L44 | Bronze gunwale | Cap the armor with broad bronze plates following the deck edge. | Replace one damaged section and preserve the neighbors and rail anchors. |
| L45 | Corner studs | Show plate fixing positions with small corner studs and restrained wear. | Check that repeated studs share the plate material and need no separate placement. |
| L46 | Embedded lamp | Light the bow work area through a crossed metal cage. | Switch off the lamp and retain the opaque cage silhouette. |
| L47 | Forward pipe | Connect the recessed forward ports through an optional fluid crossover. | Trace both ends to a declared circuit before allowing flow. |
| L48 | Lower lamp pair | Mark the lower bow edge with paired protected lights visible from beneath. | Darken one lamp and verify the neighboring enclosure remains readable. |
| L49 | Vertical ribs | Stiffen the plate courses with vertical ribs aligned to the frame. | Inspect rib ends from beneath and preserve the route of the service line. |
| L50 | Service boxes | Give the crew access to fittings through latched boxes above the return line. | Open a lid and test reach without intersecting a handrail or pipe. |
| L51 | Main return line | Carry spent coolant back from the gun service manifold if this is the selected return circuit. | Disconnect a union. A visible pipe gap must interrupt that branch. |
| L52 | Deck flame | Use a short flare as a local feedback cue only after choosing a vent or damage event. | Clear the triggering event and check the flame fades without applying a second damage event. |
| L53 | Caged side lamp | Illuminate the crane-side work position behind a protective cage. | Check the cage casts a shadow while leaving the service face legible. |
| L54 | Aft line | Route the aft return around the crane foot and back through the hull. | Isolate the branch and confirm the hoist stays mechanically attached. |
| L55 | Bilge steps | Step the lower armor inward to carry the deep hull down to a narrow keel. | Inspect the section at each station for an unsupported outer course. |
| L56 | Keel recess | Reserve a recessed access aperture beneath the keel for servicing hidden fittings. | Keep it unpowered until a connected intake or exhaust is established. |
| L57 | Bridge decks | Stack command, observation and signal levels beneath the lookout for sight over the gun deck. | Check the forward view past the hoist at working and parked heights. |
| L58 | Bridge windows | Give the pilot a broad recessed view beneath a projecting brow and shield the lower signal lamps. | Trace the pilot sightline and check the brow remains visible above the darker watch level. |
| L59 | Mast and yards | Raise a lookout and signal yard above bridge smoke for communication and spotting. | Compare mast visibility with active funnels. Avoid assuming a specific sensor range. |
| L60 | Rear boom | Serve the aft deck with a smaller handling boom if its pivot and cable path can be established. | Check a suspended load against the stays and secondary mounts before enabling travel. |
| L61 | Secondary gun | Cover the stern with independently trained secondary guns below the crane line. | Reject firing arcs through the boom, rigging and neighboring tubes. |
| L62 | Stern projection | Support an aft lookout or access walk on a short bracket beyond the last enclosed deck. | Verify a continuous walking surface and support beneath the projection. |
| L63 | Stern taper | Reduce mass toward the transom in stepped courses while keeping the last gun supported. | Check every gun foot still lands on a complete deck course. |
| L64 | Dark exhaust | Carry exhaust up from the funnel mouths and let the wind shear the plume aft. | Stop the source and verify old smoke drifts away without spawning new puffs. |
