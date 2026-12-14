---
type: printer
title: Bambu Studio: where to find settings
summary: Menu paths for Z hop, travel, per-object settings and other settings that are easy to miss
status: draft
applies_to: [bambu-p2s]
sources:
  - https://forum.bambulab.com/t/change-retraction-when-filament-changes/118559
  - https://forum.bambulab.com/t/p1-print-head-dragging-on-infill/49033/3
  - https://stacksheriff.com/3d-printing/z-hop-bambu-studio-every-mode-use/
  - Owner's Bambu Studio 2.x, 2026-11/12
last_reviewed: 2026-12-14
---

# Bambu Studio: where to find settings

Many settings only show with the **Advanced** toggle on. Menu names can shift between versions.

| Setting | Where | Notes |
|---|---|---|
| Z hop when retracting | **Filament** (pencil icon) → Advanced → **Setting Overrides** | Per filament; overrides the printer value. 0.4 mm for PETG. Save as your own filament profile. |
| Z hop height / type | **Printer** (pencil) → **Extruder** → Retraction | Applies to every filament on that nozzle. Not in the Process tab, whatever the nozzle. |
| Avoid crossing walls | Process → **Quality** (Advanced) | |
| Reduce infill retraction | Process → **Others** → G-code output | Skips retraction (and Z hop) over infill; turn off if the nozzle drags. |
| Start G-code (e.g. wipe temperature) | Printer → **Machine G-code** | Edit a copy of the preset, never the system one. |
| Periodic wipe | Printer → Machine G-code → Time lapse G-code | See [`periodic-nozzle-wipe.md`](periodic-nozzle-wipe.md). |
| Per-object settings | Object list → switch **Global → Objects**, or right-click the object → **Add settings** | Different walls/infill/speeds per part on one plate. |

## Per-object speed-ups for hidden parts
Measured on the 0.6 HF ammo-box tray (PrusaSlicer estimates, ratios hold in Bambu Studio). Thin-walled parts are mostly walls, so lower infill barely helps. What did help, for a part nobody looks at (~24 % faster, ~+3 g):
- Wider lines: inner walls 0.75, sparse infill 0.80, internal solid infill 0.75 mm.
- Infill combination (infill every 2 layers).
- Outer wall speed = inner wall speed; faster small perimeters.
- 0.36 mm layers.

Keep visible parts at the profile. **Never change the flow ratio** to "add plastic": it is a calibration value. Hole sizes depend on layer height and speed, so redo the hole test after changing these.
