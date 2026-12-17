---
type: printer
title: Calibration
summary: Which calibrations to run, in what order, how to read them, and where the values go
status: draft
applies_to: [bambu-p2s]
sources:
  - https://wiki.bambulab.com/en/bambu-studio/Calibration
  - https://wiki.bambulab.com/en/software/bambu-studio/calibration_pa
  - https://wiki.bambulab.com/en/software/bambu-studio/calibration_flow_rate
  - https://wiki.bambulab.com/en/knowledge-sharing/common-print-quality-problem
last_reviewed: 2026-12-17
---

# Calibration

Owner's diagnostic print set (walls/seam, top/travel, stringing) and the full step-by-step guide:
[tvaidotas/3d `calibration/diagnostic-set-v1/PRINTING.md`](https://github.com/tvaidotas/3d/blob/main/calibration/diagnostic-set-v1/PRINTING.md).

## Before any calibration
Results are unreliable with **wet filament**, transparent filament, or a dirty/non-sticky plate (Bambu wiki). Dry first, clean the nozzle, wash the plate.

## Order and how to read
All in Bambu Studio → **Calibration** tab. Change one thing at a time.

| # | Test | Read | Value goes to |
|---|---|---|---|
| 1 | Temperature tower | Lowest block with clean glossy walls, strong layers, least stringing | Filament → Nozzle temperature |
| 2 | Flow Dynamics (pressure advance K) | Auto on P2S; manual: line/pattern with even corners, no bulge or gap | Stored per filament slot; tick "Flow Dynamics Calibration" in the print dialog for a new spool |
| 3 | Flow Rate Pass 1 → Pass 2 | Smoothest top surface under low-angle light; new = old × (100 + modifier) / 100 | Filament → Flow ratio |
| 4 | Retraction tower (optional) | Shortest length with no strings | Filament → Setting Overrides → Retraction length (PETG ≤ 2 mm) |
| 5 | Max Volumetric Speed (optional) | Height where walls get rough: start + height × step, minus 10 % | Filament → Max volumetric speed |

After calibrating, start a new project (calibration mode stays on otherwise).

## When to redo
New brand/type of filament, new or worn nozzle, filament that got damp, a change of print temperature or max volumetric speed (Bambu wiki, PA page). Flow dynamics results jitter ~10 % run to run.

## Typical values (starting points, not measured on the owner's printer yet)
| Material | Flow ratio | Note |
|---|---|---|
| PETG | 0.93–0.96 | Above ~0.96 makes nozzle-sticking/zits more likely (Bambu wiki) |
| PLA | 0.95–0.99 | |

## Owner's results
| Date | Filament | Nozzle | Temp | K | Flow ratio | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |
