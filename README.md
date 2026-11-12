# Veryfront skills

Agent skills for [Veryfront](https://veryfront.com). Install them into Claude Code, Codex, Cursor and other coding agents.

## Install

```bash
npx skills add veryfront/skills
```

The [`skills`](https://github.com/vercel-labs/skills) CLI asks which agents to install into. Run `npx skills list` to see what is installed.

## Skills

| Skill | What it does |
| --- | --- |
| [`veryfront`](skills/veryfront/SKILL.md) | Sends the agent to the right page of the Veryfront docs and gives it the rules every Veryfront task needs: how to act with or without a terminal, where models come from, and which steps only a person can take. |

The skill carries no docs. Every docs page has a Markdown twin (add `.md` to its URL), and the skill points the agent at [`/docs/llms.txt`](https://veryfront.com/docs/llms.txt), so it stays correct when pages move.

## Licence

[Apache-2.0](LICENSE)
