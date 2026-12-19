---
kind: reference
area: assets
status: draft
last_verified: 2026-12-18
---

# Skybattle and Leviathan material choices

Use these targets alongside the [anatomy](ship-anatomy.md) and [render findings](ship-comparison.md). Each row identifies a facing or effect in the painting. It does not specify crafting cost, structural mass, gameplay behavior or an implemented block. The [machine sheet](../assets/concept/concept-blocks-sheet.jpg) pairs copper coils with yellow casings and cold blue light. The [project palette](assets-and-models.md) and [texture generator](../../scripts/generate_assets.py) give comparison samples.

**Directed** records an explicit choice. **Likely** means repeated visual cues support the family. **Tentative** leaves alternatives open. **Effect** describes a transient appearance. Names without texture paths describe art targets. For Neutron andesite compare `neutron:block/andesite_hull`, for brass compare `neutron:block/brass_casing`, for the beam windings compare `neutron:block/accelerator_coil` and for cyan inserts compare `neutron:block/neutron_crystal`. These are palette references. Blender can use a separate original tile to respect the UV scale of a small fitting.

At 6× follow the material across a joint. At 10× compare matching faces with the marker hidden. Move the view if the saved marker falls on a shadow or fitting. Read the full assembly again to rule out light spill. A yellow highlight on iron alone cannot identify gold.

Run `just ship-inspect` and open `.agent-tmp/ship-audit/skybattle-materials.html` to compare packed base tiles at 10×. For Leviathan use `just ship-inspect --scene super-cannon` and `super-cannon-materials.html` in the same folder. Each sheet shows the linked ship and terrain PNGs before emission, lighting and grading. Below the tiles, the final column groups the rendered colors by the ship material at each sampled point. Each RGB triplet is the rounded median per channel from the PNG at those grid centers. Fog, edges and occluding effects remain in the image. Use a matching scene and still. Compare Recoil gold with Gantry brass and Breech gold with Gear brass. The honey color comes from a procedural field, so use L13–L16 in the paired viewer.

Below the tiles, the inspection table pairs the proposed material with the first ship polygon under each marker. The last column counts materials across a 9 × 9 patch centered there. Each ray passes through a pixel center on the 1344 × 756 comparison grid. This samples the saved flagship geometry, including glass. It omits fog, effects, other ships and light transport. An empty hit on a shield or exhaust marker is expected.

**Skybattle examples.** S44 hits Breech gold on all 81 rays. S29 hits Gear brass on 79 rays and the belt behind the rim on two. S12 hits Warm hull steel on all 81 rays. S46 at (433,349) hits a cyan filament on 13 rays. S47 at (562,336) hits Collar gold on 70. At S48 the old point (543,338) landed on gold. At (521,344) the camera now sees rolled copper. Two pixels right it hits Winding copper on 22 rays including the center. Compare those raised ribs with a Neutron accelerator coil before considering flat cut copper. S49 at (547,348) hits the dedicated Cyan conductor on 18 rays. The old coolant tile introduced orange corners along the stripe. The new insert represents a possible crystal bus. Check its glow against a pale non-emitting glass strip in shadow before choosing a game component.

Two tentative brass targets remain open. The small S14 rim uses darker cast bronze to keep the hole readable against the plate. S26 uses two gold straps on each of the first two hoods. The two lowest mounts have blue-grey steel cheeks. Compare each with the brass casing tile under neutral light before adopting either substitute across the ship.

**Leviathan glass and gold.** A solid raw gold block could explain the warm mottling in L13–L15. The narrower straight rims and the change from dark seal to bright pool favor a separate Neutron sight glass with a gold frame. The current model uses one procedural surface for both liquid and glass. A cutaway or second angle showing opaque plates would change the choice. After widening the joints the old far marker at (675,399) hit gold. At (680,399) the center and 71 of 81 local rays hit glass. For L46 the center hits the recessed pane while 46 of 81 rays hit iron. Compare its uncovered orange center to L48 before proposing a different lamp block.

**Leviathan fittings.** L16 at (842,381) hit the new bronze shoe. Moving three pixels up and one right locates the gold retaining rail at (843,378). L35 and L38 are tentative brass interpretations. Both bodies use Gantry brass with iron slings and bronze caps. Compare the muted yellow against the L39 brass cases and brighter gold tips before inferring common ammunition.

