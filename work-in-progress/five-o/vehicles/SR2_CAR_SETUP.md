# How Saints Row 2 puts its cars together (measured 2026-12-23)

Read from the installed game with `@OLDWORK@/car-export` (`car-export <stem> <out>`, `car-parts <stem> ...`, list in `out/parts.tsv`) through the rewrite's `sr2_formats::car` reader. 40 cars counted; 37 have the four-wheel set.

- **One main mesh `body`**: shell, floor, pillars, roof, whole cabin (dash, seats, cage frame). One material block and one set of textures for the whole car. A second mesh `LOD` is the whole car for far away.
- **Separate parts**, each with a parent, a place, a damage class and, when it swings, a hinge (axis, pivot, largest angle):
  - `Hood` 33 of 40 cars and `Trunk` / `Door_trunk` 33: hinge across the car, 45-75 degrees. Five-O: 60 each.
  - Doors `Door_FL FR BL BR`: upright hinge at the FRONT edge, 75-124 degrees. Five-O: 90 each. Not a mesh of the cabin: the door card belongs to the door.
  - `Bumper_Rear`, `frontbumper`: part with a hinge of 1-5 degrees (they hang loose when hit).
  - Windows are their own parts so they can break: windscreen and rear window on the body, side windows children of their door.
  - Mirrors children of the front door; bull bars and grille children of the front bumper; badge child of the trunk; spot lamp child of the driver's door; aerial, exhaust, light bar on the body, its red and blue halves children of it.
  - `steering_wheel` is its own part (kind 23) on 11 cars. The original Five-O has it inside `body`.
- **Wheels are shared by all cars.** The car only holds empty places: `PD_wheel_FL FR BL BR` (kind 2 front, 3 rear), and under each three more: `01` rim (18 / 24), `02` spinner (6 / 25), `03` hub cap (19 / 26). The meshes come from `externalized_components.vcomp_pc` (99 parts, picked by `externalized_vehicle_components.xtbl`), so tyre, rim and cap are one shared set.
- Extras are switched by variant (light bar type, push bar type, spot lamp, badge).
- Lamps that light up are named ranges in a part (`Light_Flasher_L1` ... `Light_Flasher_GR`).

## What our cars do
Same names, same parents, same hinge rules. Added on the user's wish: steering wheel always its own part, wheel sheet separate so other cars can use the same wheels, pedals, gear lever, wipers, spot lamp and rotators on bones, furnished trunk, engine bay and underside.

## Door and mirror, read off the photo of an opened driver's door (five-o-photos/w1_10.jpg, w1_00.jpg, cv056.jpg)
- Window frame and inner door panel are ONE pressing: a stepped band (outer flange, rubber channel, inner step, glass run) about 90 mm wide that goes round the window and runs on without a joint down the latch edge and the hinge edge.
- The rubber seal is one closed loop on that step, round the frame and down both edges.
- The gray card stops at the belt with a black wiper strip; its front end climbs into a small gray corner cover behind the mirror foot; lock pin near the rear end.
- Mirror: black foot fills the front lower corner of the window (wide along the belt, narrowing upward), a short thick neck grows out of it, the shell is a rounded box, the glass a rounded oblong about 175 x 100 mm set back in a rim. Nothing goes through the glass.
