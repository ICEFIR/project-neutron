---
kind: reference
area: assets
status: draft
last_verified: 2026-12-18
---

# Skybattle material choices

Use these targets alongside the [anatomy](ship-anatomy.md) and [render findings](ship-comparison.md). Each row identifies a facing or effect in the painting. It does not specify crafting cost, structural mass, gameplay behavior or an implemented block. The [machine sheet](../assets/concept/concept-blocks-sheet.jpg) pairs copper coils with yellow casings and cold blue light. The [project palette](assets-and-models.md) and [texture generator](../../scripts/generate_assets.py) give comparison samples.

**Directed** records an explicit choice. **Likely** means repeated visual cues support the family. **Tentative** leaves alternatives open. **Effect** describes a transient appearance. Names without texture paths describe art targets. For Neutron andesite compare `neutron:block/andesite_hull`, for brass compare `neutron:block/brass_casing`, for the beam windings compare `neutron:block/accelerator_coil` and for cyan inserts compare `neutron:block/neutron_crystal`. These are palette references. Blender can use a separate original tile to respect the UV scale of a small fitting.

At 6× follow the material across a joint. At 10× compare matching faces with the marker hidden. Move the view if the saved marker falls on a shadow or fitting. Read the full assembly again to rule out light spill. A yellow highlight on iron alone cannot identify gold.

## Stern and deck

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| S01 | Blackened iron over Neutron andesite | Likely | Dark square courses with warm narrow edges. Preserve the return through the blue shield. |
| S02 | Iron grille and recessed charcoal backing | Tentative | The vertical black slots need depth and a separate top lip. Compare a vent with a painted stripe. |
| S03 | Cut copper post and brass cleat | Likely | Red upright meets a honey-colored projecting cap. Check below the cap shadow. |
| S04 | Dark oak planks | Likely | Long brown end courses change direction at the stair. Compare the grain with the crates. |
| S05 | Spruce crate with oak battens | Likely | A lighter frame surrounds a recessed wooden center. Keep the corner grain visible. |
| S06 | Neutron brass facing over timber | Tentative | Yellow edge and dark lid seam interrupt the brown boxes. A pale oak lid is possible. |
| S07 | Cut copper case | Tentative | Red return and orange top could also be painted wood. Look for edge bands. |
| S08 | Pale iron service doors on andesite | Likely | Grey slabs and dark panel joints enclose brass fittings. Compare with the warmer deck. |
| S09 | Sooted iron with andesite caps | Tentative | Squared mouths and cool dark bands survive the exhaust. Look for a hollow throat. |
| S10 | Steam mixed with soot | Effect | Pale broken edges reveal sky through two plumes. Check against opaque white cubes. |
| S11 | Dark oak fascia | Likely | Thin brown parallel courses above larger armor squares. Preserve separate board ends. |
| S12 | Neutron andesite and dark iron plates | Likely | Square panels have charcoal centers and narrow lit seams. Keep rivets subordinate. |
| S13 | Brushed brass belt | Tentative | Ochre shadows and diagonal yellow streaks repeat at block pitch. Compare against S44 gold under equal light. |
| S14 | Brass bezel with iron plug | Tentative | A thin yellow rim encloses a dark hole. Verify the opening against the hull seams. |
| S15 | Brass shrouds over iron sockets | Likely | Paired warm edges surround recessed charcoal faces. Keep some rim in shadow. |
| S16 | Copper pipe and bronze unions | Likely | Salmon highlights wrap the red elbow below the boxes. Preserve the joint breaks. |
| S17 | Blackened iron and spruce shelf | Tentative | The lowest course retreats under a narrow brown reveal. Check with the key removed. |
| S18 | Spruce blade with iron straps | Likely | Upright grain crosses dark horizontal braces. Avoid stretching a single board. |
| S19 | Ribbed iron and andesite | Tentative | Alternating dark sleeves are clearer than the hidden attachment. Compare with a nozzle. |
| S20 | Iron drum with brass fairing | Tentative | Muted long strip and dark end rings show little light spill. Keep the strip passive. |
| S21 | Oak catwalk and brass rails | Likely | Thin lit uprights and darker floor slats span a gap behind the gun. |
| S22 | Copper header with brass clips | Likely | Pink raised pipe catches one continuous highlight interrupted by unions. |
| S23 | Brass-edged iron ports | Likely | Repeat the nearby S15 rim on the forward bank. Check that distance softens the contrast. |
| S24 | Andesite armor with brass trim | Likely | The yellow belt turns up beneath smaller dark plates. Continue the seam through the taper. |
| S25 | Iron foot with brass cap | Tentative | A short gold-brown end emerges from shadow. Its connection remains unclear. |
| S26 | Iron tube with brass trunnion straps | Tentative | A dark hood rises from paired yellow edges. Compare the lit side with the bore. |
| S27 | Andesite battery and copper plinths | Tentative | Repeated low grey blocks sit over warmer bases. Haze weakens the material evidence. |
| S28 | Spruce rail with brass pins | Tentative | Small warm uprights sit above the taper. Silhouette gives better evidence than hue. |

