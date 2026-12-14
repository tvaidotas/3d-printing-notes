# filaments/

One file per **material type** (not per brand). Brand-specific notes go in the `## Brand notes` section of that file.

| File | Contents |
|---|---|
| `_TEMPLATE.md` | Copy this to add a material |
| `my-inventory.md` | The spools the owner actually has (brand, colour, type, notes) |
| `pla.md`, `petg.md` | Main materials, detailed |
| `<other>.md` | Starter sheets (TPU, ABS/ASA, PA, CF blends, ...) added in step 2 |

## Adding a filament

1. Copy `_TEMPLATE.md` to `<material>.md` using lowercase and hyphens: `pla-silk.md`, `petg-cf.md`, `tpu-95a.md`.
2. Fill in at least the frontmatter and `## Settings`. Leave unknown fields as `TBD`.
3. Add the spool to `my-inventory.md`.
4. Keep `status: draft` until you've printed with it; then change to `verified`.
