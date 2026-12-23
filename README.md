# Veryfront plugin and skills

The [Veryfront](https://veryfront.com) plugin for Claude Code, Codex and Cursor: the Veryfront MCP server, which works with your projects, and the `veryfront` skill, which knows the docs and the rules.

## Install

**Claude Code**

```text
/plugin marketplace add veryfront/skills
/plugin install veryfront@veryfront
```

Then run `/mcp` and select `plugin:veryfront:veryfront` to sign in.

**Codex**

```bash
codex plugin marketplace add veryfront/skills
codex plugin add veryfront@veryfront
codex mcp login veryfront
```

**The skill only, in any agent**

```bash
npx skills add veryfront/skills
```

For the latest first-agent instructions, install the standalone skill from this repository.
Existing plugin installations pick up skill changes when the next plugin version ships.

The [`skills`](https://github.com/vercel-labs/skills) CLI asks which agents to install into. Run `npx skills list` to see what is installed.

## What is in the plugin

| Part | File | What it does |
| --- | --- | --- |
| MCP server | [`.mcp.json`](.mcp.json) | Connects to `https://api.veryfront.com/mcp`, so the agent can work with your Veryfront projects. You sign in with your Veryfront account. |
| Skill | [`skills/veryfront`](skills/veryfront/SKILL.md) | See below. |

Each agent reads its own manifest: [`.claude-plugin/`](.claude-plugin/plugin.json), [`.codex-plugin/`](.codex-plugin/plugin.json) and [`.cursor-plugin/`](.cursor-plugin/plugin.json). Claude Code and Codex read the MCP server from [`.mcp.json`](.mcp.json), Cursor from [`mcp.json`](mcp.json).

## Skills

| Skill | What it does |
| --- | --- |
| [`veryfront`](skills/veryfront/SKILL.md) | Sends the agent to the right page of the Veryfront docs and gives it the rules every Veryfront task needs: how to act with or without a terminal, where models come from, and which steps only a person can take. |

The skill carries no docs. Every docs page has a Markdown twin (add `.md` to its URL), and the skill points the agent at [`/docs/llms.txt`](https://veryfront.com/docs/llms.txt), so it stays correct when pages move.

## Releasing

Bump `version` in all four places together: [`skills/veryfront/SKILL.md`](skills/veryfront/SKILL.md), [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json), [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json) and [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json). Claude Code, Codex and Cursor only update an installed plugin when its version changes.

## Licence

[Apache-2.0](LICENSE)
