---
type: problem
title: PETG sticks to the nozzle / nozzle catches the print
status: draft
applies_to: [petg, petg-cf]
severity: functional
summary: Blobs on the nozzle, dragging over walls; how to clean safely and prevent it
symptoms: ["plastic stuck on nozzle", "blob on hotend", "nozzle drags on print", "burnt bits on print", "string at start of print"]
sources:
  - https://wiki.bambulab.com/en/p2s/manual/p2s-faq
  - https://wiki.bambulab.com/en/filament-acc/filament/print-quality/filament-sticks-to-nozzle
  - https://forum.bambulab.com/t/any-truly-good-solutions-for-petg-getting-stuck-to-nozzle/144768
last_reviewed: 2026-12-14
---

# PETG sticks to the nozzle

## Symptoms
PETG collects around the nozzle tip, drops brown/black blobs onto the print, the nozzle knocks walls of parts with many holes.

## Causes
1. Wet filament.
2. Nozzle travelling low over printed walls (no Z hop).
3. Torn or missing silicone sock.
4. Temperature above the profile.
5. Wipe at start with a too-cool nozzle (PETG-CF string, see [`../filaments/petg-cf.md`](../filaments/petg-cf.md)).

## Fixes
**Cleaning:**
- Heat the nozzle from the printer screen or app to **240–250 °C** (PETG is soft there). Above ~270 °C PETG chars and sticks harder; ~280 °C only briefly for already-burnt residue. P2S max is 300 °C.
- **Take the silicone sock off** first or the brush tears it; refit it after (replace if torn: it is the main protection).
- Use a **brass** brush (magnet must not stick; suede-shoe brushes are often brass), a folded **cotton** rag held with pliers, a wooden stick for soft lumps, tweezers for strings.
- Don't use: paper towel (scorches, leaves fluff), synthetic cloth (melts), knives/screwdrivers/steel wire (damage, wire bits in fans), any liquid on a hot nozzle. IPA only on a cold nozzle.
- Mind the heater and thermistor wires.

**Prevention:**
1. Dry the spool 65–75 °C ≥ 8 h; store dry.
2. Z hop 0.4 mm, Avoid crossing walls, Reduce infill retraction off if it still drags (see [`../printer/bambu-studio-settings-map.md`](../printer/bambu-studio-settings-map.md)).
3. Stay at the profile temperature.
4. Long prints: [periodic nozzle wipe](../printer/periodic-nozzle-wipe.md).

## Related
[`../filaments/petg.md`](../filaments/petg.md)
