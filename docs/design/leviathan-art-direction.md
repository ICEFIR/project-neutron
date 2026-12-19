---
kind: reference
area: assets
status: current
last_verified: 2026-12-18
---

# Leviathan art direction and bridge study

Read the [painting](../assets/concept/concept-super-cannon.jpg) beside the [Cycles still](../assets/concept/render-blender-super-cannon.png). The [component table](ship-comparison.md#leviathan) covers all 64 landmarks. This study asks what links those landmarks into a battleship. Coordinates use the painting’s 1344 × 756 grid from the upper left. The drawing supplies one perspective. It cannot establish exact dimensions, the number of rooms or the hidden face of the superstructure.

## What holds the composition together

The eye should meet a hot white discharge, follow three dark barrels through cold cyan rings to amber chambers, then take in the immense ship carrying them. The crane stretches across empty sky. Its near leg cuts vertically across the much softer tower and establishes depth. The low deck, enormous wheel and tiny windows supply three different scales. The design depends on the dark hull being large enough to outweigh all that light.

At thumbnail size check for four connected masses. The barrel group makes one descending diagonal. The crane forms an open triangle with the deck and cables. The command tower is a narrow, nearly continuous charcoal silhouette inside that opening. The armored underside extends far beyond it before turning up under the secondary guns. If the tower reads first as a pile of bright balconies, more windows and a taller mast will amplify the error.

## Perspective and proportions

- The outer painted muzzle centers are about (325,154) and (210,276). Their separation is about 168 pixels. The corresponding frame origins (338,166) and (220,257) are about 149 pixels apart. An origin can sit behind the visible hot lip. Compare the lit area, square corners and dark underside separately before changing pitch.
- The gun deck starts near (448,482). The stern projection at (1264,525) gives a projected run of about 817 pixels. The keel recess at (818,692) lies roughly 190 pixels below the straight line through those two landmarks. This is a measure of screen weight. The painted keel recess is well forward of the model marker at (908,695). The two points do not prove where the real center of buoyancy would be.
- The mast at (1056,292) is about 178 pixels above the deck at the rack. The painted tower is nested inside the crane. Its visible width changes when the hanging weight, wheel and leg mask it. Measure each exposed edge separately. The topmast can be within three pixels and still sit over the wrong shape.
- Keep the visible rail height, case diameter, crew window and ladder spacing consistent within each depth plane. A near case and a distant window need different projected scales. Check the camera from above and along the ship before inferring a longer room from a painted ledge.

## Bridge, from mast to waterline

| Region to inspect at 10× | Evidence in the painting | Interpretation, construction and test |
|---|---|---|
| Mast and yards, 1036–1077 × 275–310 | A fine upright, several short warm horizontal strokes, tiny diagonals and a pale sky gap below the boom. | Signal and lookout equipment. Keep a solid central post. Use fine iron stays and a short brass yard. Lose contrast into smoke. A solid black spike or a tall illuminated crown competes with the crane. |
| Lookout, 1034–1077 × 311–332 | A narrow charcoal hut with a few small points of warm light under a projecting flat roof. An open lattice extends left behind the lifted weight. | Make a small watch station on a narrower pedestal. Keep at least one clear opening between the upper yard and roof. The weight belongs to the crane, so its two chains must pass in front of this structure. |
| Upper shelter, 1010–1090 × 332–365 | A compact dark neck widens into a heavy overhang. The left corner projects conspicuously beyond the wall under it. The right disappears behind the crane leg. | Use full-block iron and andesite walls, one deep roof and short stepped corner cheeks. Test the outline without railings. A thin repeated stripe cannot supply this overhang. |
| Pilot band, 1000–1086 × 362–397 | A dark horizontal recess wraps the corner. Thin vertical mullions split a few honey-colored glints. A broad grey strip supports it. | A forward observation deck needs a sightline over the handling deck. Recess dark glass between square piers. Put short narrow glints behind it and retain a dark center. Keep the glazing subordinate to the much brighter recoil fluid. |
| Lower command box, 1035–1078 × 390–438 | The wall remains substantially solid under the projecting bridge. One small orange pair stands out low in the face. The slanted side appears to turn into the shadow behind the crane. | Suggest armored communications rooms. Carry vertical corner piers through two courses. Interrupt them only where a maintenance gallery is legible. Compare the area of warm pixels with the long dark strip above. |
| Side cabin, 1074–1114 × 406–442 | A distinct reddish cap and a few warm squares break the near silhouette beside the larger room. The crane leg hides the far end. | A separate service bay is plausible. A copper hood over inset glass gives the cue without turning the whole deck orange. Check that it attaches to the wall and clears the hoist. Its function remains uncertain. |
| After wing, 1134–1174 × 411–457 | Narrow shelves, mostly dark wall and a few tiny lights recede toward the secondary turret. | Connect the tower to the long low base. Stop open rails at posts and leave clearance around the exhausts. Keep a low, irregular roofline to frame the rear gun. |
| Rear lattice, 1138–1200 × 334–354 | The slim boom crosses smoke. Two stays descend toward the deck with open sky between them. | Use a shallow truss with smaller repeated openings than the main lifting crane. Verify both cable ends. Its exact pivot and purpose are unresolved. |
| Funnel and smoke, 1090–1334 × 94–318 | A dark mass expands up and right. A second trail passes behind the lower boom. Their rims merge into thinner grey atmosphere. | Trace each trail to an uptake. Keep the main source darker than the secondary one. Occlude the far rigging selectively. A uniformly opaque cloud flattens the two cranes into one. |

## Why the tower reads differently

The six levels start at longitudinal stations 27, 29, 31, 33, 35 and 36. Floor pitch is 2.18 units. In the comparison study, continuous projecting deck slabs, repeated rail heights and regular rows of square lamps gave nearly every level equal visual importance. The painting groups the levels into a dark lower block, one prominent projecting pilot deck and a much smaller lookout. Count the interruptions in the outside edge before counting window rows. The visible face matters more than the number of modeled floors behind it.

The exposure study compares the painting, the six-level balcony study and the armored tower in the published still. Resize the displayed still to 1344 × 756 using Lanczos. Convert RGB bytes to greyscale using 0.299 R + 0.587 G + 0.114 B. Use inclusive top-left and exclusive bottom-right crop bounds. The numbers are the 10th, 50th and 90th percentiles rounded down to sample indices. Each crop includes air, foreground obstructions and visible walls. This measures the appearance of the shot, not the reflectance of a material.

| Crop | Painting | Balcony study | Armored tower | Reading |
|---|---|---|---|---|
| Mast 1036,275–1077,310 | 111 / 146 / 174 | 47 / 115 / 123 | 52 / 116 / 135 | The upper silhouette and background both need more atmospheric light. |
| Lookout 1034,311–1077,332 | 79 / 93 / 122 | 56 / 87 / 128 | 49 / 74 / 127 | The lookout is darker. The isolated points of warm light still register. |
| Upper wall 1032,339–1080,387 | 65 / 97 / 118 | 70 / 126 / 175 | 64 / 95 / 113 | The deeper overhang fills the bright gap. All three values are within five levels. |
| Pilot 1035,390–1078,438 | 76 / 96 / 117 | 87 / 113 / 158 | 78 / 90 / 118 | Narrow glints retain a dark center. The middle value is six levels low. |
| Lower wall 1014,437–1096,472 | 76 / 104 / 133 | 46 / 118 / 174 | 44 / 102 / 162 | The median is close. Haze and the dark recesses still span too wide a range. |
| Open air 978,330–1012,364 | 138 / 194 / 224 | 115 / 132 / 144 | 114 / 131 / 142 | Keep the backlit gap beside the tower bright while reducing spill on its face. |

**Published geometry.** The structural deck count and mast station remain fixed. Two levels retain long open galleries. The other four have short slab edges and vertical ribs. The pilot shelter spans seven square bays. A stepped roof and three diagonal supports carry it forward above the armored wall. The lower copper hood shelters three lights. The aft boom has 26 fine diagonals between its chords. Inspect L57 on exposed deck at (1056,398), the corbel at (1054,401), the pilot recess at (1053,379), the hood at (1074,420) and L60 on the web at (1181,342). The open sky between webs is deliberate.

A global exposure change moves the mast and deck in the same direction. They need opposite corrections. Check the geometry in flat light first, then compare the local bridge fill, overhead key and backlit vapor independently. Keep the mast, lifted load and aft gun fixed as registration points. A useful second view looks forward along the crane leg to reveal any floating gallery or hidden support.

## Remaining scene checks in order of visual impact

| Assembly | What gives it scale | What can still break the illusion |
|---|---|---|
| Triple battery and blast, L01–L12 | Three heads in one common frame, long square panel runs, stepped shoulders, narrow cyan seams, hot central fire and translucent pressure rings. | A clipped white disc erases the lips. Smooth tapered flame petals lose the granular orange edge. Preserve enough dark underside to separate the bores. |
| Recoil train, L13–L22 | Honey appears behind glass, framed by gold with bronze shoes and iron braces. A darker far chamber shows the depth of the cradle. | A single yellow finish merges the joints with the fluid. The hidden breech cannot be certified from this shot. Compare near and far glazing under equal exposure. |
| Elevation wheel and gantry, L23–L41 | Open spokes, chunky teeth, broad triangular legs, fine chain links and two offset loads. The large truss frames a far darker secondary boom. | Identical gold on every surface loses scale. Check contact at the gear base, under the trolley and behind both hanging fittings. An exact drive ratio is unknown. |
| Forecastle and hull, L42–L56 | Broad block shoulders over a layered keel, charcoal plates, a thin weathered gold belt, red pipes and a handful of caged lamps. | Keep the deck lip heavy. The belly should have several visible courses in shadow. Preserve the sharp cutback under the forecastle without a featureless black void. |
| Stern, L61–L64 | The small battery and projecting walks are still carried by several stepped courses of armor. | The long upper ledge needs a taper underneath. Preserve negative space at the last muzzle and avoid a solid square transom. |
| Weather and terrain | Warm gaps among storm clouds, small airborne escorts, snow shelves, ridges and a distant valley below a deep keel. | Thin clouds need thickness at their lit edges. Keep a visible strip of valley and small trees for scale. Avoid equally sharp foreground and background. |

For the trailer, verify the three bores through recoil, the hanging chains through travel and the bridge from a second camera. The still supports a visual interpretation of the mechanisms. It does not establish safe moving clearances, an operating crew layout or playable recipes.
