# Session handoff: V6 under-deck rack and pinion (2026-12-01)

Branch `steer`. V5 files are untouched. This design was built overnight as "V6" and then renamed to V6 once the user picked it. The first front-rack attempt is archived in `obsolete/` (see below).

## What you asked for

The steering goes into the frame, the pinion mounts directly on the servo, and the wheels stay where they are. Chosen layout: **the levers point backward from the kingpins and the rack runs under the deck**, driven by a pinion on the upright servo.

## Result: `V6_RCAssembly_RevB.SLDASM`

Coordinates are assembly mm: Y up, +Z forward, nose at Z 0, car left = +X.

| Item | Value |
|---|---|
| Servo | S3003 upside down (output down), case top on the deck. Body X −30…10, Z −31.75…−11.75, top at Y 42.45. Output axis at X 0, Z −21.75. Spline tip at Y 0.35 |
| Servo mount | 2 printed posts on the deck (X −38…−30.5 and 10.5…18, 5.35 tall) under the tab eyelets, Ø2.5 pilots. Old mount uprights cut away |
| Pinion | `V6_Pinion_m1_22T_Spline25T`, m1, 22T, pitch r 11, OD 24, face Y −12.7…−6.6. Hub Ø10 goes up through a Ø16.5 deck hole onto the spline (Ø6.15 bore, 2.75 deep) |
| Rack | `V6_Rack_m1`, X ±38.9, Y −12.7…−6.6, Z −46…−34, teeth on the front face (pitch line Z −32.75). Sits under the levers (0.25 gap) and on the guide plate |
| Levers | `V6_SteeringArm_L/R`: front tab removed. Lever 35 mm behind the kingpin (hole X ±32.893, Z −40) in the existing tab layer (Y −6.35…0). Ø4.85 press hole |
| Pins | `misc/Pin_Steel_5x11.5` (Ø5 rod), pressed into the lever, riding in Ø5.2 Z-slots in the rack (pin moves 1.13 mm in Z through the stroke) |
| Guide | `V6_SteeringGuide`: plate under the rack + rear block (|X| ≤ 12, Z −52…−34.3, Y −15…0). 2 × M3 × 10 up into heat-set inserts at (±7, Z −49). Its stop key (X ±2) sits in the rack keyway and gives hard stops at ±8.8 mm |
| Wheels, kingpins, hubs, ESC, battery, drivetrain | Unchanged from V5 |

### Steering (measured in CAD)

| Rack travel | Steer L / R | Pinion |
|---|---|---|
| ±2.2 mm | ±3.60° | ∓11.46° |
| ±4.4 mm | ±7.22° | ∓22.92° |
| ±6.6 mm | ±10.87° | ∓34.38° |
| ±8.8 mm (hard stop) | ±14.56° | ∓45.84° |

- Rack travel per pinion radian is exactly 11.000 mm.
- Steering is parallel and symmetric, about 3.15:1 servo:steer.
- ±45° of servo gives ±14.3°. The stops sit 0.84° past that, so normal servo travel never reaches them.

### Mates (all with 0 errors)

- **Servo:** 3 plane mates to the chassis (`Plane_ServoBase`, `Plane_ServoAxisZ`, `Plane_ServoCenterX`).
- **Guide:** coincident to the chassis Top, Front and Right planes.
- **Rack:**
  - `rack_on_guide` and `rack_mid` hold it in the guide;
  - `rack_travel_limit` (limit distance 51.2…68.8 from `Plane_StopRef`) sets the travel;
  - `rack_center_lock` is suppressed; unsuppress it to set straight-ahead.
- **Pinion:** `pinion_on_spline` and `pinion_spline_seat` locate it on the servo spline; `rack_pinion` (22 mm pitch diameter) couples it to the rack.
- **Arms:** `armL/R_pin_in_rack` (arm axis in the rack pin plane).
- **Pins:** `pin1/2_axis` and `pin1/2_flush`.
- **Suppressed V5 mates:** `steer_limit` (the rack limit replaces it) and `steer_angle`.

### Verification run on the saved files

- No rebuild errors in any V6 part, and no mate errors.
- Volume checks matched hand calculations for every cut and boss: arm tab removal, lever, chassis posts, pilots, hole, inserts, rack slots and keyway, guide counterbores.
- Interference at rack −8.8, −4.4, 0, +4.4 and +8.8: **nothing unexpected**. Remaining overlaps are the allowed ones:
  - battery tray 56 mm³
  - motor screws, motor sleeve, gear mesh, rear-right sleeve, tyre bead
  - the Ø5 pins pressed in their Ø4.85 holes (7.06 mm³ each, by design)
