# Design-notebook screenshots

Images are named `V#_Category_View.png`, so each folder sorts in version order. Every image is 1920×1080 on a white background. This folder is ignored by git, so it stays on this machine only.

## Versions

| Version | Date | Source (commit : path) | What changed |
|---|---|---|---|
| V0 | Oct 7 | `6d2923e` : `Chassis/RCAssembly_RevA` + `chassis_RevA` | First concept: a flat plate with motor, battery and servo, plus a pair of mounting blocks |
| V1-PreFillet | Oct 7 | `6d2923e` : `Chassis/RCAssembly_RevB` | RevB: walled tub, hex-shaped deck, raised motor cradle, servo posts at the front |
| V1 | Oct 14 | `0325ca1` : same files | Fillets added to the walls and cradle |
| V2 | Nov 17 | `70c51be` : `Chassis/chassis_RevB_V2` | Motor-mount housing with a rear axle hole. **There was no V2 assembly:** I swapped this chassis into the RevB assembly in memory |
| V3 | Nov 28 | `3cc3e59` : `11-28Update/RCAssembly_RevB` + `chassis_RevB_V3` | First drivetrain: Uxcell 12T/35T gears, rear shaft, wheels, ESC. **The drivetrain sits behind the chassis in the saved file** |
| V3-Nov30 | Nov 30 | `ce671ba` (`backup`/`main`) : `Nov30Update/` | Pablo's version: added a bearing, a second hole in the motor block, and an early steering arm. **One stray bearing floats away from the car in this file** |
| V4 | Nov 30 | `cd9f85b` : `RCAssembly_RevB_V4` + `chassis_RevB_V4` | Drive update: 605 bearings, motor and gear-shaft sleeves, new motor model. The rear axle still sits behind the chassis |
| V4-SteerProto | Nov 30 | `db54a1b` (`main`) : `Miscellaneous Parts/Steering Parts/Upper Control Arm` | Samir's steering prototype on its own test plate: servo, paper-clip linkage, steering arms, tie rod |
| V5 | Nov 30 – Dec 1 | `obsolete/V5/` | Steering merged into the car: servo horn, Z-bend steel pushrod, tie rod (`FrontAxle`), bearing knuckles. Side walls blended into the motor mount, zip-tie slots, threaded front stub shafts |
| V6-FrontRack | Dec 1 | `obsolete/*_V6_FrontRack` | Dropped design: rack in front of the kingpins on a bracket, driven by a 30T pinion on a coupler shaft from the servo |
| V6 | Dec 1 | `obsolete/V6/` | Rack and pinion under the deck: servo mounted upside down on posts, 22T pinion on the spline, rack guide, steel pins on lever arms |
| V7 | Dec 2 | repo root | Servo held in a bolted frame: case cutout, 4× M3×14 with nyloc nuts in hex pockets |

## Views

| View | What it shows |
|---|---|
| `Iso` / `IsoRear` | Isometric from front-left / rear-left. The left side is the gear side |
| `IsoBottom` | Isometric from below, front-left |
| `Top` / `Bottom` | Plan views with the car front pointing left |
| `Side` | From the car's left, front on the left |
| `Front` / `Back` | Head-on views |

## Shot types

| Name part | What it shows |
|---|---|
| `Closeup*` | Whole car, zoomed to the subsystem, with the wheels hidden |
| `Isolated*` | Only that subsystem's parts, plus the wheels on that axle |
| `IsolatedNoWheels*` | The subsystem alone, best for showing gears, rack and linkages |

Versions without a real subsystem have only `Closeup*` shots: drivetrain V0–V2 (motor only) and steering V0–V4 (servo only).

## Suggested picks for the notebook

- **Overall:** `V0`, `V1`, `V3`, `V5`, `V7`, each `_Overall_Iso`.
- **Chassis:**
  - Every version's `_Chassis_Iso`.
  - `V1-PreFillet` beside `V1` for the fillets.
  - `V6_Chassis_Iso` beside `V7_Chassis_Iso` for the servo frame.
  - `V7_Chassis_Bottom` for the nut pockets.
- **Drivetrain:**
  - `V3`, then `V4`, then `V7`, each `_Drivetrain_IsolatedNoWheelsIso`.
  - `V5_Drivetrain_CloseupSide` for the gear mesh against the motor mount.
- **Steering:**
  - `V4-SteerProto`, `V5`, `V6-FrontRack` and `V6`, each `_Steering_IsolatedNoWheelsIso`.
  - `V6_Steering_IsolatedNoWheelsIsoBottom` for the rack under the deck.
  - `V7_Steering_IsolatedNoWheelsIso` for the bolted servo.

## How these were made

1. **Old commits:** each one was checked out with `git worktree` into the session's temp folder. The old assemblies pointed to a teammate's Downloads folder, so each version's parts were copied into one flat folder next to its assembly. The October servo, motor and battery files came from their original commits.
2. **Opening:** every file was opened read-only and nothing was saved.
3. **Steering pose:** the steering mates were set straight ahead in memory only (V5 `steer_angle`, V6/V7 `rack_center_lock`).
4. **Images:** exported from SolidWorks at 400 DPI, cropped to the model and scaled to 1920×1080. The SolidWorks image settings were restored afterwards.
