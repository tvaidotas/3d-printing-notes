---
type: print-type
title: Functional parts (brackets, holders, clamps, tool handles)
summary: Strength-first settings and design rules for load-bearing parts; includes owner's real failures
status: draft
priorities: [strength, fit, durability]
sources:
  - Owner's prints 2026-11/12 (see 02_log-result/output/2026-12-13-shovel-handle-v2, 2026-12-10-ammo-box-9mm-v21)
  - Design reviews of owner's OpenSCAD parts (shovel handle, holster, MOLLE tourniquet holder), 2026-12
  - General knowledge (PETG strength figures are typical datasheet values, not measured)
last_reviewed: 2026-12-14
---

# Functional parts

## When this applies
The part carries load, gets clamped or screwed, or must fit something real: brackets, clamps, holders, holsters, handles, mounts, boxes with moving parts.

## Nozzle choice
- **0.6 mm** for big, chunky parts (faster, stronger layer bonding). Owner's 9mm ammo box worked well at 0.6 HF / 0.3 mm, 2 walls, 15 % infill.
- **0.4 mm** when the part has fine features: small gaps (≈1.2 mm), small holes, teeth/serrations under ~2 mm, text.

## Key settings
Start from the stock Bambu Studio PETG profile for the nozzle and change:

| Setting | Recommended | Why |
|---|---|---|
| Layer height | 0.20–0.24 (0.4) / 0.24–0.30 (0.6) | |
| Wall loops | 4–6 | Strength comes mostly from walls; 6 for clamps/holsters |
| Top/bottom shell layers | 4–5 | |
| Sparse infill | 30–40 % gyroid; **100 %** for small critical parts (latches, hinge parts, adapters) | |
| Nozzle temperature | +5–10 °C over profile | Better layer adhesion (parts usually break between layers) |
| Part cooling fan | ~30–40 % max | Same reason |
| Supports | Off (design so they aren't needed) | Supports inside holes/bushings are nearly impossible to remove |
| Brim | Outer only, 5 mm for tall/narrow parts or small footprints | |
| Plate | Textured PEI for PETG | Smooth PEI + PETG sticks too hard; use glue stick there |

Don't let **Auto orient** move a part that was designed in its print orientation.

## Design rules (for owner's own models)
- **Overhangs ≤ 45°.** Chamfer undersides at 45° instead of flat ledges.
- **Horizontal holes: teardrop shape**, point up. **Horizontal square holes: rotate 45° (diamond).** Both print without supports.
- **Keep bridges short.** A 20.5 mm bridge (bushing ceiling) sagged and had to be scraped out on the owner's print. Chamfer the top corners so the bridge is ≤ ~8 mm, and leave +0.3–0.5 mm clearance above sliding parts.
- **Check for floating parts.** A slicer warning "Floating object part" means a feature starts in mid-air (seen on a MOLLE holder whose leg began 8 mm above the bed).
- **Round or chamfer edges you touch.** Sharp edges on a grip were painful without gloves.
- **Layer lines are the weak direction.** Orient so the main load runs along the layers, not across them. Inter-layer strength of PETG is roughly half of in-layer.
- **Test piece first.** Print a small section with the critical fit (a ring, one hole row, the top of a holster) before a multi-hour print. For boxes, the Cut tool can slice off a ~3 mm frame of the base to test the fit in ~10 min.
- **Load-bearing faces must not be bridges.** Check which faces point down in the print orientation.
- **Walls in whole line widths, features ≥ 2 line widths.** Details and latch rules: [`snap-fits-and-latches.md`](snap-fits-and-latches.md).
- **Thin-walled parts: add walls, not infill.** For hidden parts, per-object speed-ups: [`../printer/bambu-studio-settings-map.md`](../printer/bambu-studio-settings-map.md).

## Fasteners
- **Don't print bolts that get tightened.** The owner's printed ~M8–M14 bolts (printed upright, head down) **all snapped at the head/thread junction** while tightening: that junction is a layer line plus a stress concentration, and plastic-on-plastic thread friction eats most of the torque. Use steel bolts.
- **Carriage bolts (DIN 603) + square/diamond hole** stop the bolt turning, so one hand or one tool is enough. Add a **wide washer (DIN 9021)** under nuts on plastic.
- **Wing nuts (DIN 315)** for tool-free adjustment.
- **Prefer plain nuts (DIN 934) over nylon-insert nuts (DIN 985) on carriage bolts in plastic:** the nyloc's drag torque goes into the square neck and can strip the plastic hole.
- **Clamps:** gap between halves ~1–1.5 mm, bolts as close to the clamped tube as possible, thick ears. A 3 mm gap with bolts far out let the ears bend and crack. A strip of bicycle inner tube in the clamp adds grip and lets halves close.
- **Heat-set inserts:** check the hole depth against insert length and leave ≥ 2 mm wall to any cavity. Use blind holes, never through into a cavity where the screw tip would rub something.
- **Nut traps:** M5 hex is 8.0 mm across flats; size the trap for clearance (≈ Ø9.6 mm across corners), and keep ≥ 3 mm plastic under heads/nuts (or add a washer).
- **Check screw length** so the tip doesn't poke into a cavity or stop parts seating.

## Material notes
- **PETG** for outdoor, cold or impact use and anything that flexes; PLA turns brittle in cold and clips crack over time.
- **PETG softens in a hot car** (glass transition ~80 °C, deforms earlier under load). Don't leave PETG holders in the sun.

## Common pitfalls
Stringing in small holes (trim after printing), elephant foot on tight fits, sagging bridges (see above). PETG on the nozzle: [`../troubleshooting/petg-sticks-to-nozzle.md`](../troubleshooting/petg-sticks-to-nozzle.md). More troubleshooting files in build step 3.