## Skybattle stern and deck

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| S01 | Blackened iron over Neutron andesite | Likely | Dark square courses with warm narrow edges. Preserve the return through the blue shield. |
| S02 | Iron grille and recessed charcoal backing | Tentative | The vertical black slots need depth and a separate top lip. Compare a vent with a painted stripe. |
| S03 | Cut copper post and brass cleat | Likely | Red upright meets a honey-colored projecting cap. Check below the cap shadow. |
| S04 | Dark oak planks | Likely | Long brown end courses change direction at the stair. Compare the grain with the crates. |
| S05 | Wooden crate with oak battens | Likely | The center is dark wood. The model uses the oak rail finish under a fresh oak brace. Keep the corner grain visible. |
| S06 | Neutron brass facing over timber | Tentative | Yellow edge and dark lid seam interrupt the brown boxes. The model uses gold trim around a dark inset with a separate bright knob. |
| S07 | Cut copper case | Tentative | Red return and orange top could also be painted wood. Look for edge bands. |
| S08 | Pale iron service doors on andesite | Likely | Grey slabs and dark panel joints enclose brass fittings. Compare with the warmer deck. |
| S09 | Sooted iron lips over stove plates | Tentative | Squared mouths and cool dark bands survive the exhaust. Look for a hollow throat. |
| S10 | Steam mixed with soot | Effect | Pale broken edges reveal sky through two plumes. Check against opaque white cubes. |
| S11 | Dark oak fascia | Likely | Thin brown parallel courses above larger armor squares. Preserve separate board ends. |
| S12 | Warm Neutron steel and andesite plates | Likely | Square panels show warm grey centers and narrow lit seams. Keep rivets subordinate. |
| S13 | Brushed brass belt | Tentative | Ochre shadows and diagonal yellow streaks repeat at block pitch. Compare against S44 gold under equal light. |
| S14 | Brass bezel with iron plug | Tentative | A thin yellow rim encloses a dark hole. Verify the opening against the hull seams. |
| S15 | Brass shrouds over iron sockets | Likely | Paired warm edges surround recessed charcoal faces. Keep some rim in shadow. |
| S16 | Copper pipe and bronze unions | Likely | Salmon highlights wrap the red elbow below the boxes. Preserve the joint breaks. |
| S17 | Blackened iron and spruce shelf | Tentative | The lowest course retreats under a narrow brown reveal. Check with the key removed. |
| S18 | Oak planks with bronze straps and iron stiles | Likely | Upright grain crosses dark horizontal braces. Avoid stretching a single board. |
| S19 | Iron jacket, pewter ribs and bronze band | Tentative | A narrower dark exhaust lip follows the sloping drum. The upper mount disappears into shadow. |
| S20 | Iron drum, brass strap and blue-grey enamel | Tentative | A pale return stays muted below a gold line. Compare passive enamel with tinted glass. The amber end may be a lens. A separate weakly emissive diffuser interprets the pale underside, which could also be reflected light. |
| S21 | Oak catwalk with brass posts and iron rails | Likely | Thin lit uprights and darker floor slats span a gap behind the gun. |
| S22 | Copper header with brass clips | Likely | Pink raised pipe catches one continuous highlight interrupted by unions. |
| S23 | Brass-edged iron ports | Likely | Repeat the nearby S15 rim on the forward bank. Check that distance softens the contrast. |
| S24 | Andesite armor with brass trim | Likely | The yellow belt turns up beneath smaller dark plates. Continue the seam through the taper. |
| S25 | Iron foot with brass cap | Tentative | A short gold-brown end emerges from shadow. Its connection remains unclear. |
| S26 | Iron tube with brass trunnion straps | Tentative | A dark hood rises from paired yellow edges. Compare the lit side with the bore. |
| S27 | Andesite battery and copper plinths | Tentative | Repeated low grey blocks sit over warmer bases. Haze weakens the material evidence. The model uses pewter on the forward tubes. |
| S28 | Spruce rail, brass caps and iron horns | Tentative | Small warm uprights sit above the taper. Silhouette gives better evidence than hue. |

