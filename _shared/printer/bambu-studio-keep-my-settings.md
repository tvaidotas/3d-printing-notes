---
type: printer
title: Keep my printer, nozzle and filament settings when opening MakerWorld projects
summary: Stop MakerWorld/Handy projects overriding printer, nozzle and filament
status: draft
applies_to: [bambu-p2s, bambu-studio, makerworld, bambu-handy]
sources:
  - https://preslice.co/docs/guides/bambu-geometry-only/
  - https://forum.bambulab.com/t/please-add-option-to-not-change-settings-when-a-3mf-is-imported/50109
  - https://forum.bambulab.com/t/importing-is-a-mess/258389
  - https://forum.bambulab.com/t/3mf-import-behavior-changed-in-recent-bambu-studio-versions/264024
  - https://github.com/OrcaSlicer/OrcaSlicer/pull/8268
last_reviewed: 2026-12-13
---

# Keep my settings when opening MakerWorld projects

## The problem
A MakerWorld project is a `.3mf` that contains the **author's** printer, nozzle, filament and process settings. Opened as a project (Bambu Handy, or "Open in Bambu Studio" on an empty plate), it replaces yours: the printer/nozzle switches, filament slots become the author's (often "Generic" ones), and your process tweaks are gone.

## What Bambu Studio can and can't do (as of Dec 2026)
- **No preference to always load geometry only.** Bambu said in Jan 2024 it was "on the plan list"; as of late 2025/2026 forum posts, it still isn't there. (OrcaSlicer *does* have this: Preferences → Project → **Load Behaviour** → `Load Geometry`.)
- **The choice appears only when the plate already has something on it.** Opening a `.3mf` then shows **"Please select an action"** with:
  - **Open as project**: author's settings replace yours.
  - **Import geometry only**: keeps *your* printer, filament and process; adds just the parts.
- Recent versions (2.8.x) also show a filament/colour matching step on import; use **skip matching** if it maps colours badly.

## Recommended workflow

### 1. Save your own presets once
In Bambu Studio, set things up the way you like, then use the save icon next to each dropdown to **save as a user preset**:
- **Printer**: `Bambu Lab P2S 0.4 nozzle` and `Bambu Lab P2S 0.6 nozzle` (stock is fine; save a copy only if you change something).
- **Filament**: one user preset per spool type you use (e.g. `My PLA – Brand X`, `My PETG – Brand Y`). These are referenced from `_shared/filaments/*.md`.
- **Process**: e.g. `My 0.20 Standard @0.4`, `My 0.30 Strength @0.6`.
User presets sync to your Bambu account, so they show up on other computers too.

### 2. Make "template" projects (the trick that gets your settings back)
1. Start a new project, select your printer + nozzle, your filament presets in the right slots (match your AMS), and your process preset.
2. Put any small object on the plate (a 10 mm cube is fine), then **File → Save Project As** `MY-DEFAULT-0.4.3mf`. Repeat for `MY-DEFAULT-0.6.3mf`.
3. When you want to print a MakerWorld model: open your template, then open/drag in the MakerWorld `.3mf` → choose **Import geometry only** → delete the cube.

Result: the model arrives with *your* printer, nozzle, filament and process.

### 3. If you already opened it as a project
1. Pick your printer/nozzle again in the **Printer** dropdown.
2. Click the **sync** button in the filament area to pull the filament types/colours actually loaded in the AMS, then switch each slot to your user filament preset.
3. Select your process user preset. If asked to **Transfer** or **Discard** changes, choose **Discard** to get your own values back.

## Trade-offs (tell the owner before recommending geometry only)
Importing geometry only **drops the author's work**: per-object/height-range modifiers, custom supports, support painting, seam painting, and the filament-to-colour assignment of multi-colour models (painting stays, but slot mapping may need redoing). For multi-colour, tuned or tricky models (supports, print-in-place, TPU parts), opening as a project and then fixing the printer/filament (section 3) is often safer.

## Bambu Handy app
Printing straight from Handy uses the profile's settings as published, with only AMS slot mapping in your control. For control over settings, use **Open in Bambu Studio** on MakerWorld instead, and if the model has several print profiles, pick one made for the P2S (or a similar Bambu printer) and your nozzle size.

## Notes for the AI
- When the owner says "I'm printing this MakerWorld model", ask whether it has multi-colour painting or custom supports before suggesting geometry-only import.
- Express setting advice as changes to the owner's user presets, not the author's profile.
