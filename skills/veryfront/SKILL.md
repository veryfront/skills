---
name: veryfront
description: >-
  Use for any work with Veryfront: building, running, deploying or debugging apps and agents with
  Veryfront Code, Studio, Cloud, the Veryfront Agent, the AI Gateway, sandboxes or the Veryfront MCP
  server. Triggers: a veryfront.json, veryfront.config.ts or Veryfront AGENTS.md in the project;
  `npm create veryfront`; `npx veryfront`; the `veryfront` package; api.veryfront.com; veryfront.com.
license: Apache-2.0
metadata:
  author: veryfront
  version: "0.5.1"
  homepage: https://veryfront.com
  docs: https://veryfront.com/docs
---

# Veryfront

The docs are the source of truth. Read the page for the task before you act: the CLI, the models
and the docs change every week, so do not work from memory.

## Find the page

1. Read https://veryfront.com/docs/llms.txt and pick the section for the task. Each section has its
   own index at `<section>/llms.txt`; read that, not the whole site.
2. Read the page as Markdown: add `.md` to its URL. Do its "Before you start" steps first.
3. In a Veryfront project, read `AGENTS.md` at the project root first.

## Choose how to act

- **You have a terminal:** use the CLI, `npx veryfront <command>`. `npx veryfront doctor` and
  `npx veryfront whoami` show where you stand.
- **No terminal:** use the Veryfront MCP server, https://api.veryfront.com/mcp. An app's tools
  (Gmail, Notion…) are only on the project's server, `https://api.veryfront.com/projects/<slug>/mcp`.
- **Code the user ships** calls Veryfront through the `veryfront` packages or the AI Gateway, as the
  page shows.
- **Live state** (projects, agents, runs, connections, models) comes from the CLI or MCP, never from
  the docs or memory.

## Rules

1. Prompts never reach you: pass every choice as a flag (`--template ai-agent`, `pull --yes`). If a
   choice has no flag, ask the user.
2. An app needs a model: `npx veryfront login` (the AI Gateway) or a provider key such as
   `OPENAI_API_KEY`. A set provider key bypasses the gateway. With neither, the app starts and chat
   fails.
3. Take model ids from the live catalog.
4. Connect apps the way the user works: in a terminal, `npx veryfront integration connect <app>
   --project <slug>`, then the user approves in the browser; in a chat, the Connect card. Never tell a
   chat user to run a command.
5. Only a person can sign in, approve access, connect an app, buy credits, invite people or revoke
   access. Ask once, then wait. Never work around it.
6. The API key goes in `VERYFRONT_API_KEY` (and the SDK's base URL in `VERYFRONT_API_URL`).
   `VERYFRONT_API_TOKEN` is deprecated: do not set it or tell users to.
7. Evals and Cloud commands need a linked project: `veryfront.json`, or `VERYFRONT_PROJECT_SLUG`.
8. Verify before you report: run it and report only what you saw. There is no way yet to ask a local
   agent a question without a browser; until there is, say what you could not check. Never
   invent a key, id or URL.
