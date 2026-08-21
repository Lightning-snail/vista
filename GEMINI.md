# vista for Google Gemini

The `gemini-extension.json` manifest exposes vista to Gemini-based agents (Gemini Code Assist / studio runtimes that support extensions). Content is identical to the canonical skill — only packaging differs.

## Behavior on Gemini

Vista teaches the model to wrap an answer in a self-contained single-file HTML page and open it. Where the runtime supports it, the extension manifest above registers the name and description so the model can be prompted to render.

## How to load

Wire `gemini-extension.json` into your Gemini extension path per Gemini's current docs. The model reads the same canonical rules from `skills/vista/SKILL.md` and the reference folder under `reference/`.

## Differences to know

- Gemini runtimes may render inline HTML natively, or may not auto-open files. When auto-open is unavailable, the model prints the absolute path to the `.previews/*.html` file and tells the user to open it.
- The always-on flag (`~/.vista-always`) and hooks are Claude-Code-specific; Gemini honors only the extension manifest + skill rules.

Keep behavior in sync by editing `skills/vista/SKILL.md` only.