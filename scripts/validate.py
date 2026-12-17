#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []


def load(path):
    try:
        return json.loads((ROOT / path).read_text())
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"{path}: {error}")
        return {}


claude = load(".claude-plugin/plugin.json")
agent = load("plugin.json")
mcp = load("mcp.json")
load(".claude-plugin/marketplace.json")
load(".agents/plugins/marketplace.json")

for path, manifest in ((".claude-plugin/plugin.json", claude), ("plugin.json", agent)):
    if not NAME.match(manifest.get("name", "")):
        errors.append(f"{path}: name must be lowercase letters, digits and single hyphens")

if claude.get("version") != agent.get("version"):
    errors.append("version differs between .claude-plugin/plugin.json and plugin.json")

claude_url = claude.get("mcpServers", {}).get("speqq", {}).get("url")
agent_url = mcp.get("mcpServers", {}).get("speqq", {}).get("url")
if claude_url != agent_url or not str(claude_url).startswith("https://"):
    errors.append("the speqq MCP URL must be the same https URL in both manifests")

interface = agent.get("extensions", {}).get("com.openai", {}).get("interface", {})
for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
    if not interface.get(field) or len(interface[field]) > limit:
        errors.append(f"plugin.json: interface.{field} is required, at most {limit} characters")
for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
    if not str(interface.get(field, "")).startswith("https://"):
        errors.append(f"plugin.json: interface.{field} must be an https URL")
for field in ("logo", "composerIcon"):
    if not (ROOT / interface.get(field, "missing")).is_file():
        errors.append(f"plugin.json: interface.{field} must point at a file in the plugin")

cases = agent.get("extensions", {}).get("com.openai", {}).get("review", {}).get("test_cases", {})
if len(cases.get("positive", [])) != 5 or len(cases.get("negative", [])) != 3:
    errors.append("plugin.json: review needs exactly five positive and three negative test cases")

for skill in sorted(ROOT.glob("skills/*/SKILL.md")):
    front = re.match(r"^---\n(.*?)\n---\n", skill.read_text(), re.S)
    if not front or not re.search(r"^name: ", front.group(1), re.M) or not re.search(r"^description: ", front.group(1), re.M):
        errors.append(f"{skill.relative_to(ROOT)}: needs name and description front matter")

readme_words = len(re.sub(r"```.*?```", "", (ROOT / "README.md").read_text(), flags=re.S).split())
if readme_words < 40:
    errors.append("README.md must have at least 40 words outside code blocks")

for error in errors:
    print(f"error: {error}")
print("validation passed" if not errors else f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
