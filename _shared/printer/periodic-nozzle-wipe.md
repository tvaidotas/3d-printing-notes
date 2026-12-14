---
type: printer
title: Periodic nozzle wipe on the P2S (every ~3 mm of height)
summary: Custom printer preset that wipes the nozzle every ~3 mm; how to set up, check after updates, limits
status: verified
applies_to: [bambu-p2s, bambu-studio]
sources:
  - Owner's working preset, tested on the printer 2026-12-14 (Bambu Studio 2.9.0.89)
  - Bambu Studio source (PrintConfig.cpp, Tab.cpp, ParamsPanel.cpp) and official BBL machine profiles, read 2026-12-14
last_reviewed: 2026-12-14
---

# Periodic nozzle wipe on the P2S

## What it does
Every ~3 mm of print height the toolhead lifts above the tallest printed point, goes to the purge chute, wipes the nozzle with Bambu's own wipe command, and comes back. Useful for PETG and other materials that collect blobs on the nozzle during long prints.

Working preset: [`presets/P2S 0.6 su valymu.json`](presets/P2S%200.6%20su%20valymu.json) (0.6 nozzle, verified). A 0.4 version still has to be made (see below).

## How it works
- The wipe code sits **at the end of the printer preset's `Time lapse G-code`** (Printer settings → Machine G-code → Time lapse G-code). That block runs at every layer change, and Bambu Studio itself re-travels to the part and restores Z right after it, so the return is handled safely.
- It is placed **after Bambu's own `M623` / `; SKIPPABLE_END`**. Bambu's camera commands inside `M1002 judge_flag timelapse_record_flag … M623` are skipped when timelapse is off when sending; the wipe below them is not. So **the wipe runs even with timelapse switched off** in the send dialog.
- The condition triggers on height, not layer count, so it works with any layer height (tested in the slicer at 0.20, 0.24 and 0.30 mm: wipes at ~3, 6, 9 … mm).
- Commands used: `G150.3` (go to purge chute) and `G150.1` (wipe nozzle), both taken from Bambu's own P2S profile.

## The hidden setting that breaks it: `farthest_point_timelapse`
The stock P2S profile has `"farthest_point_timelapse": "1"`, which is **not shown anywhere in the settings UI**. With it on (and Timelapse = Instant, the default), Bambu Studio inserts the Time lapse G-code **in the middle of a layer**, at the point farthest from the camera, instead of at the layer change. The wipe snippet deliberately does nothing there (`!timelapse_inline_photo` guard), because wiping mid-layer could ooze a line from the chute straight onto the part. Result: the wipe silently never runs.

Fix: add `"farthest_point_timelapse": "0",` to the user preset JSON file. The only side effect is where timelapse photos are taken, which doesn't matter if timelapse is off. (The alternative, Timelapse = Smooth, also works but forces a prime tower, which wastes filament and time, so don't use it.)

## The snippet (English comments)
Paste at the **very end** of Time lapse G-code, after Bambu's existing code. To change the interval, replace **both** `3`s (e.g. `5` = every 5 mm).

```gcode
; ===== Periodic nozzle wipe: about every 3 mm of height (P2S) =====
; Only in "By layer" mode; disabled in "By object" and "Spiral vase" (collision risk).
{if !spiral_mode && !timelapse_inline_photo && print_sequence == "by layer" && layer_z > 1 && ((layer_z + 0.001) - 3 * int((layer_z + 0.001) / 3)) < layer_height}
M400
G90
G1 Z{max_layer_z + 3.0} F1200 ; lift above the tallest printed point
G150.3 ; go to purge chute (Bambu command from P2S profile)
M400
G150.1 F8000 ; wipe nozzle (Bambu command from P2S profile)
M400
G90
G1 Z{max_layer_z + 3.0} F1200
G1 Y247 F30000 ; return path as in Bambu's timelapse code
G1 Y217 F18000
{endif}
; ===== end of wipe =====
; Bambu Studio restores Z and travels back to the part after this block.
```

## Set up a new preset (e.g. for the 0.4 nozzle)
1. In Bambu Studio select the system printer preset **Bambu Lab P2S 0.4 nozzle**.
2. Printer settings → switch **Advance** on (toggle at the top of the settings panel) → Machine G-code → **Time lapse G-code**. Paste the snippet at the very end.
3. Save as a user preset, e.g. `P2S 0.4 su valymu`.
4. **Close Bambu Studio** (otherwise it may overwrite the file on save).
5. Open `~/Library/Application Support/BambuStudio/user/<account-number>/machine/P2S 0.4 su valymu.json` (Finder: Cmd+Shift+G) and add `"farthest_point_timelapse": "0",` right after the opening `{`. Check that `"inherits"` is `"Bambu Lab P2S 0.4 nozzle"`. Leave the `.info` file next to it alone.
6. Reopen Bambu Studio and verify (next section). Copy the finished JSON into [`presets/`](presets/README.md).

If account sync later restores an old version of the file, repeat step 5.

## Verify before trusting it
Slice a simple 20 mm+ tall test cube with the preset, **File → Export → Export plate sliced file**, and check the G-code (or ask an AI to): `G150.1` should appear near Z = 3, 6, 9 … and nowhere mid-layer. On the printer, the head should visibly go to the chute every ~3 mm.

## After every Bambu Studio update
- Open the preset JSON and confirm `"farthest_point_timelapse": "0"` is still there.
- Your preset contains a **frozen copy of Bambu's timelapse G-code** (dated `2026/08/12` in its header). If Bambu changes their timelapse code, your preset keeps the old copy and won't get their fixes there. Compare the top part of Time lapse G-code in the stock **Bambu Lab P2S** preset with yours; if it changed, copy the new stock block and re-paste the wipe snippet at the end.
- Re-run the verify step above.

## Limits
- **By object** printing and **Spiral vase**: wipe is intentionally off (the head could hit finished objects; vase mode has no layer changes to use).
- Only the first ~1 mm is skipped (`layer_z > 1`), so the first layer is never interrupted.
- Each wipe adds some seconds per 3 mm; on tall prints that adds up.

## Troubleshooting
- **Advance toggle won't switch on:** in Bambu Studio's source, the toggle is disabled when the app is in *Develop mode* (Preferences). Develop mode already shows all settings, so Time lapse G-code should still be visible. Not confirmed on the owner's machine.
- **No wipes in the sliced G-code:** `farthest_point_timelapse` is missing or `1`, the print is By object / Spiral vase, or the snippet was pasted inside Bambu's `M622 … M623` block instead of after `; SKIPPABLE_END`.
