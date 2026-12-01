# V6 print set (under-deck rack and pinion)

Exported 2026-12-01 from `V6_RCAssembly_RevB.SLDASM` (SolidWorks 3MF, mm, one object per file).
The file name ends in the quantity needed for one car.

| File | Qty | Notes |
|---|---|---|
| `V6_chassis_RevB x1.3mf` | 1 | Old lying-down servo mount removed. Two 5.35 mm servo posts with Ø2.5 pilots, Ø16.5 output hole in the deck, two Ø4 × 5 blind holes underneath for M3 heat-set inserts (rack guide) |
| `V6_SteeringArm_L x1.3mf` | 1 | Front tie-rod tab removed. Steering lever 35 mm **behind** the kingpin, Ø4.85 press hole for the Ø5 steel pin |
| `V6_SteeringArm_R x1.3mf` | 1 | Mirror of L |
| `V6_Rack_m1 x1.3mf` | 1 | Module 1, 10 teeth facing forward, pin slots at ±32.893, stop keyway underneath |
| `V6_Pinion_m1_22T_Spline25T x1.3mf` | 1 | 22T m1 (OD 24). Ø6.15 × 2.75 spline bore at the hub top (Futaba 25T press), Ø2.7 screw hole, Ø5.5 × 2.5 head counterbore underneath |
| `V6_SteeringGuide x1.3mf` | 1 | Rack support plate + rear block + end-stop key, 2 × M3 counterbored |
| `V6_Spacer_FrontHub_5.2x9x20.4 x2.3mf` | 2 | Unchanged from V5 |
| `V6_Washer_Race_5.2x7x1 x3.3mf` | 3 | Unchanged from V5 |
| `check_if_printed/…` | 4 + 1 | Same sleeves as V5 (no material in CAD) |

V5 parts **not** used in V6: `FrontAxle` (tie rod) and `ServoHorn`.

## Extra hardware for V6

| Item | Qty | Use |
|---|---|---|
| Ø5 steel rod, cut to 11.5 mm (same stock as the front stub shafts) | 2 | Steering pins, pressed into the levers and riding in the rack slots |
| M3 brass heat-set insert, short (Ø4 hole, ≤ 5 mm long) | 2 | Chassis underside, for the rack guide |
| M3 × 10 socket head screw | 2 | Rack guide to chassis |
| Servo mounting screws (the ones supplied with the S3003, about M2.6 × 12 self-tapping) | 4 | Servo tabs into the posts |
| M2.6 × 14 servo screw | 1 | From underneath, through the pinion into the servo output |

The tie-rod M5 screws, washers and nyloc nuts from V5 are no longer needed.

## Before printing

- Fits: 0.2 mm sliding, 0.15 mm press (diametral). Mesh facet error on every bore is ≤ 0.06 mm (≤ 0.02 on the press bores).
- Servo spline (Ø6.0) and output boss (about 11.2 mm rounded square) match the real servo. The pinion bore is Ø6.15 and the deck hole Ø16.5.
- Print the pinion and the rack flat on their large faces so the teeth print in-plane.
- Parts are exported in their CAD frame. Use the slicer's "lay on face".

## Assembly order

1. Heat-set the two M3 inserts into the chassis underside, behind the nose (X ±7, 49 mm behind the front edge).
2. Press the pins into the arm levers, flush with the top face of the lever.
3. Fit the arms on the kingpins as in V5.
4. Lay the rack on the guide, drop it onto the pins, and screw the guide up into the inserts. The rack sits between the levers (above) and the guide plate (below).
5. Screw the servo (output down) onto the posts with its tab screws.
6. Centre the servo electrically and set the wheels straight. Push the pinion up onto the spline from below; its straight teeth slide into mesh with the rack. Then fit the screw through the pinion.
