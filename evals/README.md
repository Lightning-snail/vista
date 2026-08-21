# Evals

A small, deterministic behaviour gate for vista: does a rendered page honor the skill (right style, faithful data, self-contained, safe)? Energizing with a live model is out of scope of the repo's CI; the **validate command gates on structure** so a bad case never reaches a human judge.

## Layout

- `cases.jsonl` — one case per line: `expectedStyle` is a coarse contract (dashboard/slides/article/steps, or `skip` for answers that shouldn't render). `criteria` are the human-judge checks.
- `rubric.md` — the scoring dimensions and release gate.
- `runners.example.json` — a template for wiring a live model runner (provider, model, trials, key env).

## Commands

```bash
# Structural validation (CI-safe, no network): parses cases + rubric,
# checks expectedStyle values are known, flags malformed lines.
python3 scripts/run_evals.py validate

# After wiring runners.example.json into runners.json, run the rubric live:
python3 scripts/run_evals.py run
```

## Adding a case

Add one line to `cases.jsonl`. Use `risk`, a clear `expectedStyle`, and concrete `criteria`. Prefer cases that catch regressions (fidelity, style-ignore, non-self-contained, destructive). Keep `id` unique and stable — it feeds versioned comparisons.

## Runners

`runners.example.json` shows the expected shape (runtime, model, trials, an env var for the API key). Copy it to `runners.json` and fill in before `run`. Never check `runners.json` in.