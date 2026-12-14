# CONTEXT.md: what this workspace is and how it flows

## Purpose
Help the owner get good prints on a Bambu Lab P2S by giving an AI grounded, owner-specific knowledge to (a) answer questions and (b) check a print before it starts.

## Form
- **Knowledge bundle** in `_shared/`: stable reference (factory). Grows through stage 03 only.
- **Pipeline**, one run per print, run id `YYYY-MM-DD-short-name`:

| Stage | Job | Output | Check |
|---|---|---|---|
| `01_check-print/` | Request → settings, risks, checklist | `01_check-print/output/<run>/check.md` | Owner approves before printing |
| `02_log-result/` | What actually happened | `02_log-result/output/<run>/log.md` | Status line filled (`success / partial / failed`) |
| `03_update-knowledge/` | Lessons → edits in `_shared/` | edits + `03_update-knowledge/output/<date>/check.md` | `_tools/check_links.py` passes |

Questions don't use the pipeline: answer from `_shared/` following `_shared/advice-rules.md`.

## Trust order
`02_log-result/output/` (owner's real results) > `_shared/` files with `status: verified` > `status: draft` > `status: stub` / general knowledge.

## Status on disk
- Knowledge files: frontmatter `status: stub | draft | verified`.
- Runs: a run with `check.md` but no `log.md` is printed-but-not-logged (or not printed yet). A `log.md` with `fed_back: false` is waiting for stage 03.

## Build state
| Step | Content | State |
|---|---|---|
| 1 | Structure, templates, contracts | done |
| 2 | Core knowledge: printer, nozzles, PLA/PETG, other filaments, print types | partial (from owner conversations; PLA, calibration still stubs) |
| 3 | Troubleshooting | planned |
| 4 | Checklists | planned |

## Deliberate exceptions
- `README.md` stays at root beside `AGENTS.md` because GitHub shows it on the repo page. It is for people; agents route via `AGENTS.md`.
