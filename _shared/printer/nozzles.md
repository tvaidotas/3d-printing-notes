---
type: nozzle
title: Nozzles: 0.4 mm vs 0.6 mm
summary: 0.4 vs 0.6: when to use which, layer heights, flow, line widths
status: draft
applies_to: [bambu-p2s]
sources:
  - https://wiki.bambulab.com/en/p2s/manual/p2s-faq
  - Owner's prints and slicer comparisons 2026-11/12
last_reviewed: 2026-12-14
---

# Nozzles: 0.4 mm vs 0.6 mm

The owner has a **0.4 mm** (standard, came with the printer) and a **0.6 mm High Flow (HF)** hotend. P2S hotends are hardened steel; available sizes 0.2 / 0.4 / 0.6 / 0.8.

| | 0.4 | 0.6 HF |
|---|---|---|
| Line width | 0.42 | 0.63 |
| Typical layer | 0.20 | 0.30 (0.36 for hidden parts) |
| Wall of 2.52 mm | 6 lines | 4 lines |
| Smallest reliable feature | ~0.8 mm | ~1.2 mm (2 lines) |
| Ammo box set, PETG (example) | 5 h 05 min, 154 g | 3 h 02 min, 176 g |

- **0.6 HF** for chunky functional parts and boxes: ~40 % faster, a bit more plastic, stronger layers. Holes print 0.1–0.3 mm small in PETG.
- **0.4** for fine features, text, small holes, teeth under ~2 mm.
- Design walls as whole line widths (see [`../print-types/snap-fits-and-latches.md`](../print-types/snap-fits-and-latches.md)).
- When swapping, set the matching nozzle in the printer preset; the printer warns when the sliced nozzle doesn't match the installed one.
