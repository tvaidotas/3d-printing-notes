# _tools: scripts

| Script | Does | Run when |
|---|---|---|
| `build_indexes.py` | Rebuilds catalog tables in `_shared/*/README.md` from frontmatter (`status`, `summary`, `symptoms`) | After adding/renaming a `_shared/` file |
| `check_links.py` | Checks relative links and backticked repo paths; first line `pass:`/`fail:` | Before every commit; stage 03 check |

Python 3, standard library only.
