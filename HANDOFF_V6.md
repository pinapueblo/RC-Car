# Session handoff: V6 rack-and-pinion steering

Written 2026-12-01 at the end of the V5 refinement session on branch `steer`.
The next session's job is to **design V6**: a separate assembly that keeps the
RevB V5 car and replaces the servo-horn and pushrod steering with a rack and pinion.
**Plan first and get approval before editing CAD.** The user wants a written plan
with measured numbers before anything is changed.

## 1. Where things stand

- Branch `steer`, pushed. Main assembly `RCAssembly_RevB_V5.SLDASM` + chassis
  `chassis_RevB_V5.SLDPRT` at the repo root; obsolete revisions in `obsolete/`.
- Layout rule: **printed parts at repo root, purchased/standard parts in `misc/`**.
  Names are descriptive with key sizes (`Spacer_FrontHub_5.2x9x20.4`).
- Full CAD facts (interfaces, fits, motion, exceptions) live in
  `~/CAD/projects/rc-car.md`. Read it first. This file is the summary.
- Tools: SolidWorks 2026 Student, driven over COM from Python (pywin32). No
  SolidWorks MCP. The Fusion MCP is unrelated, and the Chrome extension was not
  connected (McMaster CAD could not be downloaded).

## 2. V5 as built (what V6 inherits)

Coordinates are V5 assembly mm. Y is up (Top Plane = ground). The car front is +Z (chassis nose at Z 0).
Car left = +X, right = −X.

| Item | Key numbers |
|---|---|
| Chassis nose | ±38.1 wide to Z −44.4, then flares to ±76.2; deck Y 0–6.35 |
| Steering pivots | M5×20 kingpins at X ±32.893, Z −5.0, chassis holes Ø5.2; arm top face on chassis underside (Y 0); arm is 6.35 thick at pivot; washer + M5 nyloc below |
| Steering arms | `SteeringArm_L/R` (printed), pivot→tie-rod-hole lever ≈ 49.15 mm; two 605 bearings per knuckle (Ø14.15 seats, 5 mm web) |
| Tie rod | `FrontAxle.SLDPRT` (printed, X −38.3…37.9, Y 0–11.43, Z 37.6–50.4); M5×20 + washer + nyloc at each arm; pushrod hole Ø1.7 at local (−32.022, 2.5) with Ø2.5 relief |
| Front hubs | `Shaft_FrontStub_5x49.5_M5` (M5 thread, inner end, nyloc + printed `Washer_Race_5.2x7x1`), outer end pressed in drilled rim; `Spacer_FrontHub_5.2x9x20.4`; `wheelsleeve` hex; wheels at X ±63.04 (rear ±63.00) |
| Servo | Futaba S3003 (`misc/Servo.SLDPRT`, config `V5_NoConnector`), output axis (X 10.0, Y 16.35), points +Z, output top Z ≈ 5.92 |
| Horn (V5 only) | `ServoHorn.SLDPRT` (user's design): spline bore Ø6.15 (Futaba 25T ≈ 6.0 + 0.15 press), hub Ø10, link hole Ø1.7 at r = 15.6 |
| Pushrod (V5 only) | `misc/Pushrod_Steel_1.5` single sweep, `LegOffset` 14.57, bends R1.5 |
| Steering motion | V5 ≈ 3.5:1 horn:steer, +12.2° / −12.9° at ±40–50° horn; `steer_limit` limit mate ±14° (arm L Front Plane ↔ chassis Right Plane, 76°–104°); `steer_angle` 0° lock kept suppressed |
| ESC | fully constrained between servo (Z ≥ −36.4) and battery (pack Z −124.4…−78.4); zip-tie slots beside it |
| Rear drivetrain | untouched gears/motor; +X bearing seat moved 1.7 inboard, Ø38 gear recess; stack bearing → race washer → 35T gear → M5 washer → sleeve |
| Zip-tie slots | 8 × (9.6 × 3.0) through deck, R1 edges; chassis globals `TieWidth` 7.6, `TieThick` 1.9, `TieClearW` 2, `TieClearT` 1.1 |

## 3. Decisions and preferences to carry forward

- Printed fits (diametral): **0.2 mm sliding, 0.15 mm press**; spinning parts ≥ 0.5 mm radial running clearance.
- **Do not edit purchased models**: Uxcell gears, servo, motor, ESC, battery. Wheels are bought; rims are drilled to Ø5 (modelled).
- Hardware the user has: M5×20 screws, M5 nylocs, M5 washers. Hardware models in `misc/` are ISO/DIN nominal and can be replaced by McMaster files.
- Servo travel is assumed to be about ±45° (S3003). The user wants enough steering authority and "more control".
- Zip ties are about 7.6 × 1.9 mm, heads on top. The ESC also sits on velcro (not modelled).
- The user likes concrete status updates and catching mistakes out loud, with the numbers.

## 4. V6 scope (agreed direction, details still to plan)

A **new assembly** (e.g. `RCAssembly_RevB_V6.SLDASM`). V5 stays as it is. Notes from the session:

- **Rack**: replaces the tie rod / `FrontAxle`. It needs about **±12 mm travel** for ±14° steer (lever 49.15 × sin 14°).
- **Pinion on the servo**: pitch radius ≈ travel / servo angle. ±12 mm over ±45° (0.785 rad) gives r ≈ 15 mm, so **module 1, ~30T**. Choosing a smaller pinion gives finer control but less lock. Decide with the user.
- **Servo orientation**: the S3003 output currently points +Z (forward). A rack running along X needs the pinion axis ⟂ to the rack, so either keep the output on Z with a rack in the XY plane meshing from above or below, or re-mount the servo. Check the chassis servo mount (`ServoMount`, screw holes at X ±24.6, Y 11.4/21.4, Z −14.7).
- **Guide**: rack in a printed channel/bushings with 0.2 mm sliding clearance plus **hard end stops** at the travel limits.
- **Servo protection**: add a servo saver or slip clutch between servo and pinion.
- **Geometry**: keep the rack-end ball/pin joints in line with the arm pivots (bump steer). Use the tie-rod hole positions on the arms to set Ackermann. The current arms make the linkage a trapezoid (right arm ≈ 0.001 rad asymmetric), so **don't use full concentric mates on rack-end pins. Use point-on-axis**, as V5 does for the pushrod.
- **Motion in CAD**: drive with one DOF (rack slide or pinion angle), a rack-pinion mate (`swMateRACKPINION` = 23), and a limit mate. Keep a suppressed 0° lock mate for setting straight-ahead.
- Re-check the steering sweep for interference (arms vs chassis nose, rack vs servo/horn area, wheels vs flared rails), as done for V5.

## 5. Open items left from V5

1. **"Rebuild errors/warnings on each part" (unresolved).** The user reported this right before handoff. A full COM scan found **no** feature errors or warnings and an empty What's Wrong in all 29 docs, and the assembly needs no rebuild. The only oddity is that `chassis_RevB_V5` keeps `Extension.NeedsRebuild2 == 1` even right after `ForceRebuild3`, and it is **not** caused by the zip-tie equations (tested). Ask the user exactly what they see (What's Wrong dialog text, tree icons, or an open-time popup), then fix it.
2. The servo CAD model's output spline is about Ø5.6, so the real S3003 spline (≈ 6.0) should be measured before printing the horn.
3. Pushrod-to-tie-rod contact is 0.05 mm³ at full lock (unmodelled bend): acceptable.
4. Long-standing allowed overlaps are listed in the profile (battery tray 56 mm³, motor screws, pinion mesh, rear-right sleeve, tire bead).

