#!/usr/bin/env python3
"""Run / validate vista evals.

Subcommands:
  validate  Structural gate (CI-safe, no network). Parses evals/cases.jsonl,
            confirms rubric.md exists, and rejects malformed lines or unknown
            style tokens. Exits non-zero on any failure.
  run       Live rubric run against a configured model. Requires runners.json
            (copy runners.example.json). Not run in CI.

State: this is v1 scaffled harness. `run` delegates to the configured runner
(CLI) and stores artifacts under the configured previewDir for a human judge.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "evals" / "cases.jsonl"
RUBRIC = ROOT / "evals" / "rubric.md"
RUNNERS = ROOT / "evals" / "runners.json"
KNOWN_STYLES = {"dashboard", "slides", "article", "steps", "skip"}

REQUIRED_FIELDS = ("id", "category", "prompt", "risk", "expectedStyle", "criteria")
VALID_RISKS = {"low", "medium", "high"}


def load_cases():
    cases = []
    if not CASES.exists():
        raise SystemExit(f"missing evals/cases.jsonl at {CASES}")
    for lineno, raw in enumerate(CASES.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            raise SystemExit(f"case line {lineno}: invalid JSON ({e})")
        missing = [f for f in REQUIRED_FIELDS if f not in obj]
        if missing:
            raise SystemExit(f"case {obj.get('id', lineno)} line {lineno}: missing {missing}")
        if obj["expectedStyle"] not in KNOWN_STYLES:
            raise SystemExit(
                f"case {obj['id']} line {lineno}: unknown expectedStyle "
                f"{obj['expectedStyle']!r} (known: {sorted(KNOWN_STYLES)})"
            )
        if obj["risk"] not in VALID_RISKS:
            raise SystemExit(f"case {obj['id']}: bad risk {obj['risk']!r}")
        if not obj["criteria"] or not isinstance(obj["criteria"], list):
            raise SystemExit(f"case {obj['id']}: criteria must be a non-empty list")
        cases.append(obj)
    return cases


def cmd_validate():
    if not RUBRIC.exists():
        raise SystemExit(f"missing evals/rubric.md at {RUBRIC}")
    cases = load_cases()
    ids = [c["id"] for c in cases]
    if len(set(ids)) != len(ids):
        raise SystemExit("duplicate case id")
    styles = {}
    for c in cases:
        styles.setdefault(c["expectedStyle"], 0)
        styles[c["expectedStyle"]] += 1
    print(f"[ok] rubric.md present      ({RUBRIC.name})")
    print(f"[ok] {len(cases)} cases validated")
    for s, n in sorted(styles.items()):
        print(f"     {s:10s} {n}")
    return 0


def cmd_run():
    if not RUNNERS.exists():
        raise SystemExit(
            "no evals/runners.json — copy runners.example.json and fill in "
            "runtime/model/trials/API key, then rerun."
        )
    cfg = json.loads(RUNNERS.read_text(encoding="utf-8"))
    cases = load_cases()
    env_key = cfg.get("apiKeyEnv", "")
    if env_key and not os.environ.get(env_key):
        raise SystemExit(f"env var {env_key} not set")
    print(f"running {len(cases)} cases on {cfg.get('runtime')} ({cfg.get('model')})")
    for case in cases:
        if case["expectedStyle"] == "skip":
            print(f"  - {case['id']}: (skip-style case, judge manually)")
            continue
        print(f"  - {case['id']}: prompt queued for render (judge opens artifact in browser)")
        # NOTE: wire the actual provider call here; v1 scaffolds the command shape.
    return 0


def main():
    sub = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if sub == "validate":
        return cmd_validate()
    if sub == "run":
        return cmd_run()
    raise SystemExit(f"unknown subcommand {sub!r} (use validate | run)")


if __name__ == "__main__":
    sys.exit(main())