# RC-Car
ME 338 Project

### Repo layout

| Where | What |
|---|---|
| repo root | **Current car**: `V6_RCAssembly_RevB.SLDASM` and its printed parts (`V6_*.SLDPRT`) |
| `misc/` | Purchased and standard parts (Uxcell gears, servo, motor, ESC, battery, wheels, bearings, screws, nuts) |
| `print/V6/` | Current print set (3MF, quantity in the file name) and assembly notes, see its README |
| `print/V5/`, `print/V7/` | Older print sets, kept for reference |
| `print/tests/` | Fit tests and trial prints, not part of the car |
| `obsolete/` | Superseded CAD (`V5/`, `V7/`, older revisions, teammates' early uploads) |
| `Design Notebook/`, `Simulation Results/` | Calcs, reports, simulation write-ups |

Current version: **V6** (under-deck rack and pinion, servo screwed onto two posts, 685-2RS bearings in printed adapters). V7 (bolted servo frame) was dropped on 2026-12-07 and is archived in `obsolete/V7/`.

### Bill Of Materials
[BOM](https://docs.google.com/spreadsheets/d/1Z6zGjWq9Jzk4UMNlMn4tsC_-XXKfH0QGCaM3dz59_fk/edit?usp=sharing)

**Purchased**

| Item | Source | Price | Qty | Notes |
|---|---|---|---|---|
| Motor gear (Uxcell 12T m1) | [Harfington](https://www.harfington.com/products/p-1240533) | $7.20 | 1 | |
| Axle gear (Uxcell 35T m1) | [Harfington](https://www.harfington.com/products/p-1331160) | $10.00 | 1 | |
| 5 mm shaft, 200 mm | [McMaster](https://www.mcmaster.com/products/shafts/rotary-shafts-2~/?s=5+mm+shafts) | $6.12 | 2 | Sheet total counts it once |
| Wheels (ShareGoo) | [Amazon](https://www.amazon.com/dp/B0CCYVP8SK) | $12.99 | 1 set | |
| 5 mm bearings | [Amazon](https://www.amazon.com/dp/B0CH2X65Y6) | $5.59 | 1 pack | V6 uses 6 × 685-2RS (5 × 11 × 5) |
| Steering servo (Futaba S3003) | Micro Center | $14.99 | 1 | |
| **Total** | | **$56.89** | | $11.38 each for 5 people |

**Hardware (free, TIW materials)**

| Item | Qty | Use |
|---|---|---|
| M3 brass heat-set insert, short (Ø4 hole, ≤ 5 mm long) | 2 | Chassis underside, for the rack guide |
| M3 × 10 socket head screw | 6 | 2 for the rack guide, 4 for the servo |
| M2.6 servo screw | 1 | Through the pinion into the servo output |
| M5 × 20 screw | 2 | Kingpins / front shafts |
| M5 washer | 3 | Kingpins / front shafts |
| M5 nyloc nut | 4 | Kingpins / front shafts |
| Ø5 steel rod, cut to 11.5 mm | 2 | Steering pins (cut from the shaft stock) |
| 6061 aluminium | | `Sleeve_DCMotor` and `Sleeve_GearShaft` |
| Filament | | Printed parts (`print/V6/`) |

### Provided Components List

- Remote Control (Spektrum RC DX3 Smart 3-Channel DSMR Transmitter) <br>
- Receiver (SR315 Receiver) <br>
- Battery (Gens Ace 6-Cell 7.2V NiMh Battery w/Tamiya Connector (3000mAh)) <br>
- DC Motor (Axial AXI24003 Brushed Electric Motor (20T)) <br>
- Controller (Hobbywing Quicrun 1060 1/10 Brushed ESC)

### Resources
[Steering Video](https://www.youtube.com/watch?v=vlSZeEDv-VY) <br>
[We should do this for steering](https://www.youtube.com/watch?v=-kiGqLljt_8)<br>
[Cool Design](https://www.youtube.com/watch?v=KSIvDbwBDEk&t=1220s) <br>
[Another Cool Design](https://youtu.be/pdKnIPH3JQs?si=N4vtYY0bQNxJWPUr)

### Grab CAD Resources
[DC Motor](https://grabcad.com/library/dc_electro-motor_-size_540_mabuchi-1) <br>
[Battery](https://grabcad.com/library/pack-batterie-nimh-1) <br>
[Servo Motor](https://grabcad.com/library/futaba-s3003-1) <br>
[Controller](https://grabcad.com/library/hobbywing-quicrun-1060-brushed-esc-1)

### Hardware
Full V6 hardware list (bearings, pins, inserts, M3 × 10 servo screws): see [print/V6/README.md](print/V6/README.md). The links below are early picks and may not match the CAD.

[Servo screws](https://www.mcmaster.com/90190A107/) <br>
[DC motor screws](https://www.mcmaster.com/92095A287/)
