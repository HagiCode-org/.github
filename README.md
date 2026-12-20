# .github

This repository holds the HagiCode GitHub organization profile, the public introduction visitors see on the HagiCode organization page, which presents HagiCode as an AI workbench for project development. The profile content is in [`profile/`](profile/README.md).

## Layout

- `profile/`: the organization profile. `README.md` is the English version, with one `README.<locale>.md` per language (10 in total).
- `profile/assets/`: images and hero-flow SVGs for the profile; `asset-map.md` records where each asset came from.

## Maintenance

This repository has no build or test scripts. Its only workflow, `.gitea/workflows/sync-main.yml`, keeps GitHub's `main` in step with the NAS (fast-forward only). The profile is edited by hand.

## License

This repository does not include a license file.
