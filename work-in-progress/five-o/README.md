# Five-O police car: where it stands (26 December 2026)

A 2003-2007 police sedan rebuilt part by part, so that every mechanical part can be swapped. Paused here on purpose; pick it up from this page.
**Nothing of the car is finished, published or in the game.** Rough share of the whole car: the engine and gearbox shapes are mostly there, everything after them has barely begun.

## The models it is made of

| Model | What it is | State |
|---|---|---|
| V8Engine | heads, cam covers, coils, exhaust manifolds, sensors | shape mostly done, open faults below |
| V8Block | block, oil pan, filter, starter, engine mounts | shape mostly done, open faults below |
| V8Drive | belt, pulleys, alternator, pumps, compressor | shape mostly done, open faults below |
| V8Intake | intake manifold, throttle, valves, hoses, fuel rails | shape mostly done, open faults below |
| AutoGearbox | four-speed gearbox, drive shaft | shape mostly done, open faults below |
| FiveOFrame, FiveOFront, FiveORear | frame, front and rear suspension | first shapes, not checked by today's rules |
| FiveODoors, FiveODoorsRear | front and rear doors | first shapes; mirrors, frames, handles, speakers and mirror switch criticised by the user, to rebuild from own photos |
| PoliceWheel | steel wheel and hub cap | first shape, none of its 5 parts holds up yet |
| FiveO | body | started |
| FiveOBay, FiveOTrunk, FiveOCabin, PoliceGear | engine bay, trunk, interior, light bar and radio | not started |

Also not started: mounts between the models, bones (wheels, steering wheel, doors, trunk, hood), putting the car together, textures of anything but trial runs, publishing.
The painted game files of the engine models are older than their shapes: texture and export all five again.

## Done on 25 and 26 December

- Exhaust return valve rebuilt from the right variant (5W7E-9Y456-AA), bend and body in one piece; its paint is written, not run.
- Oil dipstick tube rebuilt: its line in space solved from four pictures of the loose part, the engine photo, the hole in the block and the boss on the head (`dippath.json`). It has its foot with stop bead and two seals, sleeve, eye, bolt, wider mouth, cork and ring. Before, it ran straight to the wrong place.
- The block got the round-headed boss with the hole for that tube (`cast/v8block.py`).
- Holes in nearly all castings have even sides; the exceptions are listed under the open faults.
- **A wrong turn, taken back:** all castings had been rebuilt with every round thing drawn in flats first. The user saw that the exhaust manifold was much worse. Measured against the true shapes, most parts had got worse. The smooth versions are back; only idle valve, oil sensor, starter case, throttle body, cable bracket and gearbox tail kept the new way. `castlib.py save()` is smooth by default, `SIDED` lists the exceptions, `cmpcast.py` measures both ways.

## Next steps, in this order

1. All five engine models were built again on 26 December with the smooth castings, without errors: V8Block 34,250 / 14,608 / 5,938 / 2,000 triangles, V8Engine 35,106 / 14,646 / 5,945 / 1,913, V8Drive 34,526 / 13,852 / 5,356 / 1,982, V8Intake 34,964 / 14,970 / 5,969 / 1,717, AutoGearbox 33,970 / 14,166 / 6,084 / 1,977. Limits are 35,000 / 15,000 / 6,000 / 2,000, so V8Engine is 106 over at level 0 and the gearbox 84 over at level 2. No check has run on these shapes yet: pose check, `relist.sh`, `quick_run.sh`, clash check.
2. Lay every casting beside its photo, old and new, before anything is painted. The manifold's front end and branches first.
3. Work off the open faults below.
4. Run paint and export for the five, one part at a time, then the full check.
5. Send the user the pairs of picture and photo.
6. Exhaust pipes in `chassis.py exhaust()` still start at (+-216,-1326,424). The real manifold outlets are at (+-254,-1182,467). The return pipe needs a threaded port on the passenger side pipe, outside the starter.
7. Doors, suspension, frame, wheel, body, engine bay, trunk, police gear, cabin, mounts, bones, assembly. The interior, underside and trunk get the same detail as the outside.

## Open faults, engine models

