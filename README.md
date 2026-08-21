<p align="center">
  <img src="./logo.png" alt="vista" width="140" />
</p>
<p align="center">
  <strong align="center">The AI answer, turned into a page.</strong>
</p>
<p align="center">
  <strong>Render any answer as a friendly, self-contained HTML preview — styled by what the content actually is.</strong>
</p>

<p align="center">
  <strong title="English" aria-label="English">🇬🇧</strong>
  ·
  <a href=".github/readme/README.zh-CN.md" title="简体中文" aria-label="简体中文">🇨🇳</a>
</p>

## Install

Copy/paste into your CLI prompt:

```text
Install the vista skill/plugin from https://github.com/Lightning-snail/vista, refer to the repo's AGENTS.md for instructions.
```

Or check `INSTALL.md` for per-platform paths.

## What it does

After the assistant answers, `vista` wraps the answer in a **self-contained single-file HTML page** and opens it in your browser — offline-openable, no build step, no dependencies. It picks the visual style from the *content type* of the answer:

| Content type | Style | Template |
|---|---|---|
| Data / stats / summaries | **Dashboard** — KPI cards, inline-SVG charts, insight grid | `dashboard.html` |
| Presentation / briefing | **Slides** — paged, arrow-key navigable | `slides.html` |
| Tutorial / long-form / code-heavy | **Article** — typeset prose + code blocks | `article.html` |
| Procedure / steps / timeline | **Steps** — numbered step cards + progress | `steps.html` |
| Compare / decide / lists | Compare & decision views *(v2)* | — |
| Brainstorm / mind-map | Canvas & bubble views *(v2)* | — |

## How to trigger

Explicitly — say "preview that", "make it a nice page", "visualize this", or run:

```text
/preview            # render the latest answer, auto-picked style
/preview dashboard  # force a style
/preview dark       # render with dark mode preferred
```

For clearly data-like answers, `vista` offers a one-line hint instead of forcing anything.

## Constraints the rendered page honors

- **Single file, self-contained.** Inline `<style>` / `<script>`; no external stylesheet required to view.
- **Offline-openable.** Simple charts are hand-written inline SVG. Chart.js via CDN is used only for complex charts, with a graceful fallback to an SVG/table render when offline.
- **Accessible & color-safe.** Categorical colors come from a validated (CVD-safe) palette; ≥2 series always get a legend; dark mode is selected separately, not a blind invert.

## Tune it

Fork, edit the canonical rules in `skills/vista/SKILL.md` and the templates in `skills/vista/reference/templates/`, then swap your copy in:

```bash
claude plugin uninstall vista
claude plugin marketplace remove vista
claude plugin marketplace add Lightning-snail/vista
claude plugin install vista@vista
```

Keep the same skill name so the rules stay referenced.

## Structure

| Path | Purpose |
|---|---|
| `skills/vista/SKILL.md` | **Canonical behavior** — the single source of truth |
| `skills/vista/reference/classification.md` | Content-type → template mapping, signals, fallback order |
| `skills/vista/reference/chart-rules.md` | Chart design rules (color, form, CVD, dark mode) |
| `skills/vista/reference/design-system.css` | Shared design tokens (light/dark, grid, type) |
| `skills/vista/reference/templates/*.html` | Fill-in-the-blanks self-contained templates |
| `hooks/`, `extensions/` | Always-on + native extensions per runtime |
| `evals/`, `tests/`, `scripts/`, `.github/workflows/` | Evaluation, checks, CI |

## License

MIT.

Star ⭐ if scrolling plain walls of text is your least favourite hobby.