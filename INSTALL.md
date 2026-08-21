# Installing vista

Pick the path for the runtime you use. Content is identical everywhere; only the packaging differs. **The fastest path in Claude Code is the copy/paste install in `README.md`** — let the assistant fetch and set up the repo itself.

## Claude Code

### Plugin marketplace (recommended)

```bash
claude plugin marketplace add Lightning-snail/vista
claude plugin install vista@vista
```

Restart Claude Code, then invoke the skill (it loads rules when you ask it to render, or when you run `/preview`).

### Manual (copy the skill into this project)

```bash
mkdir -p .claude/skills
cp -R skills/vista .claude/skills/vista
```

Or, to make it available in every project you open:

```bash
mkdir -p ~/.claude/skills
cp -R skills/vista ~/.claude/skills/vista
```

### Always-on delivery (optional)

The `hooks/` folder configures a `Stop` hook that opens rendered `.html` files in your default browser automatically. Install by pointing Claude Code at the `hooks/hooks.json` (see `hooks/README` notes) or enabling the always-on flag:

```bash
touch ~/.vista-always     # optional: keep render rules loaded every session
```

## Cursor

Copy the skill mirror:

```bash
mkdir -p .cursor/skills
cp -R .cursor/skills/vista .cursor/skills/vista
```

## OpenAI Codex

Add the marketplace + plugin via `codex`:

```bash
codex plugin marketplace add Lightning-snail/vista
codex plugins install vista@vista
```

## Pi / OMP (coding-agents)

Add the package as a dependency, then:

```bash
# Pi
pi pkg add vista

# OpenCode / OMP
opencode plugin add ./vendor/vista
```

## Qwen, Kimi, Gemini, OpenCode, Antigravity

See the corresponding manifest in the repo root (`vista-extension.json`, `kimi.plugin.json`, `gemini-extension.json` + `GEMINI.md`, `opencode.json`, `plugin.json`). Wire the manifest into the tool's extension path per that tool's docs.

## Verifying the install

```bash
python3 -m unittest discover -s tests -v
python3 scripts/check_html.py skills/vista/reference/templates/*.html
```

Then in your assistant: ask for a data answer and say "preview that" — vista should produce a dashboard-style HTML page and open it.