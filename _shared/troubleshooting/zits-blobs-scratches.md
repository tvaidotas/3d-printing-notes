---
type: problem
title: Zits, blobs, scratches and messy seams on walls
status: draft
applies_to: [all]
severity: cosmetic
summary: Bumps and lumps on walls, scratch lines across surfaces, rough line in inner corners, even when printing slow
symptoms: ["blobs on walls", "zits", "bumps on surface", "scratches on print", "rough seam", "messy inner corner", "bad quality even slow", "nelygus pavirsius"]
sources:
  - https://wiki.bambulab.com/en/knowledge-sharing/common-print-quality-problem
  - https://wiki.bambulab.com/en/filament-acc/filament/print-quality/filament-sticks-to-nozzle
  - https://wiki.polymaker.com/printing-tips/common-printing-issues/blobs-and-oozing
  - Owner's shoe holder photos, 2026-12-17 (black filament, P2S)
last_reviewed: 2026-12-17
---

# Zits, blobs, scratches and messy seams

## Symptoms
- Small bumps scattered on walls, or columns of bumps.
- Thin scratch lines crossing the surface, often with a lump at one end.
- A rough, lumpy, "melted" line running up a concave (inner) corner or groove.
- The owner's case (shoe holder, 2026-12): all three at once, and printing slower did not help.

All three together usually share one root: **plastic oozing and collecting on the nozzle**, which then drops off (blobs) and is dragged over the part (scratches), worst at the seam/corners.

## Causes
Most likely first.
1. **Wet filament** (PETG especially): steam bubbles → ooze, zits, rough walls, crackling sound.
2. **Flow ratio too high** (PETG > ~0.96) → excess at seams and corners, plastic builds up on the nozzle.
3. **No Z hop / travel over the part** → nozzle and its blob scratch the surface.
4. **Slow speed with a hot nozzle**: the melt sits longer and oozes more. Slowing down below the preset can make it worse.
5. Seam position Random/Nearest → zits spread over the surface; seam in a concave corner → lumpy corner line.
6. Dirty nozzle, torn silicone sock, worn wiper.

## Fixes
Cheapest first; print the diagnostic set ([tvaidotas/3d calibration/diagnostic-set-v1](https://github.com/tvaidotas/3d/blob/main/calibration/diagnostic-set-v1/PRINTING.md)) before and after each.
1. Dry the filament (PETG 65 °C 8 h, PLA 55 °C 8 h).
2. Clean the nozzle at ~240 °C, check sock and wiper; see [`petg-sticks-to-nozzle.md`](petg-sticks-to-nozzle.md).
3. Flow Rate calibration; Flow Dynamics; temperature tower. See [`../printer/calibration.md`](../printer/calibration.md).
4. Z hop when retract 0.4 mm (Filament → Setting Overrides); Avoid crossing walls on; Reduce infill retraction off if drag marks remain. Paths: [`../printer/bambu-studio-settings-map.md`](../printer/bambu-studio-settings-map.md).
5. Seam position → Back (or Aligned); try scarf seam.
6. Keep outer wall speed near the preset instead of slowing down; if slow is wanted, lower the nozzle temperature 5–10 °C with it.
7. Long PETG prints: [`../printer/periodic-nozzle-wipe.md`](../printer/periodic-nozzle-wipe.md).

## Prevention
Store PETG dry; tuned filament preset per spool type; Z hop in the filament preset.

## Related
[`petg-sticks-to-nozzle.md`](petg-sticks-to-nozzle.md), [`../filaments/petg.md`](../filaments/petg.md)
