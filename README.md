# .github

This repository holds the HagiCode GitHub organization profile, the public introduction visitors see on the HagiCode organization page, which presents HagiCode as an AI workbench for project development. The profile content is in [`profile/`](profile/README.md).

## Layout

- `profile/`: the organization profile. `README.md` is the English version, with one `README.<locale>.md` per language (10 in total).
- `profile/assets/`: the generated drawing sheets and screenshot details, and the screenshots they are cut from; `asset-map.md` records where each asset came from.
- `scripts/`: `build-sheets.py` generates the profile sheets (SVG) and details (PNG); `sheet_strings.py` holds their per-locale text; `fonts/` holds the lettering font and its license note.
- `PRODUCT.md` and `DESIGN.md`: what the profile says and how it looks.

## Maintenance

The profile text (`profile/README*.md`) is edited by hand. The images are generated:

```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/build-sheets.py                 # all locales, SVG and PNG
.venv/bin/python scripts/build-sheets.py --only svg --locale de-DE
```

CJK lettering needs Noto Sans CJK installed (found with `fc-match`, or set `NOTO_CJK` to the `.ttc` path). The only workflow, `.gitea/workflows/sync-main.yml`, keeps GitHub's `main` in step with the NAS (fast-forward only).

## License

This repository does not include a license file.