## Skybattle drive and weapon

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| S29 | Worn Create-style brass | Likely | Broad brown-gold teeth surround dark gaps. Compare tooth tips with S44 under the same key. |
| S30 | Worn brass with iron axles | Likely | Smaller wheels share the large gear's edge color. Preserve the darker centers. |
| S31 | Iron outrigger with andesite cap | Tentative | A grey straight member crosses a bronze housing. Three bearing steel ribs approximate the pale strips over the darker cap. |
| S32 | Iron collars with andesite ridges | Likely | Pale narrow facets recur around the dark bearing. Separate the collars in shadow. |
| S33 | Weathered copper plate | Likely | Red-brown hatches have dark corners and bright rivets. Compare their brown shade to the red header pipe. |
| S34 | Minecraft gold facing | Tentative | Three yellow flats over copper look nearer the breech than the ochre gear. Compare the dark cut end, muted tread and striped risers separately. Bright brass under stronger light remains plausible. |
| S35 | Gold facing and iron key | Likely | The square dark recess is framed in yellow. Test its visibility at delivery size. |
| S36 | Dark iron hub and iron paddles | Tentative | Pale edges follow the grey flats to the stepped tips. Andesite may also explain the grey. Copper at the hub may be reflected light. |
| S37 | Iron paddles with bronze key | Tentative | The far blade repeats the near blade's stepped silhouette. Check for stronger haze. |
| S38 | Shaded copper return | Tentative | The dark lower strip follows the casing. Test light occlusion before adding another material. |
| S39 | Red copper courses with black iron seat | Likely | Deep red panel breaks run under a shaded horizontal shelf. Keep the red darker than the small pipes. |
| S40 | Andesite cheek with iron edge | Likely | A pale continuous incline borders a darker triangular inset. Check the edge without bloom. |
| S41 | Gold pin in a bronze bearing | Tentative | Bright square boss enclosed by a recessed dark frame. A brass center would also fit. |
| S42 | Tinted glass over cyan crystal gauges | Tentative | Narrow teal graduations in twin dark wells suggest a lit scale. Compare against a liquid column. |
| S43 | Blackened iron rings and cyan crystal pilot | Likely | A pale vertical streak sits inside the cyan square. A 16 × 16 emissive tile suggests a crystal behind the face. Keep the rim values distinct. |
| S44 | Minecraft gold facing and gold lugs over iron | Directed | Yellow shelves, ochre risers and pale edges wrap the charcoal breech. Keep these brighter and yellower than S29 brass. |
| S45 | Copper returns, oxidized iron clamps, brass trim and possible sight glass | Tentative | Dark arches have narrow ochre edges. Two green glints flank a warmer one. Compare a Neutron indicator behind glass with reflections on a bronze rail under a moving light. |
| S46 | Iron channel and cyan crystal insert | Tentative | A fine cool line sits between dark lips. Test for emission with the key off. |
| S47 | Gold accelerator bands | Likely | Repeated yellow faces turn across the broad diagonal shoulders. Compare sunlit and shaded stations. |
| S48 | Neutron accelerator coil copper | Likely | Close red ribs repeat between yellow bands. Trace them over the diagonal. |
| S49 | Cyan crystal bus in an iron channel | Tentative | The two luminous paths disappear under the clamps. A reflective rail alone may read grey in shadow. |
| S50 | Dark iron cap with narrow gold lip and crystal seal | Tentative | The last yellow edge vanishes in white bloom. Check the material with the flash disabled. |

## Skybattle effects and ammunition

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| S51 | Ionized flecks | Effect | Isolated white squares separate from short cyan rays. Inspect away from the clipped center. |
| S52 | White beam and cyan corona | Effect | A white core sits between narrow cool fringes. Maintain an unbroken axis. |
| S53 | Translucent blue wavefronts | Effect | Pale broken arcs expose sky between the beam and their rims. |
| S54 | Grazing cyan shield emission | Effect | The sky remains warm behind the shell. Increase brightness toward the limb. |
| S55 | Stepped translucent lattice | Effect | Hexagonal lines dim above the deck. Preserve the small square increments at the crown. |
| S56 | Amber flare and cyan field response | Effect | Separate a hot center and sparks from the two cooler rings. |
| S57 | Decaying cyan ripple | Effect | Fainter rings have no hot core. Compare their brightness with S56. |
| S58 | Iron rim, smoked glass, pale metal and copper fins | Tentative | A dark center sits inside a lighter rim. Separate the pale side from the pink wake. Red fins could also be painted iron. The rim and the ivory tile use a slight emissive lift for readability in shadow. |
| S59 | Pink and amber exhaust with cooling ash | Effect | The pale low round sits above the pink strike. Its amber motor grades into a separate grey trail. Check both motor directions under the target and separate the five flanking tips from incoming smoke. |
| S60 | Cyan discharge against dark armor | Effect | Fragments cross the cool rim. Dark returns and warm panels below the bridge suggest solid iron or Neutron andesite with bronze caps. The warm patches are darker than clear sky. Compare the brass belt, copper pods and amber windows against shaded iron with strike light off. |

