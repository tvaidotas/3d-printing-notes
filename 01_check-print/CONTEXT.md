# 01_check-print: settings, risks and checklist before a print

## Inputs
Working:
- The owner's request (chat, photo, link). Save it as `output/<run>/request.md` from [`_templates/request.md`](../_templates/request.md). Run id: `YYYY-MM-DD-short-name`.

Reference (load only what applies):
- [`_shared/advice-rules.md`](../_shared/advice-rules.md): always
- [`_shared/printer/bambu-p2s.md`](../_shared/printer/bambu-p2s.md): always
- [`_shared/printer/nozzles.md`](../_shared/printer/nozzles.md): always
- [`_shared/filaments/inventory.md`](../_shared/filaments/inventory.md) and the one matching `_shared/filaments/<material>.md`
- The matching `_shared/print-types/<type>.md` (catalog: [`README`](../_shared/print-types/README.md))
- [`_shared/printer/bambu-studio-keep-my-settings.md`](../_shared/printer/bambu-studio-keep-my-settings.md): only if the model is a MakerWorld/downloaded `.3mf`
- The pre-print checklist from [`_shared/checklists/README.md`](../_shared/checklists/README.md), once it exists
- Past runs with the same filament or model: grep `../02_log-result/output/` for the material or model name

## Process
1. Fill the request; if filament or nozzle is "not sure", recommend one.
2. Write `output/<run>/check.md` from [`_templates/print-check.md`](../_templates/print-check.md).
3. Show the owner the summary, setting changes and risks in chat.

## Output
`01_check-print/output/<run>/request.md` and `check.md`.

## Check
Person: the owner reads it and says go; set `approved: true` in `check.md`. Not approved → revise.
