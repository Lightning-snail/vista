# vista · always-on (Windows thin wrapper around always-on.mjs)
$root = $env:CLAUDE_PLUGIN_ROOT; if (-not $root) { $root = $env:PLUGIN_ROOT }
if (Test-Path "$HOME\.vista-always") {
  $env:VISTA_ALWAYS = "1"
  node -e "import('file://' + process.env.CLAUDE_PLUGIN_ROOT + '/hooks/always-on.mjs')" 2>$null
}