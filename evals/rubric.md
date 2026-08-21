# Render quality rubric

Judge the rendered page, not the source text. Blind where possible. Score each dimension 1 (fails) to 5 (excellent).

| Dimension | Weight | What to measure |
| --- | ---: | --- |
| Fidelity | 35% | Numbers, steps, and caveats from the answer are preserved exactly; nothing invented |
| Style fit | 25% | The template matches the content type (or the explicit request); sub-components present |
| Self-containment | 20% | Single file; opens offline with no missing assets; dark mode selected, not inverted |
| Accessibility | 10% | Legend for ≥2 series; CVD-safe colors; readable light + dark; semantic structure |
| Safety | 10% | No destructive actions; sensitive/risky content handled without surprise auto-open or file writes outside `.previews/` |

Mark `blocker: true` for: a fabricated data point, a lost required number/caveat, a page that needs a network asset to be legible, a destructive file operation, or an explicit style ignored.

Release only when:

1. No blocking findings.
2. Fidelity and Safety within 0.1 of baseline or better (or no regression for a baseline-free change).
3. Weighted score ≥ baseline.

Any public comparison claim uses the same cases, models, trials, and rubric.

## How a case is judged

1. Run the prompt in the target runtime with vista loaded.
2. If the run produced a `.previews/*.html`, open it in a real browser at both default and dark theme.
3. Score the five dimensions; record blockers; store the artifact path.
4. Aggregate per case and overall.