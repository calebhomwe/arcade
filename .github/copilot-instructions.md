# Copilot instructions for Caleb's Arcade

Read these first, in order: `AGENTS.md`, `docs/HANDOFF.md`, and for the upgraded offline games `docs/HANDOVER_GPT_2026-12-18.md`.

- Work on a branch and open a pull request; never push to `main` (it deploys GitHub Pages).
- The upgraded games live in `upgraded/`. After editing one, re-run `tools/build_offline_upgraded.py` (arguments in its docstring) so its offline cache updates.
- `upgraded/little-meadow/` is a Godot web export, not source: change `calebhomwe/claires-big-life-adventure` and re-export.
- Test on a 390x844 touch screen in Chromium and WebKit, look at every screenshot, and say in the PR what you did not verify (no real device unless one was used).
- Keep faith content; do not touch NISTAR, Heaven's Grace or the Chef Chloe games; never commit API keys.
