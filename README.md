![Speqq](plugins/speqq/assets/logo.svg)

# Speqq for Claude, ChatGPT and Codex

Your startup's data, one question away. [Website](https://speqq.com) · [Docs](https://speqq.com/docs/mcp) · [Privacy](https://speqq.com/privacy)

[Speqq](https://speqq.com) brings all of a startup's data into one place, keeps it current, and puts it to work. This plugin connects your AI assistant to Speqq, so you can search across the tools your team already uses and act on the results without leaving the chat.

## What you can do

- **Search everything at once.** Ask a question and Speqq searches your connected tools, such as GitHub, Linear, Slack, Google Drive and Notion. Every answer links to its sources.
- **Read the source.** Open the document, issue or thread behind an answer.
- **Explore your knowledge graph.** Ask how people, projects and decisions connect.
- **Check goals.** See how your goals and their measures are tracking.
- **Run agents and skills.** List, run and build Speqq agents, and use your workspace's skills. In Claude Code, Speqq's spec workflows appear as slash commands.
- **Follow your team's rules.** Block a command, remind your agent of something with every message, or check work before it finishes. Your team writes the rules once in Speqq, and Claude Code and Codex both follow them.

## Install

### Claude

Add **Speqq** from the Claude directory, in **Settings → Connectors** or **Customize → Plugins**.

In Claude Code:

```
/plugin marketplace add speqqai/speqq-plugin
/plugin install speqq@speqq
```

Then run `/mcp`, choose **speqq**, and sign in.

#### Rules in Claude Code

Switch rule sets on in a profile in Speqq, choose **Connect** on that profile, and run the lines under **Claude Code**. They install this plugin with that profile and sign you in. Start a new chat, and Speqq says which rules are on.

- The profile applies to every project on your computer. To change it, run the Connect lines from another profile.
- If you added Speqq by hand with `claude mcp add`, you can remove it with `claude mcp remove speqq`. The plugin replaces it.
- If you had the plugin before, run `claude plugin marketplace remove speqq` first, then the Connect lines.
- Rules help Claude do the right thing. They are not a security boundary: if Speqq can't be reached or you are signed out, Claude Code keeps working without them.

### ChatGPT and Codex

Add **Speqq** from the ChatGPT plugin directory. It works in both ChatGPT and Codex.

To add it to Codex from this repository instead:

```
codex plugin marketplace add speqqai/speqq-plugin
```

Then open `/plugins` in Codex and install **Speqq**.

#### Rules in Codex

Rules work in Codex, not in ChatGPT, and need the plugin from this repository. Switch rule sets on in a profile in Speqq, choose **Connect** on that profile, and run the lines under **Codex**. They install this plugin, connect Codex to that profile and sign you in.

- Codex asks you to trust Speqq's hooks the next time it starts. Rules don't run until you do. To check, run `/hooks`.
- If you had the plugin before, run `codex plugin marketplace upgrade speqq` first, then the Connect lines. Codex asks you to trust the hooks again when they change.
- Rules help Codex do the right thing. They are not a security boundary: if Speqq can't be reached or you are signed out, Codex keeps working without them.

### Any other MCP client

Point your client at `https://speqq.com/mcp` and sign in with OAuth. For example:

```
claude mcp add --transport http speqq https://speqq.com/mcp
```

## Check that it works

Ask your assistant to **"connect Speqq"**, or in Claude Code run `/speqq:connect`. The `connect` skill walks you through sign-in, lists your connected apps, and runs one real search to prove the connection works.

## How it works and what it sends

This plugin contains no code that runs on your computer. It does three things:

1. It registers one remote MCP server, `https://speqq.com/mcp`. Your assistant talks to Speqq only through that server.
2. It adds one skill, `connect`, which tells the assistant how to guide you through sign-in and test the connection.
3. In Claude Code and Codex, it asks Speqq to check your rules at four moments: when you send a message, before your agent runs a terminal command, after it changes a file, and when it finishes. This happens while the plugin is installed, even when no rules are switched on. In Codex, it starts once you trust the plugin's hooks. Speqq receives the moment, an ID for the chat, and the terminal command about to run. It doesn't receive your message, your files or your agent's answers through this check, and it doesn't keep the command.

You sign in to Speqq with OAuth in your browser. Speqq never sees your Claude or OpenAI credentials, and your assistant never sees your Speqq password. Speqq only returns data that your Speqq account can already see, and only from the apps your workspace has connected. Your assistant sends Speqq the requests it makes on your behalf, such as search queries. Speqq handles that data under its [privacy policy](https://speqq.com/privacy) and [terms](https://speqq.com/terms).

## Requirements

A Speqq account. Speqq is invite-only for now: with an invite code, [create your account](https://speqq.com/auth/sign-up); without one, the same page adds you to the waitlist. Every Speqq plan includes the MCP server ([pricing](https://speqq.com/pricing)).

## Support

- Docs: [speqq.com/docs/mcp](https://speqq.com/docs/mcp)
- Issues with the plugin: [open an issue](https://github.com/speqqai/speqq-plugin/issues)

## License

[MIT](LICENSE)

## Repository layout

- `plugins/speqq`: the Claude plugin, listed in the Claude directory and installed with `/plugin install speqq@speqq`.
- `plugins/openai`: the same plugin for ChatGPT and Codex, in OpenAI's format. `scripts/package-openai.sh` builds the zip for the ChatGPT directory.
