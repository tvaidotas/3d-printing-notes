# _shared/filaments: one file per material type

One file per **material** (not brand); brand differences go in that file's `## Brand notes`. What the owner actually owns: [`inventory.md`](inventory.md) (hand-maintained).

Add a material in stage 03 by copying [`_templates/filament.md`](../../_templates/filament.md). Keep `status: draft` until printed with, then `verified`.

<!-- BEGIN GENERATED: run `python3 _tools/build_indexes.py`, do not edit by hand -->
| File | Status | Summary |
|---|---|---|
| [`inventory.md`](inventory.md) | draft | Spools the owner currently has |
| [`petg-cf.md`](petg-cf.md) | draft | Matte, stiffer PETG; abrasive; start-of-print wipe leaves a string on a cold nozzle |
| [`petg.md`](petg.md) | draft | Main material; tougher and more heat resistant than PLA; sticks to the nozzle, needs drying and Z hop |
| [`pla.md`](pla.md) | stub | Main material; easy, rigid, low heat resistance |
<!-- END GENERATED -->
