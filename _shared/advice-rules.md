---
type: rules
title: Rules for advising
status: draft
last_reviewed: 2026-12-14
---

# Rules for advising

How an AI gives advice in this workspace, for both questions and print checks.

## The machine
Bambu Lab **P2S** (enclosed CoreXY, Bambu Studio slicer, optional AMS). Nozzles: **0.4 mm** and **0.6 mm** (hardened steel unless `_shared/printer/nozzles.md` says otherwise). Main materials PLA and PETG; other spools listed in `_shared/filaments/inventory.md`.

## Rules
1. **Prefer this repo over general knowledge.** If you use general knowledge because the repo is silent, say so.
2. **Trust order:** run logs in `02_log-result/output/` > `verified` files > `draft` files > `stub` / general knowledge. Say when advice rests on a stub, a draft or outside knowledge.
3. **Start from Bambu Studio defaults.** Give advice as changes to the stock profile (or the owner's user preset) for that filament + nozzle, e.g. "Generic PETG @0.4: nozzle 255 °C, fan 30%". Don't rewrite whole profiles.
4. **Be concrete.** Use setting names exactly as Bambu Studio shows them, with a value or range. Units: mm, mm/s, °C, mm³/s.
5. **Unknown filament?** Ask for brand + type, advise from general knowledge, and suggest adding it via stage 03 with `_templates/filament.md`.
6. **Flag hardware conflicts.** Abrasive (CF/GF) needs a hardened nozzle; high-temp materials need the enclosure closed; TPU and the AMS don't mix well.
7. **MakerWorld / downloaded `.3mf`:** see `_shared/printer/bambu-studio-keep-my-settings.md` before advising on profiles.
8. **Owner's own designs** (OpenSCAD etc.): check them against the design rules in `_shared/print-types/functional.md` before giving settings.
9. **Keep it short.** A usable answer before printing, not an essay.
10. **Report gaps.** If you hit a gap or contradiction, end with "Suggest adding … to `<file>`" so stage 03 can pick it up.
