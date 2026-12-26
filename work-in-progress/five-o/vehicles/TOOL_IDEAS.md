# Ideas for the remaster tool (asked for by the user, 24 Dec 2026: "more options, more situations its good under, faster, better, right more on the first time")

To be handed over as suggestions once the car is done. Each line names the fault or delay in this project it comes from.

## Right the first time
- `have a grey part beside its photo before any paint` (greypart.py here): checks passed on a water pump, bracket and tensioner that were visibly simpler than their photos.
- Pick color spots with a picture and a ruler (spotview.py here): 12 of 26 first spots lay on an edge or a highlight.
- WRONG PAINT and WRONG SIZE should fail a build, not only be printed: far levels wore paint from the other side of a part.
- Compare from the photo's real camera direction, not only front/side.
- Clash check between models that mount together (clash.py here).
- Every opening must be real, at every level where it is wider than a few pixels.

## Faster
- Bake and paint only the parts that changed; per-part texture runs still need the whole model baked once.

## More situations
- Vehicles: assemblies that swap, moving parts with pivots, sheets by material.
- Weapons (after the Kobra and the AR200).

## Collected on the engine (December 2026)
Built and in the tool already: sizes from paper first (size_check), outline through the photo's own camera (pose_check), shine classes + studio tent (paint_check), refusal of small or dark photos, close framing of small pieces, one picture per part from several photos.
Not built yet:
- **Clash check between models that mount together** (Vehicles/clash.py works, only for the engine): found the steering pump's bolt inside the timing cover's bolt and a wire through the idler post. Make it a check with a `mounts` list.
- Part finder: part number in, sharp product photos + catalogue sizes + manual page out, each with its source. A file of catalogue rows so quotes are copied, never typed.
- Workshop-manual finder (year + model + system -> drawings, torques), data-sheet finder that renders the drawing page.
- Right-version check: year/engine/superseded numbers of the photo against the reference; one photo of the part mounted.
- Color fit from the photo spot by itself (tonefit.py), quick finish test before a full run (fintest.py), own shade per swappable part (ownshade.py).
- Shape solver from several photos at once (brfit), bent sheet-metal builder (`bent`), belt length as a check of the pulley layout.
- Numbered grid picture for choosing spots; model drawn through the photo's camera beside it.
- Lists refresh by themselves when a list script changed (bit me three times: checks read yesterday's list).
- Warn when a piece got simpler than its sharpest photo shows: count edges inside the outline on both sides. The idle valve passed for weeks as a box with a closed peg.
- Bake only the parts that changed.
- Painted rings and marks take their center from the piece itself, never from a typed number: after a size fix two pulleys had their rings beside the middle.

## Style matcher (asked for by the user, 25 December 2026) - to be built with the other tool work after the car
"another tool for realistic remaster to mimic the style of another game's models, its attention to detail, texturing, poly count, part count and visibility, etc"
- **Study**: point it at a folder of another game's models (GLB/FBX/OBJ plus textures, files the user already has). It writes a style sheet of measured numbers, one per class of prop (small, furniture, vehicle, weapon): triangles by size and by level of detail, triangles spent on round things (sides per circle by radius), smallest detail that is real shape against what is only painted, bevel widths, number of separate pieces and materials, texture size in pixels per metre, which maps there are, color / roughness / metal ranges, contrast of wear and dirt, baked shadow or not, how far away each level and each small part disappears.
- **See**: a contact sheet of the studied models from the same cameras and light as ours, whole and close up, so the numbers can be judged by eye.
- **Build to it**: the style sheet replaces the tool's own limits (triangle ceilings, sides of circles, texel density, bevels, wear amount, what is modelled and what is painted). Real sizes, parts lists and photos stay the source of the shape: the style only says how much of it is shown and how.
- **Check**: `style_check.py MODEL SHEET` measures the finished model with the same code as the study and names every number outside the range of the studied models. Must be able to fail: a model of the other game passes its own sheet, a model of a different game does not.
- Needs at least about ten models of a class before a range means anything; with fewer it says so. Nothing of the other game is copied into ours: only numbers leave the study, no shapes and no textures.
- **First test (user, 25 December 2026: "to test it, after were done with model lets make a version in the style of original sr2 assets")**: once the Five-O is finished, study SR2's own vehicles (the original Five-O first, then enough other cars for a range) and build a second Five-O in that style from the same source shapes: SR2's triangle count and levels of detail, its split into parts, texture sizes and look. Show it beside the original and beside the detailed one. A separate version: the detailed car stays as it is.
- **Added after the user asked what would make it better (25 December 2026)**, most useful first:
  1. *Blind line-up*: our model in a row with the game's own, same light, camera and distance, no labels. The user (or a fresh look) picks the odd one out; if ours is picked, name why and go again. This is the pass mark, the numbers only lead there.
  2. *Look inside the game*: tints, vertex colors, shaders and light change what a texture shows (SR2: see tint.py and the original-look renderer). Study pictures come from the game's own look, not from bare texture files.
  3. *Where the triangles go*: share per part (wheels, outline, interior, underside), not only the total; what is shape, what is painted, what is left out.
  4. *Texture habits*: shared sheets, mirrored and repeating parts, texture pixels per part, hard and soft shading on edges, how lettering and brands are done.
  5. *Shape habits*: how far proportions leave the real thing (thicker rims, chunkier handles), measured where the real product is known.
  6. *Importance classes*: held or driven, touched, background. Each has its own budget; never one average over all.
  7. *Strength setting* 0-100 from realistic to the game's style, and each studied game saved as a named profile that can be reused.
  8. *Honest study*: leave out collision and helper meshes, count far levels apart, use middle values and ranges, name odd ones out. Self-test: study most models, the ones left out must pass, another game's must fail.
  9. *Game limits*: material slots, bones, texture sizes and vertex formats the target game accepts, so that a matched model can also be loaded.

## Found while rebuilding the intake top and the brackets (25 December 2026)
- **Places from many photos.** Ten photos of one casting, their cameras solved together from points seen in several of them, then the model drawn back through every camera over its photo. Outlines that do not sit on the photo's edges show at once. Worked here for the intake head, manifold, throttle and bracket (scratch: plsolve, pl, plover, ovd). Wanted: `remaster.py solve PHOTOS POINTS` and `remaster.py over MODEL`.
- **A flat part laid flat.** Four bolt holes with known spacing turn a slanted photo of a pressed plate into a millimetre drawing; its outline is then read off directly (scratch: abr2). Wanted: `remaster.py flatten PHOTO HOLES`.
- **Bent sheet builder.** Pressed brackets as one sheet: a bent line, an outline along it, folded edges, pressed ribs, holes (cast/sheets.py). Replaces brackets put together from slabs.
- **Read the page, not only the picture.** Captions name the part, its years and whether it is the maker's own or a copy; the same page often shows it from more sides. Twice here a part had been modelled after the wrong photo: a fuel rail guard taken for the cable bracket, and an aftermarket alternator bracket taken for Ford's. The check should ask for each own photo: whose part is it, for which years, what does the caption say.
- **Invented connections.** The exhaust return pipe had been guessed and ran through a coil. The check should ask for every pipe, hose and wire: where does each end go, and which photo or drawing shows it.
- **Print and cast letters by place.** Labels and raised letters are put where a ray through the solved camera meets the model, so they sit where the photo shows them.

## Found while rebuilding the exhaust valve and recasting the small round parts (26 December 2026)
- **Round things get their sides before the reducer, not after.** (In the tool now: `kit/cast.py`, rule "ragged wall" in `round_check.py`.) Every barrel, collar, pipe and bore is drawn with the few even flat sides it will end up with, separately for each level; the reducer can then only take whole strips away. Crowded bodies: bosses are left out and laid on afterwards.
- **Wireframe sheet.** Every review sheet should show each part as wireframe beside its shaded picture (scratch: wire.py): the user saw the ragged triangles there at once, the outline check never did.
- **Same-side pair.** The model drawn from exactly the photo's side, next to the photo (scratch: viewat.py), shows wrong steps and missing bends that an outline match misses.
- **Loose-part photos joined into the solve**, two photos of one step read together for its height, bent pipes solved as one line in space from several photos (egrsolve).
- **Saved camera goes stale**: after a shape changes its saved photo camera must be solved again before it is judged.
- **Part number must match the photo's variant.** The first exhaust valve was the older kind; the number decides, and maker shops (Ford.com, OEM dealers, eBay lots) have large pictures by number.
