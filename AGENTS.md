# Agent guide

This file is the map for agents working with [vista](https://github.com/Lightning-snail/vista). Read it after locating or installing the repository. It explains where the canonical behavior, platform adapters, documentation, and verification commands live. It does not replace the skill rules in `skills/vista/SKILL.md`.

## Start here

1. Read `README.md` for the purpose and user-facing behavior.
2. Read `INSTALL.md` for installation paths and platform-specific setup.
3. Read `skills/vista/SKILL.md` for the canonical skill behavior.
4. Read `CONTRIBUTING.md` and any PR template before proposing changes.
5. Inspect the entry point for the target runtime, then run the smallest relevant checks.

## Repository map

| Area | Location | Purpose |
| --- | --- | --- |
| Canonical skill | `skills/vista/SKILL.md` | Source of truth for trigger, classification, and rendering rules |
| Classification | `skills/vista/reference/classification.md` | Content-type → template mapping, detection signals, fallback order |
| Chart rules | `skills/vista/reference/chart-rules.md` | Chart design rules (color/form/CVD/dark) distilled from the dataviz method |
| Design system | `skills/vista/reference/design-system.css` | Shared design tokens inlined into every template |
| Templates | `skills/vista/reference/templates/*.html` | Self-contained skeletons the model fills (dashboard/slides/article/steps) |
| Skill mirror | `.cursor/skills/vista/SKILL.md` | Cursor-compatible copy; keep synchronized with the canonical skill (CI checks it) |
| Claude / Codex metadata | `.claude-plugin/`, `.codex-plugin/`, `.agents/plugins/` | Plugin manifests and marketplace metadata |
| Shared hooks | `hooks/hooks.json`, `hooks/always-on.*` | Hook declarations and cross-platform always-on behavior |
| Pi / OMP | `package.json`, `extensions/vista.ts` | Native extensions and runtime behavior |
| OpenCode | `opencode.json`, `.opencode/` | OpenCode plugin + command entry point |
| Other runtimes | `vista-extension.json`, `kimi.plugin.json`, `gemini-extension.json`, `plugin.json` | Qwen, Kimi, Gemini, Antigravity metadata |
| Documentation | `README.md`, `INSTALL.md` | User-facing overview and installation |
| Verification | `tests/`, `scripts/` | Unit tests, HTML self-containment checks, evaluation tooling |
| CI | `.github/workflows/` | Per-platform load checks + skill-sync + HTML checks |

## Runtime entry points

| Runtime | Read first |
| --- | --- |
| Claude Code | `.claude-plugin/plugin.json`, `hooks/hooks.json`, `hooks/always-on.mjs` |
| Codex | `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`, `hooks/hooks.json` |
| Pi / OMP | `package.json`, `extensions/vista.ts` |
| OpenCode | `opencode.json`, `.opencode/plugins/vista.mjs`, `.opencode/command/vista.md` |
| Qwen / Kimi / Gemini / Antigravity | The corresponding manifest |

## Source-of-truth rules

- Change `skills/vista/SKILL.md` and `reference/` first when changing behavior; then synchronize the `.cursor` mirror.
- A change to a template starts in `reference/templates/<name>.html` and must stay **self-contained** (no external asset required to view).
- Treat manifests and hook declarations as runtime contracts. Keep shared metadata (including versions) aligned across manifest files.
- Keep installation and behavior claims in `README.md` / `INSTALL.md` accurate.
- Do not edit generated dependencies, local caches, or unrelated user files.

## Verification

Run only checks relevant to the change, and report exact commands and results:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/check_html.py skills/vista/reference/templates/*.html
python3 scripts/run_evals.py validate
claude plugin validate .
```

For material behavior changes, also render a sample HTML and eyeball it in a browser (dark mode, grids, no overflow). Check the diff for unrelated files and run `git diff --check` before submitting.