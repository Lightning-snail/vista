# Chart rules (single source for every rendered chart)

Distilled from the dataviz method. When you draw any chart in any template, follow these. Order matters — decide **form**, then **color**, then validate.

## 0. The job picks the form

What is the data doing?

- **Magnitude / compare categories** → bar
- **Change over time** → line / area
- **Share of a whole** → small bar (never a rainbow pie)
- **One headline number** → KPI/stat tile (a chart is optional; a hero number often is the answer)
- **Polarity (up vs down / good vs bad)** → diverging bar around a zero baseline
- **247 / distribution** → nothing; a sorted bar

If a number is the whole story, **a stat tile beats a chart.**

## 1. Color follows the job

| Job | Rule |
|---|---|
| Categorical (identity) | Assign the 8 fixed hues **in order, never cycled/generated**. Slot order is the CVD-safety mechanism. |
| Sequential (magnitude) | One hue, light→dark (use the blue ramp). |
| Diverging (polarity) | Two poles (blue ↔ red) + neutral gray midpoint. Never a hue at the midpoint. |
| Status (state) | Fixed status colors, **always with an icon + label, never color alone**. Never reused for "series 4". |

**The 8 categorical hues.** Use CSS custom properties; light & dark are separate, selected values (dark steps are picked for the dark surface, **not** a filter/invert):

```css
light: #2a78d6 #eb6834 #1baf7a #eda100 #e87ba4 #008300 #4a3aa7 #e34948
dark:  #3987e5 #d95926 #199e70 #c98500 #d55181 #008300 #9085e9 #e66767
```

- **Series cap: 3 for unannotated charts.** Past 3 series, fold to "Other" or facet. Slots 4+ put yellow beside orange and fail the CVD all-pairs floor.
- ≤2 series: text or direct labels okay. **≥2 series: always a legend** (colored dot + label); ≤4 series also direct-label.
- Text wears **ink tokens**, never a series color. Values, labels, legends stay in primary/secondary/muted ink; a colored mark beside them carries identity.

## 2. Surfaces & ink (light / dark)

| | light | dark |
|---|---|---|
| page plane | `#f9f9f7` | `#0d0d0d` |
| chart surface | `#fcfcfb` | `#1a1a19` |
| primary ink | `#0b0b0b` | `#ffffff` |
| secondary ink | `#52514e` | `#c3c2b7` |
| muted / axis | `#898781` | `#898781` |
| gridline | `#e1e0d9` | `#2c2c2a` |
| baseline | `#c3c2b7` | `#383835` |
| delta good text | `#006300` | `#0ca30c` |

Typeface everywhere: `system-ui, -apple-system, "Segoe UI", sans-serif`. No display/serif face. Use `font-variant-numeric: tabular-nums` on columns that must align (tables, ticks).

## 3. Marks

- Thin marks: bar ~4px rounded ends anchored to the baseline; 2px lines; markers ≥8px.
- 2px surface gap between stacked segments and adjacent bars.
- Recessive grid/axes: muted hairlines, no box, no chartjunk.

## 4. Non-negotiables

- **Never a dual axis** (two y-scales, one plot). Two measures → two charts, small multiples, or index to a common base.
- **No rainbow; no hue at the diverging midpoint.**
- **Color follows the entity, never its rank.** A filter changing the series count must not repaint survivors.
- **Dark mode is selected**, with its own tokens — validated on the dark surface — **not `filter: invert()`**.
- Hover/tooltip: crosshair+tooltip on line/area, per-mark tooltip on bar/dot. (A bare stat tile needs none.)

## 5. Chart.js (complex charts only)

Simple (≤3 series, no fine interaction) → **hand-write inline SVG**. Complex (multi-axis, many series, fine tooltips) → Chart.js from CDN, **with** a captured fallback so a failed/offline load still reads:

```html
<canvas id="sales" width="600" height="300" aria-label="Quarterly sales: Q1 120, Q2 150, Q3 90">
  <!-- fallback: a real table or static SVG of the same data -->
</canvas>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
  // chart with data; nothing on screen if load fails — the canvas's
  // aria-label/fallback table is what an offline reader sees.
</script>
```

Keep chart config as flat JSON (`data`/`options`) — that is what is easiest to get right.

## 6. Sequence

Form → color → mark specs → interaction → accessibility (legend + table view + dark selected). Then **render it and look** — check collisions, overflow, dark mode before shipping.