# V6 print set (under-deck rack and pinion, servo on posts)

Current car: `V6_RCAssembly_RevB.SLDASM` at the repo root (SolidWorks 3MF, mm, one object per file).
The file name ends in the quantity needed for one car.

V6 was brought back on 2026-12-07 in place of V7. It keeps the later fixes but drops the V7 servo frame:

- **Kept from V7:** 685-2RS bearings with printed adapters, the pinion edit (2026-12-03), the steering guide edit (2026-12-03).
- **Dropped from V7:** the four-sided servo frame, the Ø3.4 through holes and the M3 nyloc hex pockets. The servo sits on the two V6 posts and screws into their pilots.
- V7 is archived in `obsolete/V7/` (with the unused `V7_chassis_RevC` and `V8_Pinion`). Its print set stays in `print/V7/`.

| File | Qty | Exported | Notes |
|---|---|---|---|
| `V6_chassis_RevB x1.3mf` | 1 | 2026-12-01 | Two 5.35 mm servo posts with four **Ø2.5 × 6.4 deep blind pilots** (two per post, floor Y 5.3), Ø16.5 output hole in the deck, two Ø4 × 5 blind holes underneath for M3 heat-set inserts (rack guide) |
| `V6_SteeringArm_L x1.3mf` | 1 | 2026-12-01 | Front tie-rod tab removed. Steering lever 35 mm **behind** the kingpin, Ø4.85 press hole for the Ø5 steel pin |
| `V6_SteeringArm_R x1.3mf` | 1 | 2026-12-01 | Mirror of L |
| `V6_Rack_m1 x1.3mf` | 1 | 2026-12-01 | Module 1, 10 teeth facing forward, pin slots at ±32.893, stop keyway underneath |
| `V6_Pinion_m1_22T_Spline25T x1.3mf` | 1 | **2026-12-07** | 22T m1 (OD 24, height 15.97). Spline bore **Ø5.81 × 3.1** at the hub top (press on the Futaba 25T spline, see `print/tests/servopinion/`), Ø2.66 screw hole, Ø5.42 × 2.46 head counterbore underneath, hub Ø9.86 |
| `V6_SteeringGuide x1.3mf` | 1 | **2026-12-07** | Rack support plate + rear block + end-stop key (rack travel ±8.8 mm). 2 × M3 holes: Ø4.2 clearance, Ø6 × 9 deep counterbore. 2026-12-03 edit |
| `V6_Adapter_Bearing_11to14x5 x6.3mf` | 6 (print 8: 2 spares) | **2026-12-07** | Sleeve OD 14.0 / ID 11.15 × 5.0 so the 685-2RS bearings (5×11×5) sit in the old Ø14.15 × 5 seats. Print standing on an end face (axis vertical) so the bore stays round |
| `V6_Spacer_FrontHub_5.2x9x20.4 x2.3mf` | 2 | 2026-12-01 | Unchanged from V5 |
| `V6_Washer_Race_5.2x7x1 x3.3mf` | 3 | 2026-12-01 | Unchanged from V5 |
| `check_if_printed/…` | 4 + 1 | — | Same sleeves as V5 (no material in CAD) |

The combined plate `V6.3mf` was removed because it had the old pinion and guide and no adapters. Plate the files above in the slicer.

**Gears are bought, not printed:** Uxcell 12T and 35T module 1 (`misc/`). The printed gear trials are in `print/tests/`.
Also not printed: `Sleeve_DCMotor` and `Sleeve_GearShaft` (6061 aluminium, as in V5), shafts, hardware, servo, motor, ESC, battery, wheels.

All files above were checked against the current CAD on 2026-12-08 (volume and size match).

## Extra hardware for V6

| Item | Qty | Use |
|---|---|---|
| 685-2RS bearing (5 × 11 × 5) | 6 | 2 rear chassis seats, 4 knuckle seats (in the printed adapters) |
| Ø5 steel rod, cut to 11.5 mm (same stock as the front stub shafts) | 2 | Steering pins, pressed into the levers and riding in the rack slots |
| M3 brass heat-set insert, short (Ø4 hole, ≤ 5 mm long) | 2 | Chassis underside, for the rack guide |
| M3 × 10 socket head screw | 2 + 4 | 2 for the rack guide. 4 down through the servo eyelets into the Ø2.5 post pilots (the screw cuts its own thread). **Not longer than 10**: a 12 bottoms out in the 6.4 mm pilot |
| M2.6 servo screw | 1 | From underneath, through the pinion into the servo output |

The 2 guide screws and the 2 heat-set inserts are not modelled in the assembly; the 4 servo screws are.

The M5 kingpin and front-shaft hardware stays as in V5 (2 × M5 × 20, 3 × M5 washers, 4 × M5 nyloc). The tie-rod M5 screws, washers and nyloc nuts from V5, and the V7 M3 × 14 + nyloc nuts, are not needed.

## Before printing

- Fits: 0.2 mm sliding, 0.15 mm press (diametral).
- Print the pinion and the rack flat on their large faces so the teeth print in-plane.
- Parts are exported in their CAD frame. Use the slicer's "lay on face".

## Assembly order

0. **Bearings:** press a 685 into each adapter, then press the adapter into the old 605 seat, flush with the seat floor. If an adapter is loose, a drop of CA on its outside only; keep glue away from the bearing seals.
1. Heat-set the two M3 inserts into the chassis underside, behind the nose (X ±7, 49 mm behind the front edge).
2. Press the pins into the arm levers, flush with the top face of the lever.
3. Fit the arms on the kingpins as in V5.
4. Lay the rack on the guide, drop it onto the pins, and screw the guide up into the inserts. The rack sits between the levers (above) and the guide plate (below).
5. Set the servo (output down) on the posts and drive the 4 M3 × 10 down through the eyelets into the pilots. The CAD eyelets are Ø2.7 inside: if an M3 will not pass the real brass eyelets, push them out and screw through the rubber grommets.
6. Centre the servo electrically and set the wheels straight. Push the pinion up onto the spline from below; its straight teeth slide into mesh with the rack. Then fit the screw through the pinion.
