# check-my-prompt

A public Agent Skill that rewrites a rough prompt into a better one. One skill in
`skills/check-my-prompt/`, a Claude-style plugin manifest in `.claude-plugin/`, upload zips
in `downloads/`, and a one-page site in `docs/` served by GitHub Pages.

- Build: `python3 build.py` (checks the skill, writes `references/build-info.md` and the
  zips). Test: `python3 -m unittest discover -s tests`. Both use the standard library only.
- The version lives in `.claude-plugin/plugin.json`. After changing it or the skill, run the
  build and commit what it writes: the tests fail when the stamp or a zip is stale.
- Do not reword `SKILL.md` on taste. Its text was measured; `EVIDENCE.md` says how. A change
  needs a before-and-after test on at least two model families.
- Only Markdown ships inside the skill folder. No scripts, links or data files.
- `README.md` and `docs/index.html` claim only what `EVIDENCE.md` supports, and say which
  assistants were actually tested.
- The idea came from the AGPL project `linshenkx/prompt-optimizer`. Do not copy code or
  prompt text from it.
- Web work in `docs/` follows the shared modern-web-guidance skill; results are logged in
  `docs/modern-web-guidance-results.md`.
