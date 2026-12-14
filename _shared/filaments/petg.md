---
type: filament
material: PETG
variant: none
title: PETG
summary: Main material; tougher and more heat resistant than PLA; sticks to the nozzle, needs drying and Z hop
status: draft
abrasive: false
needs_enclosure: false
ams_compatible: true
drying: "65–75 °C for ≥ 8 h"
bambu_studio_profile: "Bambu PETG HF"
sources:
  - https://wiki.bambulab.com/en/filament-acc/filament/print-quality/filament-sticks-to-nozzle
  - Owner's prints 2026-11 to 2026-12 (ammo boxes, box insert, holders) on 0.6 HF
last_reviewed: 2026-12-14
---

# PETG

## Overview
Owner's main material for functional parts. Tougher than PLA (flexes instead of cracking), softens at ~75–80 °C instead of ~55–60 °C, OK outdoors and in cold. Less stiff than PLA: make flex arms thicker. Downsides: strings, collects blobs on the nozzle, sticks very hard to smooth PEI.

## Settings
Start from the stock **Bambu PETG HF** profile; don't raise the temperature above it for normal prints (hotter PETG oozes more and sticks to the nozzle). For strength see [`../print-types/functional.md`](../print-types/functional.md).

| Setting | 0.4 mm | 0.6 mm HF | Notes |
|---|---|---|---|
| Layer height (mm) | 0.20 | 0.30 | 0.6 HF / 0.30 Standard is the owner's proven baseline |
| Plate type | Textured PEI | Textured PEI | Smooth PEI: use glue stick as a release layer |
| Max volumetric speed (mm³/s) | profile | profile | |
| Z hop when retracting | 0.4 mm | 0.4 mm | Filament → Setting Overrides; stops the nozzle catching walls |
| Enclosure door | can stay closed | | |

**Z hop and travel** (where to find them: [`../printer/bambu-studio-settings-map.md`](../printer/bambu-studio-settings-map.md)): Z hop 0.4 mm, type Slope or Auto, **Avoid crossing walls** on. If the nozzle still drags, turn **Reduce infill retraction** off. Parts with many holes (ammo trays) travel over walls a lot and need this most.

**Supports** (when unavoidable): painted, Normal (manual), Snug, top Z distance 0.25 mm, 3 interface layers, interface spacing 0.2 mm, rectilinear, XY distance 0.5 mm. With the AMS, use **PLA or Bambu Support for PLA/PETG as the interface** with top Z 0: it releases cleanly.

## Storage and drying
Hygroscopic. Dry **65–75 °C for at least 8 h** (owner did 12 h). It takes moisture back within days: keep it in the AMS with fresh desiccant or a sealed bag. Wet PETG strings more and sticks to the nozzle more.

## Common problems
- Blobs / buildup on the nozzle, nozzle catching the print: [`../troubleshooting/petg-sticks-to-nozzle.md`](../troubleshooting/petg-sticks-to-nozzle.md). For long prints use the [periodic nozzle wipe](../printer/periodic-nozzle-wipe.md).
- Holes come out 0.1–0.3 mm small on 0.6: print a hole test plate (see [`../print-types/snap-fits-and-latches.md`](../print-types/snap-fits-and-latches.md)).

## Good for / avoid for
- Good: functional parts, clips, flexures, boxes with drawers, outdoor holders.
- Avoid: parts left in a hot car in the sun; very fine detail (strings).

## Brand notes
- Bambu PETG HF: owner's main PETG, works with the stock profile on 0.6 HF.
- PETG-CF: see [`petg-cf.md`](petg-cf.md).
