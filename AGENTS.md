# AGENTS.md: entry point for any AI working in this repo

This file only routes. Content lives in the files it points to.

Workspace: 3D printing knowledge base for one owner (Tadas) with a **Bambu Lab P2S**, **0.4 / 0.6 mm** nozzles, mainly **PLA / PETG**. Read [`CONTEXT.md`](CONTEXT.md) once for the big picture.

## What are you here to do?

| Task | Go to |
|---|---|
| Answer a question ("why is my PETG stringing?") | [`_shared/advice-rules.md`](_shared/advice-rules.md), then the matching shelf below |
| Check a specific print before it starts (model + filament + nozzle) | [`01_check-print/CONTEXT.md`](01_check-print/CONTEXT.md) |
| Record how a print went | [`02_log-result/CONTEXT.md`](02_log-result/CONTEXT.md) |
| Turn print results into lasting knowledge / add a filament or problem | [`03_update-knowledge/CONTEXT.md`](03_update-knowledge/CONTEXT.md) |

## Shelves (reference knowledge, in `_shared/`)

| Need | Catalog |
|---|---|
| Printer, nozzles, calibration, Bambu Studio / MakerWorld | [`_shared/printer/README.md`](_shared/printer/README.md) |
| A material, or what spools the owner has | [`_shared/filaments/README.md`](_shared/filaments/README.md) |
| Settings by goal (functional, visual, minis, large, fast) | [`_shared/print-types/README.md`](_shared/print-types/README.md) |
| A failure, by symptom | [`_shared/troubleshooting/README.md`](_shared/troubleshooting/README.md) |
| Checklists | [`_shared/checklists/README.md`](_shared/checklists/README.md) |

## Ground rules
- Load only what the task needs; follow the stage contract's input list.
- Never edit `_shared/` except in stage 03.
- New files are copied from [`_templates/`](_templates/).
- Catalog tables between `GENERATED` markers are rebuilt by `python3 _tools/build_indexes.py`; don't hand-edit them.
- Before finishing any change, run `python3 _tools/check_links.py`.
- Reply to the owner in Lithuanian if he writes in Lithuanian; files stay in English.
