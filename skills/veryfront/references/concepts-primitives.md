<!-- Generated from https://veryfront.com/docs/concepts/primitives.md (sha256 e24bcb54fe02580e25629ea3be8d31abd9703576417f13308d824e470e43a53f). Do not edit: run scripts/generate-references.mjs. -->
# Framework primitives

Primitives are the building blocks of AI agents and apps, each doing one job. A feature combines them: a schedule starts a workflow, the workflow calls agents, and agents call tools.

* [![](#icon-agent)Agent](https://veryfront.com/docs/agents/create-agent.md)

  Model reasoning, messages, tools, and output.

* [![](#icon-tool)Tool](https://veryfront.com/docs/agents/tools.md)

  One callable capability.

* [![](#icon-skill)Skill](https://veryfront.com/docs/agents/skills.md)

  Reusable agent instructions and resources.

* [![](#icon-knowledge)Knowledge](https://veryfront.com/docs/agents/knowledge.md)

  Documents agents search and answer from.

* [![](#icon-prompt)Prompt](https://veryfront.com/docs/reference/sdk/prompt.md)

  Prompt templates served to MCP clients.

* [![](#icon-resource)Resource](https://veryfront.com/docs/reference/sdk/resource.md)

  Readable project data for MCP.

* [![](#icon-eval)Eval](https://veryfront.com/docs/agents/write-eval.md)

  Repeatable quality checks for agents.

* [![](#icon-task)Task](https://veryfront.com/docs/orchestration/tasks.md)

  A background work target.

* [![](#icon-workflow)Workflow](https://veryfront.com/docs/orchestration/workflows.md)

  Multi-step coordination.

* [![](#icon-run)Run](https://veryfront.com/docs/concepts/runs.md)

  Durable execution of work.

* [![](#icon-schedule)Schedule](https://veryfront.com/docs/orchestration/schedules.md)

  Scheduled run creation.

* [![](#icon-webhook)Webhook](https://veryfront.com/docs/reference/sdk/webhook.md)

  Run creation from an HTTP request.

* [![](#icon-integration)Integration](https://veryfront.com/docs/concepts/integrations.md)

  External service capabilities.

* [![](#icon-mcp)MCP server](https://veryfront.com/docs/concepts/mcp.md)

  Assistant-facing tools, prompts, and resources.

* [![](#icon-sandbox)Sandbox](https://veryfront.com/docs/sandboxes/run-code.md)

  Isolated command and file execution.

Most live in a folder named after them, such as `agents/`, `tools/` and `workflows/`. Studio edits the same files.

When you add something to a project, use the smallest primitive that does the job.

## Next steps

* [Create an agent](https://veryfront.com/docs/agents/create-agent.md)
* [Learn about runs](https://veryfront.com/docs/concepts/runs.md)
