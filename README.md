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

The skill carries copies of the 32 most-used docs pages in [`references/`](skills/veryfront/references), and points the agent at [`/docs/llms.txt`](https://veryfront.com/docs/llms.txt) for everything else. Every docs page has a Markdown twin (add `.md` to its URL).

## References

The references are generated, never edited by hand: [`scripts/generate-references.mjs`](scripts/generate-references.mjs) copies each page listed in [`scripts/references.json`](scripts/references.json) verbatim and writes the task table in `SKILL.md`. Each file starts with its source URL and the page's sha256.

```bash
node scripts/generate-references.mjs           # regenerate
node scripts/generate-references.mjs --check   # exit 1 if the docs changed (drift)
```

To copy docs that are on staging but not yet on production, set `DOCS_ORIGIN=https://veryfront.org`. Staging addresses (`veryfront.org`, `api.veryfront.org`) are written as their production twins, so the references only name production.

A daily workflow runs the check and opens a pull request when a page changed. To add a page, add it to `references.json` and regenerate. Why references and not only links: agents skip a live fetch before they act, and a copy costs a third less per docs question at the same accuracy (veryfront-issue-inbox#4679).

## Licence

[Apache-2.0](LICENSE)
