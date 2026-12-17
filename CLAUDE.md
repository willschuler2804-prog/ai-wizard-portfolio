# AI Wizard Portfolio

This repo is Will's hands-on path from AI fundamentals to agentic engineering, running December 2026 to August 2027. It is both a learning record and a portfolio, with the projects built along the way collected in one place.

## Layout

- `README.md`: overview and the project table (number, name, status)
- `learning-log.md`: notes on what was learned, under a heading per month and unit (e.g. `## 2026-12 Unit 1`)
- `projects/NN-name/`: one folder per project (`projects/` is created with the first project)
- `tools/`: small helper scripts for the repo, not portfolio projects

## Project conventions

- Each project goes in its own folder at `projects/NN-name/`.
  - `NN` is the two-digit, zero-padded project number, matching its `#` in the root README table.
  - `name` is a short, lowercase, hyphenated name.
  - Example: project 1, "Hello API", goes in `projects/01-hello-api/`.
- Each project has its own `README.md` in its folder.
- Keep a project's code and files inside its folder, not at the repo root.
- When a project is added or its status changes, update the table in the root `README.md`.

## Secrets

Keep API keys in `.env`, which is gitignored. Never commit them or hardcode them in source.
