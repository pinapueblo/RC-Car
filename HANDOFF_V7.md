# Session handoff: V7 bolted servo frame (2026-12-02)

Branch `steer`. V7 = V6 steering (see `HANDOFF_V6.md`) plus a bolted servo mount. The last committed V6 is archived in `obsolete/V6/` and opens on its own copies (plus `misc/`).

## Files

- `V7_RCAssembly_RevB.SLDASM` and the `V7_*` parts at the repo root. They're Save-As copies of the working V6 files, so they include your uncommitted servo frame and pinion edits.
- `obsolete/V6/V6_*`: the committed V6 (`HEAD` at the time), with the references repointed to `obsolete/V6/`.
- New hardware: `misc/Screw_M3x14.SLDPRT` (ISO 4762; Top Plane = under-head face, `Axis_Shaft`) and `misc/Nut_M3_Nyloc_DIN985.SLDPRT` (5.5 AF × 4.0, Ø3 bore; Top Plane = bearing face, `Axis_Shaft`).
- Print set: `print/V7/` (single-part 3MFs, `V7.3mf` plate, README with hardware and assembly order).

## Chassis changes (`V7_chassis_RevB`, appended at the end of the tree)

| Feature | What | Check |
|---|---|---|
| Rollback bar | It was saved above `Cut_RackGuideInserts` / `Cut_ServoOutputHole`. Moved to the end | output hole back |
| `Cut_ServoCaseClearance` | Opening inside your frame widened to X −30.5…10.5, Z −11.6…−31.9, Y 6.35…11.7. The bars overlapped the servo case by 1 mm | −504.51 mm³ (calc 504.5); servo ↔ chassis now 0 |
| `Cut_ServoBoltHoles_3.4` (was `Cut_ServoScrewPilots`) | 4 holes Ø3.05 → Ø3.4 through-all at X −34.5 / 14.5, Z −16.75 / −26.75 | −82.98 (calc 83.0) |
| `Cut_ServoNutTraps_5.7AF` | Hex pockets 5.7 AF (flats facing ±X) × 7.0 deep, cut up from the deck bottom Y 0 | −533.62 (calc 533.62) |
| Mate refs | `Plane_ServoBoltX_Rt/Lt`, `Plane_ServoBoltZ_F/B`, `Axis_ServoBolt_RtF/RtB/LtF/LtB`, `Plane_NutTrapCeiling` (Y 7.0), `Plane_ServoBoltHead` (Y 15.9 = eyelet top) | — |

Your `ServoPosts` sketch is untouched. The clearance is a separate cut so the history stays stable (same approach as `Cut_RemoveOldServoMount`).

## Stack-up (assembly Y, mm)

Bolt head on the eyelet top at 15.9. Screw tip at **1.9**. Nut 3.0…7.0 against the pocket top, so the tip ends 1.1 past the nylon. Deck bottom / lever top at 0.

- M3×12: tip at 3.9, so it never gets through the nylon.
- M3×16: tip at −0.1, so it hits the levers.

Outer pocket walls are thin. On −X the wall is 0.75 to the deck edge at X −38.1. On +X it's 0.65 to the post edge, but only over the 0.65 mm the pocket goes up into the post.

## Assembly

- 8 components (`Screw_M3x14-1…4`, `Nut_M3_Nyloc_DIN985-1…4`), 24 mates: `bolt<pos>_axis`/`_seat` and `nut<pos>_axis`/`_seat`, with pos = RtF, RtB, LtF, LtB. Axis coincident with the chassis axis, Top Plane coincident with the head or ceiling plane. Fasteners spin freely. Mate errors: 0.
- Full interference: only the allowed list, plus each **M3 shank ↔ servo eyelet 5.40 mm³ and head ↔ eyelet lip 0.31 mm³**. The CAD brass eyelet is Ø2.7 inside. If the real eyelet won't take an M3, remove the eyelets.
- Bolts and nuts stay at Y ≥ 1.9 and every steering part is at Y ≤ 0, so rack travel can't reach them.

## Notes

- `tools/solidworks/asmlib.py` now defaults to `V7_RCAssembly_RevB`.
- The pinion carried into V7 is your working-copy edit (height 15.57 vs 15.8 in V6). I didn't check what else changed in it.
