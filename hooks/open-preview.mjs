// vista · open-preview
// Runs on Claude Code Stop. If the assistant wrote a .previews/*.html file
// in this working directory within the last 90s, open it in the default
// browser. A model writing a preview file is the signal; nothing else is
// auto-opened. Ignores HTML written elsewhere (e.g. scratch files).
//
// Matches vista's delivery model: write a self-contained .html, then open it.

import { readdirSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { spawn } from "node:child_process";

const cwd = process.cwd();
const MAX_AGE_MS = 90_000;

function recentPreviews() {
  const dir = join(cwd, ".previews");
  try {
    return readdirSync(dir)
      .filter((f) => f.endsWith(".html"))
      .map((f) => join(dir, f))
      .filter((p) => {
        try {
          return Date.now() - statSync(p).mtimeMs < MAX_AGE_MS;
        } catch {
          return false;
        }
      })
      .sort(
        (a, b) => statSync(b).mtimeMs - statSync(a).mtimeMs,
      );
  } catch {
    return [];
  }
}

function opener() {
  const { platform } = process;
  if (platform === "darwin") return ["open"];
  if (platform === "win32") return ["cmd", "/c", "start", ""];
  return ["xdg-open"];
}

const latest = recentPreviews()[0];
if (latest) {
  const [cmd, ...args] = opener();
  const child = spawn(cmd, [...args, latest], {
    detached: true,
    stdio: "ignore",
  });
  child.unref();
}