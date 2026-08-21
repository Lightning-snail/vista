// vista · Pi / OMP native extension
// Gives native runtimes (Pi, OpenCode/OMP) a first-class /preview command that
// loads the skill's rendering rules on demand, and an optional always-on flag
// that injects a short pointer so the assistant offers previews when the
// content type warrants it.
//
// Behavior mirrors hooks/always-on.mjs for hook-based runtimes; this is the
// extension path for runtimes that load TS extensions.

import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { homedir } from "node:os";
import {
  getAgentDir,
  type ExtensionAPI,
  type ExtensionContext,
} from "@earendil-works/pi-coding-agent";
import {
  contextMessages,
  latestMarkerIsActive,
} from "./context-compat";

const EXTENSION_DIR = dirname(fileURLToPath(import.meta.url));
const SKILL_PATH = join(EXTENSION_DIR, "..", "skills", "vista", "SKILL.md");
const STATE_ENTRY_TYPE = "vista-state";
const RULES_MESSAGE_TYPE = "vista-rules";
const DISABLED_MESSAGE_TYPE = "vista-disabled";
const STATUS_KEY = "vista";
const VIEW_PREVIEW = new Set(["preview", "visualize", "make it a page", "render it"]);
const RULES_HEADER =
  "VISTA ACTIVE. Render data/briefing/tutorial/procedure answers as a self-contained HTML page and open it. Ruleset below.";

type VistaState = { enabled: boolean };

function stripFrontmatter(content: string): string {
  return content
    .replace(
      /^---[^\S\r\n]*\r?\n[\s\S]*?\r?\n---[^\S\r\n]*(?:\r?\n|$)/,
      "",
    )
    .trim();
}

function loadRules(): string {
  const content = readFileSync(SKILL_PATH, "utf8");
  const rules = stripFrontmatter(content);
  if (!rules) throw new Error(`vista rules empty: ${SKILL_PATH}`);
  return rules;
}

function getSavedState(ctx: ExtensionContext): boolean | undefined {
  let saved: boolean | undefined;
  for (const entry of ctx.sessionManager.getBranch()) {
    if (entry.type !== "custom" || entry.customType !== STATE_ENTRY_TYPE) continue;
    const data = entry.data as Partial<VistaState> | undefined;
    if (typeof data?.enabled === "boolean") saved = data.enabled;
  }
  return saved;
}

function rulesAreInContext(ctx: ExtensionContext): boolean {
  return latestMarkerIsActive(
    contextMessages(ctx.sessionManager),
    RULES_MESSAGE_TYPE,
    DISABLED_MESSAGE_TYPE,
  );
}

export default function vistaExtension(pi: ExtensionAPI) {
  const rules = loadRules();
  const alwaysOnFlag = join(getAgentDir(), ".vista-always");
  let enabled = false;

  const updateStatus = (ctx: ExtensionContext): void => {
    if (!enabled) {
      ctx.ui.setStatus(STATUS_KEY, undefined);
      return;
    }
    const dot = ctx.ui.theme.fg("success", "●");
    const label = ctx.ui.theme.fg("accent", "VISTA");
    ctx.ui.setStatus(STATUS_KEY, `${dot} ${label}`);
  };

  const syncContext = (ctx: ExtensionContext): void => {
    const injected = rulesAreInContext(ctx);
    if (enabled && !injected) {
      pi.sendMessage(
        { customType: RULES_MESSAGE_TYPE, content: `${RULES_HEADER}\n\n${rules}`, display: false },
        { triggerTurn: false },
      );
      return;
    }
    if (!enabled && injected) {
      pi.sendMessage(
        { customType: DISABLED_MESSAGE_TYPE, content: "VISTA OFF. Return to default output.", display: false },
        { triggerTurn: false },
      );
    }
  };

  const restoreState = (ctx: ExtensionContext): void => {
    const saved = getSavedState(ctx);
    const enabledByDefault =
      pi.getFlag("vista") === true || existsSync(alwaysOnFlag);
    enabled = saved ?? enabledByDefault;
    updateStatus(ctx);
    syncContext(ctx);
  };

  const setEnabled = (next: boolean, ctx: ExtensionContext): void => {
    enabled = next;
    pi.appendEntry(STATE_ENTRY_TYPE, { enabled } satisfies VistaState);
    updateStatus(ctx);
    syncContext(ctx);
    ctx.ui.notify(`vista ${enabled ? "enabled" : "disabled"}`, "info");
  };

  pi.registerFlag("vista", {
    description: "Start with vista rendering available",
    type: "boolean",
    default: false,
  });

  pi.registerCommand("preview", {
    description: "Render the latest answer as a self-contained HTML preview",
    handler: async (args, ctx) => {
      const style = args.trim().toLowerCase();

      if (style === "off" || style === "stop") {
        setEnabled(false, ctx);
        return;
      }

      setEnabled(true, ctx);
      if (style && style !== "on" && !VIEW_PREVIEW.has(style)) {
        ctx.ui.notify(
          `Hint: style "${style}" ignored unless it matches a template (dashboard|slides|article|steps).`,
          "info",
        );
      }
    },
  });

  pi.on("input", async (event, ctx) => {
    const input = event.text.trim().toLowerCase();
    if (input === "/skill:vista" || VIEW_PREVIEW.has(input)) {
      setEnabled(true, ctx);
      return { action: "handled" };
    }
    return { action: "continue" };
  });

  pi.on("session_start", async (_e, ctx) => restoreState(ctx));
  pi.on("session_tree", async (_e, ctx) => restoreState(ctx));
  pi.on("session_compact", async (_e, ctx) => syncContext(ctx));
}