- Minimum gaps at full lock:
  - rack ↔ levers 0.25
  - pinion ↔ guide 0.57
  - lever ↔ guide 4.0
  - pinion ↔ chassis 3.25
  - pinion ↔ arm 6.0
  - rack ↔ tyres 24.9
  - arm ↔ own tyre 11.35
- Ground clearance at the lowest new part (guide, Y −15): 30.6 mm.
- 3MFs are in `print/V6/`: mm, watertight, sizes match, facet error ≤ 0.06 mm on every bore.

### Mistakes caught and fixed along the way

- **Old servo mount:** suppressing its features broke the chassis history (the gear recess, bearing seat and fillets errored, and volume went up 142 cm³). I restored a clean copy of the V5 chassis and removed the mount with a cut at the end of the tree instead.
- **Deck hole:** the first output hole (Ø12.5) clipped the servo's rounded-square output boss (16.7 mm³), so I enlarged it to Ø16.5.
- **Rack-pinion direction:** the pinion turned the wrong way, which showed up as tooth interference growing with travel. Recreated the mate with the opposite `Reverse`, and the mesh is now 0 mm³ across the whole travel. The API stores this flag inverted.
- **Helper bugs:**
  - My mate-error check was silently swallowing a COM argument error, so it always said "no errors". Fixed, and every result above uses the fixed check.
  - A drive mate got renamed onto the wrong feature and left a stray `Distance12` holding the rack. Removed it, and the naming now diffs the mate list.

## Archived: front-rack attempt

The first V6 layout (30T pinion on a Ø5 D-shaft from a printed spline coupler, rack at the old tie-rod line, front bracket out to Z 55.3) was finished as a fallback and then archived:
- `obsolete/RCAssembly_RevB_V6_FrontRack.SLDASM`
- `obsolete/chassis_RevB_V6_FrontRack`, `obsolete/SteeringArm_L_V6_FrontRack`, `obsolete/SteeringArm_R_V6_FrontRack`
- `obsolete/SteeringBracket`, `obsolete/Rack_m1_Travel12.5`, `obsolete/Pinion_m1_30T_D5`, `obsolete/Coupler_Servo25T_D5`, `obsolete/Shaft_D5x49`

The assembly opens and references only those archived files (plus shared V5 parts and `misc/` hardware). It steers ±14.19° with 0 mm³ mesh interference.

## Open items

1. **Servo cable**: the CAD cable is a rigid body and now hangs out past the right front wheel. The real cable just gets routed back to the receiver.
2. **Sketches**: the new sketches were placed numerically and are not dimension-driven. The key numbers are recorded in `~/CAD/projects/rc-car.md`. Driving dimensions and equations can be added later (see the equation quirks below).

Closed: the V5 "rebuild warning" was a one-off (the user said to ignore it), and the CAD servo spline and output boss match the real servo.

## Tools

The helper scripts are in `tools/solidworks/` (`swlib.py` for parts, `asmlib.py` for assemblies). `asmlib.py` defaults to `V6_RCAssembly_RevB` (override with the `ASM` env var). Gotchas learned this session:

- `swMateRACKPINION` = 13, not 23 (23 is Slider). `AddMate5` cannot create rack-pinion mates; use `CreateMateData(13)` + `IRackPinionMateFeatureData` through the generated type library (`gencache`).
  - `SetEntitiesToMate(type, entity)` takes a single entity (rack = 0: a linear edge; pinion = 1: a cylindrical face).
  - `Reverse` reads back inverted.
- `IFeature.GetErrorCode2` needs a by-ref bool argument. Without it, it raises an error, which is easy to swallow by accident.
- Ref plane flip flag is 256 (`OptionFlip`), not 4 (4 = coincident).
- Two-direction Through All cut: `FeatureCut4(Sd=False, T1=1, T2=1)`. `T1=9` fails on mid-body sketches.
- Change mate alignment through `feature.GetDefinition` → `.MateAlignment` → `ModifyDefinition`. `IMate2.Alignment` is read-only.
- Lightweight components return bogus boxes: call `ResolveAllLightWeightComponents` first.

### Earlier gotchas (from the V5 session)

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