**V8Engine**
- Dipstick tube: add it to the fastener and assembly checks (`dipbolt`), new outline comparison, paint in satin black (loose part and engine photo), it was painted as bare steel.
- Manifold flange is straighter than the scalloped real one. Match lines: heads against manifold (leave the manifold out, the photo shows a bare engine), oil filler collar levels, camshaft sensor bush, manifold size 279 x 236 against 452 (needs a straight view), timing cover front is one flat plate (`partforms.py` has the entry, lists not written again).
- Far levels: level 2 lost seven studs `tstud`, level 3 spots at head1, manifold1, coverlip1. Coarse curves: timing cover, crank sensor, head, coil neck.

**V8Intake**
- Level 3: crash bracket too thin, spots at regulator, rail1, intakebody, loom0, rail0. Corners with more than 16 triangles at levels 1 to 3.
- `crashstud` is on no list; crossplug, tempsensor and returnnut hang over an edge; throttlebolt1 has no room for a wrench.
- Two parts cut into others: head / returnsleeve 3.1 mm, block / pump 2.3 mm. `UNDERSIDE_PLACES.md` line 24 has the old end of the return pipe: it is now (-336.2,-44.9,-33.7).

**V8Drive**
- Alternator rear shell: the outline check finds a wrong camera (0.78). Give `pose_from`, looking (0,-1,0), up (0,0,1), and check whether the photo's front ears are the model's; shell measures 176 mm against 152.
- Tensioner clip 27.8 mm deep against 14 on the photo, tensioner bolt head too wide (.36 against .24 of the dial), seal of the tensioner pulley too small (.40 against .49), compressor plug 4.7 mm proud against 3.5 sunk, hose necks 28.3 mm sunk against 6.
- Alternator fins and shell levels not read off the photo yet. Water pump paint to adapt; new fins need their list entries.

**V8Block**
- The new boss for the dipstick tube has its round seat and hole, but its top edge is ragged; the real one is a clean round arch (longblock_left). Oil filter and block curves coarse, one side bolt not seen, crank end 17.3 against 6 mm, seal plate and mount sizes, starter and solenoid levels.

**AutoGearbox**
- Gear case is up to 7 mm off its true shape in places (levels 0 and 1): the least true casting of all. Mount pair, pressure tap paint spot across an edge, case level line.

**Castings with small flags left:** some 15.5 mm holes in the alternator's rear with six sides, two 6 mm holes in the seal plate, a few edges on pump, sensors and gear case.

## Rules the user set for the car

- Parts list first, then sizes from paper, then a sharp photo of every part alone. Same strict checks on every piece. Real fasteners.
- Engine, gearbox, shocks, wheels and the rest are separate, swappable models, split the way Saints Row 2 splits its cars (`SR2_CAR_SETUP.md`).
- Every part gets its own texture run. Shiny metal must read as shiny metal.
- No curved part from simple geometry. Key holes, slots round buttons, handles, window switches, speakers and the mirror switch in full detail.
- A changed part replaces the old one only after old, new and photo were laid side by side.

## After the car

Teach the tool vehicles, then the style matcher (first test: this car in Saints Row 2's own style), ideas for the tool (`TOOL_IDEAS.md`), a survey of parts that models can share, the Kobra, the AR200, then weapons in the tool.

## What is needed to go on

- Reference photos and manuals are not stored with this save: they belong to others. `photos/` lists the names and, where known, the web pages. Parts list, order guide and body builder books of 2003 to 2011 are named in the sources of `partsizes.json` and each `drawings.json`.
- Blender 5.2, Python with numpy, scipy, opencv, Pillow, trimesh, pyvista, shapely, mapbox_earcut.
- The tool `realistic-model-remaster` beside it. Scanned materials are downloaded by its setup.

## What lies where in the saved copy

`vehicles/` the car's scripts, part lists, measurements and finished castings; `kit/` and `workbench/` the building and checking scripts they use, with the handbook; `runs/` the commands that build and check; `measuring/` cameras and shapes solved from photos, and the old-against-new comparison of castings; `photos/` names and web pages of the reference photos.
Folder names of the computer were replaced by marks such as `@MODELS@`. `python restore.py` lists them, `python restore.py paths.json TARGET` writes your own folders in.
