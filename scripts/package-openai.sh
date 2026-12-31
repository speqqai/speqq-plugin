#!/usr/bin/env bash
# OpenAI's public directory doesn't take plugins with lifecycle hooks, so its package leaves them out.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
version="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$root/plugins/openai/plugin.json")"
out="$root/dist/speqq-openai-$version.zip"
package="$(mktemp -d)"
trap 'rm -rf "$package"' EXIT

mkdir -p "$root/dist"
rm -f "$out"
cd "$root/plugins/openai"
cp -R mcp.json README.md LICENSE assets skills "$package"
python3 - "$package/plugin.json" <<'PY'
import json
import sys

manifest = json.load(open("plugin.json"))
del manifest["extensions"]["com.openai"]["hooks"]
json.dump(manifest, open(sys.argv[1], "w"), indent=2, ensure_ascii=False)
PY
cd "$package"
python3 -m zipfile -c "$out" plugin.json mcp.json README.md LICENSE assets skills
echo "$out"
