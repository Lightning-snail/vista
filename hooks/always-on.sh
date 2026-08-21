#!/usr/bin/env sh
# vista · always-on (POSIX thin wrapper around always-on.mjs)
# Usage: on SessionStart. Enable with: touch ~/.vista-always
root="${CLAUDE_PLUGIN_ROOT:-${PLUGIN_ROOT:-$(pwd)}}"
if [ -f "${HOME}/.vista-always" ] && [ -f "$root/hooks/always-on.mjs" ]; then
  VISTA_ALWAYS=1 node --input-type=module -e "await import('file://' + process.env.CLAUDE_PLUGIN_ROOT + '/hooks/always-on.mjs')" 2>/dev/null || true
fi