# Contributing

Thanks for improving vista. Keep the repo's shape: a **single source of truth** plus thin per-platform adapters.

## Ground rules

- **One source of truth.** Behavior lives in `skills/vista/SKILL.md` + `reference/`. Do not fork the rules into each platform — adapt packaging, not content. Keep the `.cursor` mirror byte-identical to the canonical skill (CI checks it).
- **Templates stay self-contained.** An edited `.html` template must still open by double-click, offline, with no external file or network dependency.
- **Color stays validated.** Any change to chart palettes must keep the categorical colors CVD-safe (ΔE ≥ 8) and the dark mode separately selected, not an auto-invert.
- **No unrelated edits.** Keep each PR scoped; avoid touching manifests you are not changing.

## Development loop

1. Change the rule or template.
2. Run the focused check:
   ```bash
   python3 scripts/check_html.py skills/vista/reference/templates/<name>.html
   python3 -m unittest discover -s tests -v
   ```
3. For material behavior changes, render a sample in a browser and eyeball it (light + dark, mobile grid, no overflow).
4. Update `README.md` / `INSTALL.md` if the change affects behavior or install.
5. If you changed `SKILL.md`, update `.cursor/skills/vista/SKILL.md` in the same PR (or let the sync workflow do it and verify).

## Evaluating changes

Behavior changes should come with eval evidence. See `evals/README.md`, `evals/rubric.md`, and `evals/cases.jsonl`. Run `python3 scripts/run_evals.py validate` and report runtime, model, cases, trials, and the rubric result.

## Releases

Bump the version in every manifest that carries one (`package.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, etc.) and keep them aligned.

## License

By contributing you agree your contributions are MIT-licensed.