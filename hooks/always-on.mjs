// vista · always-on loader
// Runs on Claude Code SessionStart. If the always-on flag file exists
// (~/.vista-always, or $VISTA_ALWAYS), it injects a short pointer to the
// vista skill rules into the session context so the assistant is primed to
// offer previews — without forcing them on every plaintext answer.
//
// Emits Claude Code SessionStart hook output (stdio), OR --stdio + JSON.

import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { homedir } from "node:os";

const root = process.env.CLAUDE_PLUGIN_ROOT || process.env.PLUGIN_ROOT || process.cwd();

function flagEnabled() {
  if (process.env.VISTA_ALWAYS === "1") return true;
  return existsSync(join(homedir(), ".vista-always"));
}

function skillPath() {
  return join(root, "skills", "vista", "SKILL.md");
}

let content = "";
try {
  content = readFileSync(skillPath(), "utf8");
} catch {
  content = null;
}

if (flagEnabled() && content) {
  process.stdout.write(JSON.stringify({
    hookSpecificOutput: {
      hookEventName: "SessionStart",
      sessionStartHookOutput: {
        additionalContext:
`vista is available. When the previous or current answer is a data report, briefing/deck, tutorial/long-form, or a procedure, or when the user says "preview / visualize / make it a page", render it as a self-contained HTML page (see the vista SKILL below).

${content}`,
      },
    },
  }));
}