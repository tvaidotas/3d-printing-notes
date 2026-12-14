---
type: print-type
title: Snap-fit latches, flexures and sliding drawers
summary: Design and test rules for printed latches, flex arms and springs; lessons from 21 versions of a drawer box
status: verified
priorities: [fit, reliability, durability]
sources:
  - Owner's 9mm ammo box, versions V7 to V21 (2026-11-24 to 2026-12-10), PETG, 0.6 HF; V21 works (see 02_log-result/output/2026-12-10-ammo-box-9mm-v21)
  - Failed prints V14 and V16 (see 02_log-result/output/2026-11-27-ammo-box-9mm-v14, 2026-12-01-ammo-box-9mm-v16)
  - Force and deflection numbers are simple beam-model estimates (PETG E ≈ 2000 MPa), not measurements
last_reviewed: 2026-12-14
---

# Snap-fit latches, flexures and sliding drawers

Read this with [`functional.md`](functional.md) when a design has a latch, clip, flex arm, printed spring or a drawer that must stay shut. Every rule below cost the owner at least one reprint.

## The latch must hold by shape, not by friction
- **Catch face square or undercut.** A 45° catch face held at first, then wore smooth and acted as a ramp: the drawer fell out when shaken (V16). Use a 90° face, or better a **12–15° undercut (barb)** so pulling draws the hook deeper.
- **The face the hook pulls against must not be a bridge or an overhang.** In V14 that face printed as a 14 mm unsupported bridge; it sagged into a slope that pushed the hook out. Check which faces point down in the **print orientation**; make the load-bearing one a vertical wall or a 45° slope.
- **Engagement ≥ ~1.5–2.2 mm.** 0.25 mm teeth are useless: printed edges round off by about that much. Engagement deeper than the wall it hooks into holds nothing extra.
- **Limit side play to about ±0.15 mm** so the hook can't slide off its catch sideways.
- **Two arms that must both be pressed** (one each side): sideways shaking pushes one in and the other out, so it can't open by itself.
- **Recess the push buttons** slightly below the surface so a bag or pocket can't press them.

## The latch must also open
- **Check release travel at the hook, not at the button.** A hook that sits nearer the arm's root moves only a fraction of the button travel (~54 % in V10). Needed: hook travel > engagement + ~0.3 mm margin.
- **Check that the arm tip doesn't bottom out** on the wall behind it before the hook clears. V10 could never open, and closing needed ~30 N, because of this.
- **Longer, thinner arms bend more evenly** but get soft. A soft arm (~1 N) only gives a weak click; ~3–4 N per side felt right in PETG.
- **Design for print error:** it should still open if the part prints 0.3 mm short or narrow. Leave ~1.0 mm behind the drawer; add 0.25 mm front clearance if it rubs.
- **Chamfer the entry 0.5 mm / 45°** so the latch cams itself in when you push the drawer shut.

## Printed springs and flex arms (PETG)
- **Long and thin beats short and thick.** Two 29 × 1.5 mm leaf springs ran at 0.6–0.8 % strain; PETG yields around 2.5 %. Short, thick springs (like the owner's earlier GoPro mount) get stiff fast and give little travel.
- **Expect ~30 % force loss over months** (creep). Size for that.
- **Add a hard stop** so the flexure can't bend past its safe range.
- **PETG over PLA for anything that flexes.** PETG is less stiff (make arms thicker, e.g. 1.85 → 2.4 mm) but much tougher; PLA clips crack over time and soften at ~55–60 °C (car in summer), PETG at ~75–80 °C.

## Geometry details that matter on a 0.6 nozzle
- **Features at least 2 line widths wide.** 0.8 mm knurling ribs barely print; 1.2 mm works.
- **Parts that only touch must overlap** (~0.4 mm) or the slicer makes them separate bodies.
- **Walls in whole line widths:** 2.52 mm = 4 × 0.63 (0.6 nozzle) = 6 × 0.42 (0.4 nozzle); no gap fill, less plastic.
- **Holes for a round object:** a 0.6 mm 45° chamfer at the top self-centres and removes top-layer burrs at no cost. Don't add press-fit ribs: object diameters vary by maker and print error is ±0.1–0.2 mm, so it either jams or rattles. A slight rattle is fine.
- **PETG holes on 0.6 come out 0.1–0.3 mm small.** Print a labelled hole test plate (e.g. 10.2 / 10.4 / 10.6 / 10.8 mm, ~10 min) with the same nozzle, filament and layer height, and pick the smallest hole the object drops into freely.

## Test before the full print
1. Model check (OpenSCAD or CAD): no collisions closed, pushed fully in, and pulled; hook clears at full button press; parameters driven from a few inputs with `assert` checks.
2. **Print only the latch zone** (front of the box + drawer frame without the holes, ~45 min / ~55 g on 0.6) and test: does it click, hold when shaken hard, open with both buttons?
3. Only then print the full set (~3 h / ~180 g for the box).

Skipping step 2 cost several full reprints on the ammo box.