## Leviathan barrels and cradle

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| L01 | Blackened iron muzzle | Likely | Follow the charcoal bottom edge through the white flash. Only its front edge catches firelight. |
| L02 | Iron muzzle with inset liner | Likely | The second square mouth repeats the dark lower lip under a stronger orange wash. |
| L03 | Blackened iron | Tentative | The far corner is nearly lost in sparks. Use the other two mouths to resolve the silhouette. |
| L04 | Neutron andesite hull facing over iron | Likely | Cool square plates keep dark margins even where the top edge reflects flame. |
| L05 | Recessed iron rail | Likely | A long shadow breaks the face above the underside and crosses multiple tile boundaries. |
| L06 | Flush iron pins | Tentative | Small paired dots repeat at the margins. Separate fixed dots from airborne sparks. |
| L07 | Matching iron jacket | Likely | The warm strip ends at the smoke and shares the upper barrel pitch. Test with flash off. |
| L08 | Soot-stained iron | Tentative | The darkest tube has a faint straight return below the plume. Avoid a solid black fill. |
| L09 | Create-style brass stop | Likely | A dull ochre band with clipped corners stays darker than the hydraulic run. |
| L10 | Neutron crystal strips in an accelerator coil | Likely | Twin narrow cyan edges separated by a dark channel stay bright beneath the tube. |
| L11 | Brass casing with iron spacers | Likely | A thick umber shoulder interrupts two blue pairs. Retain a dark step on both sides. |
| L12 | Crystal inserts and brass | Likely | Cyan edges repeat under the farther jackets. Check the gap through steam. |
| L13 | Gold rails around honey behind sight glass | Likely | Yellow edges enclose mottled amber. Avoid white glints large enough to divide the fluid into bars. |
| L14 | Honey and gold trim | Likely | The shaded run still has lighter pools and a fine continuous yellow edge. |
| L15 | Honey behind smoked glass | Tentative | The shadowed run is darker. Keep the same honey tile and vary its glow across the cradle. |
| L16 | Gold retaining strip | Likely | Narrow yellow line across orange pools follows the long edge without changing thickness. |
| L17 | Brass gland and iron seat | Likely | Several brown steps ring the bright chamber where it meets the dark housing. |
| L18 | Andesite casing and iron straps | Likely | Large charcoal faces and a grey raised cap carry the load above the bearing. |
| L19 | Brass socket | Tentative | A thin warm lip separates the middle fluid from the dark mass below. |
| L20 | Brass socket and iron support | Tentative | Smoke hides most edges. Check the repeated shoulder against L17. |
| L21 | Braced iron plate | Likely | Dark slope with a continuous narrow lit edge connects the receiver to the bed. |
| L22 | Escaping steam | Effect | Pale diffuse patches overlap both rail and support. The underlying edges remain visible. |
| L23 | Aged brass cog | Likely | Muted brown teeth remain warm on the shadow side. Compare with the brighter gold rail. |
| L24 | Cast brass web | Likely | Spokes share the rim hue with deeper brown returns and dark open gaps. |
| L25 | Iron bearing cap | Likely | Grey block overlapping the warm web has its own recessed edging. |
| L26 | Andesite axle end | Tentative | Square cool face projects beyond a darker collar. Check for a cast shadow. |
| L27 | Iron A-frame | Likely | Twin dark diagonal legs have grey edge strips and a gap below the shaft. |
| L28 | Iron race with bronze lip | Tentative | A thin warm horizontal course beneath the feet fades into the deck vapor. |

