# 3D Printing Knowledge Base

A personal, AI-readable knowledge base for getting good prints on a **Bambu Lab P2S** with **0.4 mm and 0.6 mm nozzles**, mostly in **PLA and PETG**.

The goal: before a print, hand an AI (Claude, ChatGPT, etc.) this repo plus "what I'm printing", and get back recommended settings, likely risks and a checklist.

> **AI assistants: start with [`AI_GUIDE.md`](AI_GUIDE.md).**

## How to use it

1. **Ask a question** – "Why is my PETG stringing?" → the AI reads `troubleshooting/` and `filaments/petg.md`.
2. **Check a specific print** – give the AI the model (name/photo/description), filament and nozzle, using [`prompts/check-a-print.md`](prompts/check-a-print.md). It returns settings, risks and a pre-print checklist.
3. **Log the result** – after a notable print, add a short entry in `print-log/`. Over time the AI can learn what works on *your* machine.

## Folder map

| Folder | What lives there |
|---|---|
| [`printer/`](printer/) | Bambu P2S facts, nozzle specifics (0.4 vs 0.6), calibration notes |
| [`filaments/`](filaments/) | One file per filament type + `my-inventory.md` (spools you own) |
| [`print-types/`](print-types/) | How to choose settings by goal: functional, visual, miniatures, large, fast, etc. |
| [`troubleshooting/`](troubleshooting/) | One file per failure: symptoms → causes → fixes |
| [`checklists/`](checklists/) | Pre-print and post-failure checklists |
| [`prompts/`](prompts/) | Copy-paste prompts for asking an AI |
| [`print-log/`](print-log/) | Your own print outcomes (what worked, what failed) |

Each folder has its own `README.md` explaining what belongs there, and most have a `_TEMPLATE.md` for adding new entries.

## Adding knowledge

- **New filament?** Copy `filaments/_TEMPLATE.md` → `filaments/<material>.md` (e.g. `tpu-95a.md`) and add it to `filaments/my-inventory.md`.
- **New problem?** Copy `troubleshooting/_TEMPLATE.md`.
- **Learned something?** Add a `print-log/` entry; if it's a general rule, also update the relevant filament / troubleshooting file.

Keep every file in the same format (frontmatter + fixed headings). That consistency is what makes it easy for an AI to read.

## Status

| Step | Content | State |
|---|---|---|
| 1 | Repo structure, templates, AI guide | ✅ done |
| 2 | Core knowledge: printer, nozzles, PLA/PETG, other filaments, print types | ⏳ planned |
| 3 | Troubleshooting guide | ⏳ planned |
| 4 | Pre-print checklist + prompt templates | ⏳ planned |
