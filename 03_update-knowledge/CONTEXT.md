# 03_update-knowledge: turn results and research into lasting knowledge

The only stage allowed to edit `_shared/`.

## Inputs
Working (any of):
- Logs with `fed_back: false`: `grep -l "fed_back: false" 02_log-result/output/*/log.md`
- An owner request: "add filament X", "add problem Y", research for build steps 2–4
- "Suggest adding …" notes from earlier answers

Reference:
- The `_shared/` file(s) being changed, and their template in [`_templates/`](../_templates/)

## Process
1. For each lesson, find the **one** home for the fact (filament, problem, print type, printer). Update it there; link from elsewhere instead of copying.
2. A lesson confirmed by a real print can raise that file's `status` to `verified`.
3. New file → copy the template, fill frontmatter (`summary` is required for catalogs).
4. Set `fed_back: true` on the logs you used.
5. Run `python3 _tools/build_indexes.py` then `python3 _tools/check_links.py > 03_update-knowledge/output/<date>/check.md`.

## Output
Edits in `_shared/`, updated logs, and `03_update-knowledge/output/<YYYY-MM-DD>/check.md`.

## Check
Script: first line of `check.md` is `pass: ...`. On `fail`, fix the listed links and rerun.
