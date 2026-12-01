# V5 print set

Exported 2026-12-01 from `obsolete/V5/V5_RCAssembly_RevB.SLDASM` (SolidWorks 3MF, mm, one object per file).
The file name ends in the quantity needed for one car (`x3` = print three).

| File | Qty | Notes |
|---|---|---|
| `V5_chassis_RevB x1.3mf` | 1 | 152.4 × 203.2 × 52.1. Rear bearing seats Ø14.15 (press for 605-2RS) |
| `V5_SteeringArm_L x1.3mf` | 1 | Two Ø14.15 bearing seats per knuckle, Ø5.2 pivot + tie-rod holes |
| `V5_SteeringArm_R x1.3mf` | 1 | Mirror of L |
| `V5_FrontAxle x1.3mf` | 1 | Tie rod. Ø5.2 pins, Ø1.7 pushrod hole with Ø2.5 relief |
| `V5_ServoHorn x1.3mf` | 1 | Spline bore Ø6.15 for Futaba 25T. Measure the real spline first |
| `V5_Spacer_FrontHub_5.2x9x20.4 x2.3mf` | 2 | Front hub spacer |
| `V5_Washer_Race_5.2x7x1 x3.3mf` | 3 | 2 front inner ends + 1 rear gear stack |
| `check_if_printed/wheelsleeve x4.3mf` | 4 | Hex wheel adapter. No material in CAD; skip if bought |
| `check_if_printed/shaftsleeve x1.3mf` | 1 | Rear-right sleeve. No material in CAD; skip if bought |

Not printed: `Sleeve_DCMotor`, `Sleeve_GearShaft` (6061 aluminium), gears, shafts, hardware, servo, motor, ESC, battery, wheels.

## Before printing

- Fits are modelled as 0.2 mm sliding and 0.15 mm press (diametral). Mesh facet error on the bores is ≤ 0.024 mm, so the files hold those fits.
- Your printer's hole shrink still applies. Print one `V5_Washer_Race` and a V5_ServoHorn first to check the Ø5.2 and Ø6.15 bores, then scale or adjust in the slicer.
- Parts are exported in their CAD frame, not print orientation. Use the slicer's "lay on face" command. Put the arms on their large flat face so the bearing seats print as round holes. Print the horn hub-down.
