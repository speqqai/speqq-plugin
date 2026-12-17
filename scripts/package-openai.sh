#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
version="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["version"])' "$root/plugins/openai/plugin.json")"
out="$root/dist/speqq-openai-$version.zip"

mkdir -p "$root/dist"
rm -f "$out"
cd "$root/plugins/openai"
python3 -m zipfile -c "$out" plugin.json mcp.json README.md LICENSE assets skills
echo "$out"
