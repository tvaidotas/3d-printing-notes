# 3D Printing Notes

A personal, AI-readable knowledge base for printing on a **Bambu Lab P2S** (0.4 / 0.6 mm nozzles, mainly PLA and PETG).

**AI agents: start at [`AGENTS.md`](AGENTS.md).**

## How I use it
1. **Ask a question**: point an AI at this repo and ask.
2. **Check a print**: tell the AI "check a print: <model>, <filament>, <nozzle>". It follows [`01_check-print/`](01_check-print/CONTEXT.md) and gives settings, risks and a checklist.
3. **Log the result**: after printing, "log the result of <run>" ([`02_log-result/`](02_log-result/CONTEXT.md)).
4. **Learn**: now and then, "update knowledge from new logs" ([`03_update-knowledge/`](03_update-knowledge/CONTEXT.md)).

## Layout
| Path | What |
|---|---|
| `_shared/` | The knowledge: printer, filaments, print types, troubleshooting, checklists |
| `01_check-print/`, `02_log-result/`, `03_update-knowledge/` | One folder per step of a print; results under `output/` |
| `_templates/` | Copy these to add a filament, problem, print type, or run |
| `_tools/` | Scripts: rebuild catalogs, check links |

## Using an AI without repo access (ChatGPT, phone, etc.)
Paste this, plus the files it asks for:

> You are advising on a 3D print on a Bambu Lab P2S. Follow the rules in `_shared/advice-rules.md` (pasted below). The print: model `<name/link/photo>`, filament `<brand + type>`, nozzle `<0.4/0.6>`, goal `<strength/looks/speed>`. Answer in the format from `_templates/print-check.md`.
