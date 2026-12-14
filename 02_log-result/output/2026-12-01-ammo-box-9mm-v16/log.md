---
type: print-log
run: 2026-12-01-ammo-box-9mm-v16
result: failed
fed_back: true
filament: PETG
nozzle: 0.6 HF
preset: 0.3 mm layer, 2 walls, 15 % infill
---

# Log: 9mm ammo box V15/V16 (own OpenSCAD design)

## Settings changed vs. the check
- No check was run.

## What happened
The latch held at first, then the 45° catch edges wore smooth and the drawer slid out when shaken; there was also side play. Fixed in V17 with a 12–15° undercut barb and ±0.15 mm side play; V21 finally worked (2026-12-10).

## Lesson
A 45° catch acts as a ramp once worn; use a square or undercut face and print a latch-zone test first. See `_shared/print-types/snap-fits-and-latches.md`.