## Drive and weapon

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| S29 | Worn Create-style brass | Likely | Broad brown-gold teeth surround dark gaps. Compare tooth tips with S44 under the same key. |
| S30 | Worn brass with iron axles | Likely | Smaller wheels share the large gear's edge color. Preserve the darker centers. |
| S31 | Iron outrigger with andesite cap | Tentative | A grey straight member crosses a bronze housing. Check behind the propeller. |
| S32 | Iron collars with andesite ridges | Likely | Pale narrow facets recur around the dark bearing. Separate the collars in shadow. |
| S33 | Hammered copper | Likely | Red-brown hatch faces have darker corners and pale rivets. Compare with the brass strap. |
| S34 | Bright brass saddle | Tentative | Broad amber band steps over copper. It could be gilded. Compare with the darker drive gears. |
| S35 | Bright brass rim and iron key | Likely | The square dark recess is framed in yellow. Test its visibility at delivery size. |
| S36 | Dark iron hub and andesite blades | Tentative | Grey stair edges terminate against the valley. Copper at the hub may be reflected light. |
| S37 | Andesite blades with brass boss | Tentative | The far blade repeats the near blade's stepped silhouette. Check for stronger haze. |
| S38 | Shaded copper return | Tentative | The dark lower strip follows the casing. Test light occlusion before adding another material. |
| S39 | Red copper courses with black iron seat | Likely | Deep red panel breaks run under a shaded horizontal shelf. Keep the red darker than the small pipes. |
| S40 | Andesite cheek with iron edge | Likely | A pale continuous incline borders a darker triangular inset. Check the edge without bloom. |
| S41 | Gold pin in a bronze bearing | Tentative | Bright square boss enclosed by a recessed dark frame. A brass center would also fit. |
| S42 | Tinted glass over cyan crystal gauges | Tentative | Narrow teal graduations in twin dark wells suggest a lit scale. Compare against a liquid column. |
| S43 | Blackened iron rings and cyan crystal pilot | Likely | Nested square returns enclose a small luminous center. Keep the rim values distinct. |
| S44 | Minecraft gold facing and gold lugs over iron | Directed | Yellow shelves, ochre risers and pale edges wrap the charcoal breech. Keep these brighter and yellower than S29 brass. |
| S45 | Copper feed with gold ferrules | Likely | Red parallel returns disappear beneath four short yellow straps. Preserve the dark spaces. |
| S46 | Iron channel and cyan crystal insert | Tentative | A fine cool line sits between dark lips. Test for emission with the key off. |
| S47 | Gold accelerator bands | Likely | Repeated yellow faces turn across the broad diagonal shoulders. Compare sunlit and shaded stations. |
| S48 | Neutron accelerator coil copper | Likely | Close red ribs repeat between yellow bands. Trace them over the diagonal. |
| S49 | Cyan crystal bus in an iron channel | Tentative | The two luminous paths disappear under the clamps. A reflective rail alone may read grey in shadow. |
| S50 | Gold rim and crystal seal | Tentative | The last yellow edge vanishes in white bloom. Check the material with the flash disabled. |

## Effects and ammunition

| ID | Material target | Confidence | Evidence and comparison |
|---|---|---|---|
| S51 | Ionized flecks | Effect | Isolated white squares separate from short cyan rays. Inspect away from the clipped center. |
| S52 | White beam and cyan corona | Effect | A white core sits between narrow cool fringes. Maintain an unbroken axis. |
| S53 | Translucent blue wavefronts | Effect | Pale broken arcs expose sky between the beam and their rims. |
| S54 | Grazing cyan shield emission | Effect | The sky remains warm behind the shell. Increase brightness toward the limb. |
| S55 | Stepped translucent lattice | Effect | Hexagonal lines dim above the deck. Preserve the small square increments at the crown. |
| S56 | Amber flare and cyan field response | Effect | Separate a hot center and sparks from the two cooler rings. |
| S57 | Decaying cyan ripple | Effect | Fainter rings have no hot core. Compare their brightness with S56. |
| S58 | Iron nose and pale metal jacket | Tentative | A dark nose precedes a light cylinder and bright exhaust. Check against the backlit terrain. |
| S59 | Pink and amber exhaust with cooling ash | Effect | Hot fragments grade into grey broken trails. Keep particle spacing irregular. |
| S60 | Cyan discharge against dark armor | Effect | Fragments cross the cool rim in front of the silhouette. Check the target separately from the flash. |
