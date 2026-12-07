# V7 print set (V6 steering + bolted servo frame)

Exported 2026-12-02 from `V7_RCAssembly_RevB.SLDASM` (SolidWorks 3MF, mm, one object per file).
The file name ends in the quantity needed for one car.

| File | Qty | Notes |
|---|---|---|
| `V7_chassis_RevB x1.3mf` | 1 | Servo frame on four sides (5.35 mm tall, opening 41 × 20.3 so the case drops in with 0.15 clearance front/back). 4 × Ø3.4 through holes under the eyelets, with **5.7 AF × 7.0 deep hex pockets from underneath** for M3 nyloc nuts. Ø16.5 output hole, two Ø4 × 5 heat-set holes underneath (rack guide) |
| `V7_SteeringArm_L x1.3mf` | 1 | Front tie-rod tab removed. Steering lever 35 mm **behind** the kingpin, Ø4.85 press hole for the Ø5 steel pin |
| `V7_SteeringArm_R x1.3mf` | 1 | Mirror of L |
| `V7_Rack_m1 x1.3mf` | 1 | Module 1, 10 teeth facing forward, pin slots at ±32.893, stop keyway underneath |
| `V7_Pinion_m1_22T_Spline25T x1.3mf` | 1 | 22T m1 (OD 24). Ø6.15 × 2.75 spline bore at the hub top (Futaba 25T press), Ø2.7 screw hole, Ø5.5 × 2.5 head counterbore underneath |
| `V7_SteeringGuide x1.3mf` | 1 | Rack support plate + rear block + end-stop key, 2 × M3 counterbored |
| `V7_Spacer_FrontHub_5.2x9x20.4 x2.3mf` | 2 | Unchanged from V5 |
| `V7_Washer_Race_5.2x7x1 x3.3mf` | 3 | Unchanged from V5 |
| `V7_Adapter_Bearing_11to14x5 x6.3mf` | 6 (+2 spares) | **Added 2026-12-03.** Sleeve OD 14.0 / ID 11.15 × 5.0 that lets the 685-2RS bearings (5×11×5) sit in the old Ø14.15 × 5 seats, so the chassis and arms don't need reprinting. Wall 1.43 mm. 0.3 bore and 0.2 OD chamfers on both ends. Print standing on an end face (axis vertical) so the bore stays round |
| `check_if_printed/…` | 4 + 1 | Same sleeves as V5 (no material in CAD) |

V5 parts **not** used in V6/V7: `FrontAxle` (tie rod) and `ServoHorn`.

## Extra hardware for V7

| Item | Qty | Use |
|---|---|---|
| Ø5 steel rod, cut to 11.5 mm (same stock as the front stub shafts) | 2 | Steering pins, pressed into the levers and riding in the rack slots |
| M3 brass heat-set insert, short (Ø4 hole, ≤ 5 mm long) | 2 | Chassis underside, for the rack guide |
| M3 × 10 socket head screw | 2 | Rack guide to chassis |
| M3 × 14 socket head screw (ISO 4762 / DIN 912) | 4 | Down through the servo eyelets and the frame. **Not 12 or 16**: a 16 pokes 0.1 mm out of the deck bottom into the steering levers |
| M3 nylon-insert locknut (DIN 985, 5.5 AF × 4.0) | 4 | In the hex pockets under the deck. The pocket holds the nut, so only a 2.5 mm hex key from the top is needed |
| M2.6 × 14 servo screw | 1 | From underneath, through the pinion into the servo output |

The tie-rod M5 screws, washers and nyloc nuts from V5 are no longer needed.

## Before printing

- Fits: 0.2 mm sliding, 0.15 mm press (diametral). Mesh facet error on every bore is ≤ 0.06 mm (≤ 0.02 on the press bores).
- Servo spline (Ø6.0) and output boss (about 11.2 mm rounded square) match the real servo. The pinion bore is Ø6.15 and the deck hole Ø16.5.
- Print the pinion and the rack flat on their large faces so the teeth print in-plane.
- Parts are exported in their CAD frame. Use the slicer's "lay on face".

## Assembly order

0. **Bearings (685-2RS, 5×11×5):** press a bearing into each adapter first, then press the adapter into the old 605 seat (2 rear chassis seats, 4 knuckle seats), flush with the seat floor, the same place the 605 sat. If an adapter is loose in a seat, use a drop of CA on its outside only, and keep glue away from the bearing seals.
1. Heat-set the two M3 inserts into the chassis underside, behind the nose (X ±7, 49 mm behind the front edge).
2. Press the pins into the arm levers, flush with the top face of the lever.
3. Fit the arms on the kingpins as in V5.
4. Lay the rack on the guide, drop it onto the pins, and screw the guide up into the inserts. The rack sits between the levers (above) and the guide plate (below).
5. Push the 4 M3 nyloc nuts up into the hex pockets under the deck, nylon side down. Drop the servo (output down) into the frame and run the M3 × 14 screws down through the eyelets. Tighten until the head seats. The bolt tip ends 1.1 mm past the nylon and 1.9 mm inside the deck, so it never reaches the levers.
   - The CAD eyelets are Ø2.7 inside. If an M3 will not pass the real brass eyelets, push the eyelets out and bolt through the rubber grommets.
6. Centre the servo electrically and set the wheels straight. Push the pinion up onto the spline from below; its straight teeth slide into mesh with the rack. Then fit the screw through the pinion.


## Changes from V6

- Chassis: four-sided servo frame (case clearance fixed), Ø3.05 pilots → Ø3.4 clearance holes, M3 nyloc hex pockets underneath. The rest of the deck is unchanged.
- Pinion: re-exported with the 2026-12-02 edit (height 15.57, was 15.8).
- All other parts: same geometry as V6, renamed `V7_`.
- `V7.3mf`: the V6 plate layout with the new chassis and pinion meshes.
