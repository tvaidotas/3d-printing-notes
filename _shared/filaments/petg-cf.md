---
type: filament
material: PETG
variant: CF
title: PETG-CF (carbon fibre filled)
summary: Matte, stiffer PETG; abrasive; start-of-print wipe leaves a string on a cold nozzle
status: draft
abrasive: true
needs_enclosure: false
ams_compatible: true
drying: "65–75 °C for ≥ 8 h"
bambu_studio_profile: "Bambu PETG-CF (or the brand's profile)"
sources:
  - https://wiki.bambulab.com/en/filament-acc/filament/print-quality/filament-sticks-to-nozzle
  - Owner's question 2026-12-05 (start wipe string); fix not yet confirmed
last_reviewed: 2026-12-14
---

# PETG-CF

## Overview
PETG with chopped carbon fibre: matte look, stiffer, hides layer lines. Abrasive: the P2S stock nozzles are hardened steel, so it's fine. Same nozzle-sticking habits as [PETG](petg.md).

## Settings
Use the stock PETG-CF profile for the nozzle. Prefer 0.6 for fewer clogs.

## Storage and drying
Dry 65–75 °C for ≥ 8 h, store sealed.

## Common problems
- **Hanging string from the start-of-print nozzle wipe.** The start G-code wipes while the nozzle is still cooler than printing temperature, so PETG-CF smears and drags a string. Suggested fix (unconfirmed): copy the printer preset and in **Machine start G-code** raise the `M109 S…` before the wipe to ~220–230 °C. Also dry the spool, check the silicone sock and the wiper. Report the result so this can move to verified.
- Nozzle buildup: [`../troubleshooting/petg-sticks-to-nozzle.md`](../troubleshooting/petg-sticks-to-nozzle.md).

## Good for / avoid for
- Good: stiff brackets, matte visible parts.
- Avoid: flex arms and snap-fits (stiffer, less tough than plain PETG).

## Brand notes
None yet.
