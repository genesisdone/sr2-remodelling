# Where things sit under the car (24 Dec 2026)

Solved from two whole underside photos of a 2008 police car (idmsvcs.com undercarriage/2008policep71 PICT9128 and PICT9142) with one camera model,
the published fluid pan (342.9 x 368.3 mm), the wheels (track, 676 mm tyre) and pairs that mirror left to right. Script: modelling-temp/under2.py.
Test it could have failed: it was told the mount height only and gave the mount's place back as 600 mm behind the bell face (published 597, gearstar.com 23.5 in),
and the lower ball joints came out 3 mm off the wheel line. Spread about 26 mm fore and aft. Photo-measured, so a published frame size beats it when one is found.

Second way, from published sizes only: axle centre to pinion joint 295.3, shaft 1647.7 -> bell face at y -1171 minus the slip of the sleeve (about 25 mm shows on PICT9464). Both agree.

| what | car y (front is minus) | was |
|---|---|---|
| bell face = engine and gearbox origin | **-1165** | -1290 |
| gearbox mount and its two studs | -568 | -722 |
| gearbox crossmember, row of holes near the ends | about -500 | -622 |
| lens-shaped holes of the front crossmember (x about 210-225, z about 200) | about -1425 to -1460 | crossmember stood at -1680...-1550 |
| lower arm rear bush (x about 430-460) | about -1030 | - |
| lower ball joints (x about 640-685) | on the wheel line -1456 | - |

To do with FiveOFrame / FiveOFront: front crossmember is one aluminium casting (cast mark 4W13-5026-AB, so Ultor text instead) after PICT9128, 9139, 9142, 9149;
steering rack in front of it, sway bar in front of that; crossmember of the gearbox drops to the mount's bottom at z about 277.
Axle: pinion flange 128 mm across, 13.5 thick, 12 mm holes (Dorman 697507).

## Exhaust gas return pipe, lower end
The return pipe of the engine model (V8Intake `returnpipe`, `returnflare`, points in `returnpipe.json`) has its true shape, solved off Ford's two pictures and two of 1A Auto's (3W7Z-9D477-BA). Its union nut ends at engine (-338, -51, -38), pointing (-.44, -.9, -.03), good to about 40 mm. That is just outside the starter: the passenger side down pipe has to swing outwards round the starter below the manifold outlet and carry a threaded port on its rear side there, behind its flange (catalyst_other.png shows the ports). The real iron manifolds have no port for it.
The manifold outlets of the engine model are at engine (+-254, -17, 53) = car (+-254, -1182, 467); `chassis.py` still starts its pipes at (+-216, -1326, 424), so they have to be moved.
