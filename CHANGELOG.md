# Changelog

## 1.1.0

- Claude Code and Codex follow your team's rules. Switch rule sets on in a Speqq profile, and your agent checks them while you work.
- In Claude Code, choose which Speqq profile the plugin uses with the `profile` setting. It uses your Primary profile unless you change it.
- While the plugin is installed in Claude Code or Codex, it sends Speqq each terminal command before it runs, so Speqq can check it. Speqq doesn't keep the command.
- In Claude Code, you sign in again after updating, because the plugin now connects to a profile.
- In Codex, rules start once you trust the plugin's hooks.
- No changes for ChatGPT.

## 1.0.0

- First release. Connects Claude, ChatGPT and Codex to Speqq's MCP server at `https://speqq.com/mcp` with OAuth sign-in.
- Adds the `connect` skill, which guides sign-in and proves the connection with one real search.
