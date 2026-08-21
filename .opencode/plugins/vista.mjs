// vista · OpenCode plugin
// Loads the vista rendering rules when the /vista command runs, so the model
// has the SKILL + classification + templates in context before it renders.
// Written defensively: if the OpenCode plugin API differs in your version,
// this fails quietly and the skill is still invocable as a plain skill.

import { readFileSync, readdirSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..", "..");
const skill = join(root, "skills", "vista", "SKILL.md");
const tree = join(root, "skills", "vista");

function templateList() {
  const dir = join(tree, "reference", "templates");
  try {
    return readdirSync(dir).filter((f) => f.endsWith(".html"));
  } catch {
    return [];
  }
}

function help() {
  try {
    const full = readFileSync(skill, "utf8");
    return `vista: render the latest answer as a self-contained HTML page (auto-picked style).\n\n${full}\n\nTemplates: ${templateList().join(", ")}`;
  } catch {
    return "vista: render the latest answer as a self-contained HTML page. (skill file not found)";
  }
}

// Plugin shape tolerant of both older and current OpenCode plugin exports.
function plugin(api) {
  if (api && typeof api.registerCommand === "function") {
    api.registerCommand("vista", {
      description: "Render the latest answer as HTML (dashboard/slides/article/steps)",
      handler: () => help(),
    });
  }
  return help();
}

export default plugin;