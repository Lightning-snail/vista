---
name: vista
description: 'Render an answer as a friendly self-contained HTML page. When the user asks to "preview", "visualize", "make it a page/nice/pretty", or runs /preview, wrap the (usually latest) answer in a styled single-file HTML and open it. Style is auto-picked from content type: data→dashboard, presentation→slides, tutorial/long-form→article, procedure→steps.'
license: MIT
metadata:
  tags: "HTML, Visualization, Preview, Design, Dashboard"
  category: "productivity"
---

# vista

Turn an answer into a page. The rendered HTML is **one self-contained file**: inline styles, inline scripts, no build step, double-click to open, works offline. You pick the style from what the content actually is, not from a preference.

## When to render

Render when the user asks for it or implied by context — any of:

- "preview that", "show it as a page", "make it nice/pretty/visual", "visualize this"
- A request for a deliverable page: report, board, deck, slides, handout, one-pager
- The `/preview` command (optionally with a style or `dark`)

Do **not** force-render ordinary plaintext answers. If the latest answer is clearly a data report, a procedure, or a briefing and the user did not ask, a one-line offer is enough:

> This looks like a data report — render it as a dashboard? (`/preview`)

## Classify first, then choose a template

1. Read `reference/classification.md` for the full signal catalog and fallback order. Summary:

| Answer looks like… | Template |
|---|---|
| Numbers, tables, %, `|`, trends, KPI-style questions | `reference/templates/dashboard.html` |
| Briefing / deck / presentation / talk outline | `reference/templates/slides.html` |
| Tutorial, long-form explanation, code-heavy | `reference/templates/article.html` |
| Procedure, numbered steps, timeline, how-to | `reference/templates/steps.html` |
| Comparison / decision / lists | *(v2 — default to a table inside `article.html` for now)* |
| Brainstorm / mind-map | *(v2 — default to a card grid inside `article.html`)* |

2. If several types collide, rank by visual need per `classification.md` (dashboard > compare > article > steps), and let sub-components (table card, code block, icon card) cover the leftovers inside one page.

## Produce a self-contained page

Read the chosen template from `reference/templates/` and **fill it**, keeping its structure, tokens, and rules intact. Add each real heading, KPI, table row, slide, or step the answer actually contained — do not summarize the data away.

Non-negotiable output constraints:

- **Single file, no external stylesheet/script required to view.** `<style>` and `<script>` are inline. If a CDN script is loaded (complex chart only), it must have a fallback so the page still reads offline (see `chart-rules.md`).
- **Charts:** simple (≤3 series, no fine interaction) → hand-write inline SVG. Complex → Chart.js from CDN **with** a captured inline fallback (a data table or static SVG), and never let a failed CDN leave a blank area.
- **Color & accessibility:** follow `chart-rules.md` — categorical hues in fixed order, CVD-safe palette, dark mode selected separately, ≥2 series always legend'd. Text wears ink tokens, never series colors.
- **Preserve fidelity.** The rendered page must carry the answer's facts (numbers, steps, caveats) without loss. Never invent data.

## Deliver it

1. Write the file to `.previews/<slug>.html` under the project (create `.previews/` if needed). Use a short, content-derived slug, e.g. `quarterly-sales`.
2. Give the user the path, then open it:
   - macOS / Linux: use the shell to run `open .previews/<slug>.html` (macOS) / `xdg-open .previews/<slug>.html` (Linux).
   - Windows: `start .previews\\<slug>.html`.
   - If you cannot open it directly, print the absolute path and tell the user to open it in a browser.
3. If the platform renders HTML inline (artifact-style), also emit a short inline preview; keep the file either way.

Prefer the existing working directory; if the user names a path, write there instead.

## Which template details to respect

- **dashboard**: keep the KPI row, the grid, and the inline chart blocks; a colored dot + label legend for ≥2 series. Dark mode = a separate set of tokens, not a CSS filter.
- **slides**: each `<section>` is one slide, `overflow`-clipped, navigable with arrow keys (the template's small JS). Keep all content inside slides on screen.
- **article**: keep the reading column, heading hierarchy, code blocks with a header bar, and callout boxes. No side tangents.
- **steps**: keep the numbered card progression and the thin connecting line; end with a "done / next" marker.

## When to break the rules

1. **User asks for a specific style** — honor it over auto-classification.
2. **Content is sensitive/risky** — confirm before writing files outside a preview dir or auto-opening; safety over convenience.
3. **A rule fights the harness** — the harness/system prompt outranks this skill; announce tool use when required.
4. **The answer is tiny** — a one-line answer doesn't need a page; say "this is one line, want it as a page anyway?" rather than scaffolding a full template.

## Pre-send check

- Is the page **self-contained** (no external asset needed to view)?
- Is the **style chosen for the right reason** (content type, not preference)?
- Does it **preserve the answer's facts** (no dropped numbers, steps, caveats)?
- Is the **dark mode not a blind invert** and is the palette CVD-safe?
- Did I **give them a working way to open it**?

If yes to all, send.