## 6. SolidWorks COM gotchas (these cost hours, so read them)

- **Activate the right document.** `OpenDoc6` / `AddComponent5` make the opened part active, and assembly mate edits then **silently do nothing**. Call `sw.ActivateDoc3(asm.GetTitle, False, 0, err)` before mate work. Sketching in a part also requires that part to be active.
- **Methods vs properties**: pywin32 late binding mis-calls some methods. Use `obj._FlagAsMethod("Name")` for `EditDelete`, `CreateTransform`, `CreatePoint`; `EditSuppress2` fires when accessed as a property.
- **Null object args** must be `VARIANT(pythoncom.VT_DISPATCH, None)`; arrays `VARIANT(VT_ARRAY|VT_R8, list)`; byref outs `VARIANT(VT_BYREF|VT_I4, 0)`.
- **Turn off "Input dimension value"** (`sw.SetUserPreferenceToggle(10, False)`) before `AddDimension2`, or a modal *Modify* dialog blocks the script. **Restore it afterwards** (the user's value is True).
- **A circle dimension is a diameter.** Setting a "radius" value halves the part (this happened on the horn).
- **`CreatePolygon`'s dimensioned circle is the corner circle.** For across-flats AF, set it to AF·2/√3.
- **Equations**: `EquationMgr.Add2(-1, eq, False)` (solve = **False**) works. Solve = True, `Add3`, specific indices, and `EvaluateAll` return −1. **API changes to globals do not re-drive dims.** Equations edited in the UI dialog work. Add globals **before** equations that reference them.
- `DeleteSelection2` on a mate feature can silently fail, which left a `TEMP_horn_drive` mate that locked the linkage. Delete with `_FlagAsMethod("EditDelete")` and **assert the mate is gone**.
- Angle mates flip between solutions near 0°/180°. For sweeps, drive in one direction from 0, or use a plane pair whose start angle is near 90°.
- `SetTransformAndSolve2` does not act like a drag. Constrained parts snap back.
- Limit angle mates can't straddle 0°. Use planes 90° apart (V5 `steer_limit`: 76°–104°).
- Point-on-axis = `AddMate5` type 1 (concentric) between a **reference point** and a cylinder.
- Face geometry from `Component2.GetBodies3` is in **part-local** coordinates. Mate `EntityParams` are in assembly coordinates.
- Boolean `Operations2` through COM returned nothing usable. Use `InterferenceDetectionManager` for clearance checks (`TreatSubAssembliesAsComponents=True` hides the tire/rim bead overlap).
- New parts: the template is inches. Call `SetUnits(0,0,0,2,False)`. The chassis document is also in inch units (equation `Value` reads inches).
- Helper scripts used this session (`swlib.py`, `partlib.py`, `asmlib.py`) were in a temp scratchpad and **will be gone**. Recreate them as needed.

## 7. Suggested first steps for the V6 session

1. Read `~/CAD/projects/rc-car.md` and this file. Ask the user about open item 1 (the rebuild warnings).
2. Measure, read-only: servo mount, free space in front of / below the nose, arm tie-rod hole positions in world, available rack length between the arms.
3. Propose 2–3 rack/pinion layouts (pinion size, servo orientation, rack guide, end stops) with numbers, and **wait for approval**.
4. Build V6 as a copy of V5 (Pack and Go or Save As with new names for the parts that change), so V5 is untouched.
