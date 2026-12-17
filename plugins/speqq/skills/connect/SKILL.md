---
name: connect
description: Connect to Speqq and prove the connection works. Use when the person asks to set up, connect, sign in to, test or check Speqq, or when a Speqq tool call fails because of sign-in.
---

# Connect to Speqq

Walk the person through connecting to Speqq, then prove it works with one real search. Keep each step to one short instruction and wait for them to finish it before giving the next.

## 1. Check whether Speqq is already connected

Look for Speqq's tools, such as `search` and `list_connections`, from the `speqq` server.

- If they are there, call `list_connections` with no arguments and go to step 3.
- If they are not there, or the call says sign-in is required, go to step 2.

## 2. Sign in

Tell the person which step fits where they are:

- **Claude Code:** run `/mcp`, pick **speqq**, and choose **Authenticate**. A browser opens.
- **Claude (web or desktop):** open **Settings → Connectors**, find **Speqq**, and select **Connect**.
- **ChatGPT or Codex:** select **Connect** on the Speqq plugin when it asks.

In the browser, sign in to Speqq and approve access. Speqq only shows what the person's Speqq account can already see. Anyone without an account can sign up at https://speqq.com/auth/sign-up. Speqq is invite-only for now, so without an invite code they join the waitlist.

When they say they're done, call `list_connections` again. If it still asks for sign-in, ask them to repeat the sign-in once, then point them to https://speqq.com/docs/mcp.

## 3. Prove it works

1. From `list_connections`, tell the person which apps their Speqq workspace has connected, by name. If none are connected, say so and suggest they open **Connectors** in Speqq and connect their first app.
2. Run one real search: call `search` with a short query about recent work, such as `recent updates`.
3. Show the top three results with their titles and links.

Finish with one line: **Speqq is connected.** Then suggest one thing to try next, such as "Search Speqq for what my team shipped this week."

If the search returns nothing, the connection still works: say that Speqq is connected but has no data to search yet, and suggest they open **Connectors** in Speqq to connect an app.

## What this skill sends

It calls only the Speqq server this plugin connects, at `https://speqq.com/mcp`, and sends only the search query shown above.
