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


claude = load("plugins/speqq/.claude-plugin/plugin.json")
agent = load("plugins/openai/plugin.json")
mcp = load("plugins/openai/mcp.json")
load(".claude-plugin/marketplace.json")
load(".agents/plugins/marketplace.json")

for path, manifest in (("plugins/speqq/.claude-plugin/plugin.json", claude), ("plugins/openai/plugin.json", agent)):
    if not NAME.match(manifest.get("name", "")):
        errors.append(f"{path}: name must be lowercase letters, digits and single hyphens")

if claude.get("version") != agent.get("version"):
    errors.append("version differs between the Claude and OpenAI manifests")

options = claude.get("userConfig", {})
claude_url = options.get("server", {}).get("default")
agent_url = mcp.get("mcpServers", {}).get("speqq", {}).get("url")
if claude_url != agent_url or not str(claude_url).startswith("https://"):
    errors.append("the speqq MCP URL must be the same https URL in both manifests")
if claude.get("mcpServers", {}).get("speqq", {}).get("url") != "${user_config.server}/g/${user_config.profile}?from=plugin":
    errors.append("the Claude plugin must connect to the profile the person chose")

for plugin, server in (("speqq", "plugin:speqq:speqq"), ("openai", "speqq")):
    path = f"plugins/{plugin}/hooks/hooks.json"
    for event, groups in load(path).get("hooks", {}).items():
        for hook in (hook for group in groups for hook in group.get("hooks", [])):
            if (hook.get("type"), hook.get("server"), hook.get("tool")) != ("mcp_tool", server, "check_rules"):
                errors.append(f"{path}: {event} may only ask Speqq's check_rules tool")
if agent.get("extensions", {}).get("com.openai", {}).get("hooks") != "./hooks/hooks.json":
    errors.append("plugin.json: Codex loads hooks only when extensions.com.openai.hooks names the file")

interface = agent.get("extensions", {}).get("com.openai", {}).get("interface", {})
for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
    if not interface.get(field) or len(interface[field]) > limit:
        errors.append(f"plugin.json: interface.{field} is required, at most {limit} characters")
for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
    if not str(interface.get(field, "")).startswith("https://"):
        errors.append(f"plugin.json: interface.{field} must be an https URL")
for field in ("logo", "composerIcon"):
    if not (ROOT / "plugins/openai" / interface.get(field, "missing")).is_file():
        errors.append(f"plugin.json: interface.{field} must point at a file in the plugin")

cases = agent.get("extensions", {}).get("com.openai", {}).get("review", {}).get("test_cases", {})
if len(cases.get("positive", [])) != 5 or len(cases.get("negative", [])) != 3:
    errors.append("plugin.json: review needs exactly five positive and three negative test cases")

claude_skills = {p.relative_to(ROOT / "plugins/speqq"): p.read_text() for p in (ROOT / "plugins/speqq").glob("skills/*/SKILL.md")}
openai_skills = {p.relative_to(ROOT / "plugins/openai"): p.read_text() for p in (ROOT / "plugins/openai").glob("skills/*/SKILL.md")}
if claude_skills != openai_skills:
    errors.append("plugins/speqq/skills and plugins/openai/skills must hold the same skills")

for skill in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):
    front = re.match(r"^---\n(.*?)\n---\n", skill.read_text(), re.S)
    if not front or not re.search(r"^name: ", front.group(1), re.M) or not re.search(r"^description: ", front.group(1), re.M):
        errors.append(f"{skill.relative_to(ROOT)}: needs name and description front matter")

for readme in ("README.md", "plugins/speqq/README.md"):
    words = len(re.sub(r"```.*?```", "", (ROOT / readme).read_text(), flags=re.S).split())
    if words < 40:
        errors.append(f"{readme} must have at least 40 words outside code blocks")

for error in errors:
    print(f"error: {error}")
print("validation passed" if not errors else f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