## Leviathan crane and stores

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| L29 | Weathered brass post | Tentative | The fork is muted by steam. Match its outline to the clearer near post. |
| L30 | Brass lattice with iron ties | Likely | Ochre uprights stay lighter than the narrow brown crosspieces in shadow. |
| L31 | Riveted brass truss | Likely | Two bright horizontal edges enclose a darker row of triangular openings. |
| L32 | Bronze stop plate | Likely | Solid rectangular return beyond the last opening with a dark underside. |
| L33 | Minecraft iron chain | Likely | Sagging black line with small repeating sky holes. Check link spacing against the truss. |
| L34 | Iron trolley, brass trim | Tentative | Short square housing beneath the rail reads darker than the moving load. |
| L35 | Brass weight or short shell | Tentative | Round yellow silhouette below two dark lines. Its cargo role is uncertain. |
| L36 | Iron trolley and access plate | Likely | A dark box with a warm stepped border hangs directly from the lower chord. |
| L37 | Iron chain falls | Likely | Two separate linked lines stay dark over the sky. Keep them clear of the boom. |
| L38 | Brass shell with iron sling bands | Tentative | Warm long body broken by two dark transverse bands and a brighter end. |
| L39 | Brass cartridge cases with gold tips | Tentative | Three upright brass bodies have dark bands. Only the two smallest steps on each nose use yellow gold. |
| L40 | Reinforced andesite shoe | Tentative | The leg changes from open lattice to dense grey blocks at deck height. |
| L41 | Tensioned steel cable | Tentative | Fine straight diagonals lack the repeating loops of the lifting chains. |

## Leviathan hull and command decks

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| L42 | Andesite bow armor | Likely | Dark grey blocks turn the corner before the yellow course starts. Keep the square shadow below. |
| L43 | Spruce fence | Likely | Warm square posts carry two thinner rails with clear sky between. |
| L44 | Riveted bronze facing | Likely | Repeated diagonal value changes split muted gold squares. Compare to the brighter chamber edges. |
| L45 | Recessed iron rivets | Tentative | Paired dark points repeat near plate corners even on the sunlit faces. |
| L46 | Redstone lamp with iron grille | Likely | Warm paired diamonds interrupt the bronze course. The frame stays dark against the light. |
| L47 | Weathered copper pipe | Likely | Short red-brown horizontal stretch below the belt with a lighter coupling. |
| L48 | Redstone lamps | Likely | Two bright orange diamonds share a dark border set into the stepped bow. |
| L49 | Iron knees over andesite tiles | Likely | Narrow raised grey uprights interrupt the horizontal seams and cast thin shadows. |
| L50 | Spruce drawers with brass catches | Tentative | Stacked dark rectangular faces carry tiny warm latch marks. Check the depth of the recess. |
| L51 | Copper pipe with brass valve | Likely | Red line turns upward at a square yellow-rimmed junction. Keep its shadow against the hull. |
| L52 | Furnace flame | Effect | Two short hot plumes rise from open slotted grates at the rail break. |
| L53 | Caged redstone lamp | Likely | Hot orange center behind dark diagonals lights the neighboring block edges. |
| L54 | Copper return | Likely | Broken red-brown line follows the narrowing stern beneath the dark belt. |
| L55 | Neutron andesite hull | Likely | Staggered cool grey squares remain individually visible in deep shadow. |
| L56 | Spruce intake with iron louvers | Tentative | Brown recessed gaps appear near the lowest tier. Black shadow alone cannot identify vents. |
| L57 | Andesite command tower | Likely | Grey overhanging slabs repeat with dark rows between them. Keep a stepped outline against haze. |
| L58 | Tinted glass with warm interior lamps | Likely | Scattered amber points sit in longer strips of dark windows. Avoid lighting every pane. |
| L59 | Iron mast with brass yards | Tentative | Thin dark vertical line and short warm bars above the pilot house. |
| L60 | Iron lattice boom | Likely | Narrow grey truss projects behind the brass crane. Background shows through the web. |
| L61 | Iron secondary battery | Likely | A dark straight tube projects from stepped grey plates through haze. |
| L62 | Iron ledge and bronze hatch | Tentative | Thin projection above a warm inset interrupts the stern edge. |
| L63 | Andesite outer tiles | Likely | Grey diagonal knees join the projecting stern to its shrinking tiled courses. |
| L64 | Coal smoke | Effect | Irregular dark clusters trail above the bridge. Retain warm transparent edges against the sky. |
