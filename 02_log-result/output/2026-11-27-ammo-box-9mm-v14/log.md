---
type: print-log
run: 2026-11-27-ammo-box-9mm-v14
result: failed
fed_back: true
filament: PETG
nozzle: 0.6 HF
preset: 0.3 mm layer, box printed on its back
---

# Log: 9mm ammo box V14 (own OpenSCAD design)

## Settings changed vs. the check
- No check was run (stage 01 did not exist yet).

## What happened
Empty drawer fell out when shaken hard. Top lines near the latch button printed badly. Cause: the catch window wall the hook pulls against printed as a 14 mm bridge (box on its back), sagged into a ramp, and the hook only engaged 1.4 mm with a soft ~1 N arm.

## Lesson
The load-bearing face of a latch must not be a bridge in the print orientation. See `_shared/print-types/snap-fits-and-latches.md`.
