<!-- Generated from https://veryfront.com/docs/concepts/primitives.md (sha256 b51aeb21fae5d120e88e9ce729139e5737706e7b3d2d68775b33aeee605ef518). Do not edit: run scripts/generate-references.mjs. -->
# Framework primitives

Primitives are the building blocks of AI agents and apps, each doing one job. A feature combines them: a schedule starts a workflow, the workflow calls agents, and agents call tools.

| Primitive                                    | Owns                                            |
| -------------------------------------------- | ----------------------------------------------- |
| [Agent](https://veryfront.com/docs/agents/create-agent.md)        | Model reasoning, messages, tools, and output.   |
| [Tool](https://veryfront.com/docs/agents/tools.md)                | One callable capability.                        |
| [Skill](https://veryfront.com/docs/agents/skills.md)              | Reusable agent instructions and resources.      |
| [Knowledge](https://veryfront.com/docs/agents/knowledge.md)       | Documents agents search and answer from.        |
| [Prompt](https://veryfront.com/docs/reference/sdk/prompt.md)      | Prompt templates served to MCP clients.         |
| [Resource](https://veryfront.com/docs/reference/sdk/resource.md)  | Readable project data for MCP.                  |
| [Eval](https://veryfront.com/docs/agents/write-eval.md)           | Repeatable quality checks for agents.           |
| [Task](https://veryfront.com/docs/orchestration/tasks.md)         | A background work target.                       |
| [Workflow](https://veryfront.com/docs/orchestration/workflows.md) | Multi-step coordination.                        |
| [Run](https://veryfront.com/docs/concepts/runs.md)                | Durable execution of work.                      |
| [Schedule](https://veryfront.com/docs/orchestration/schedules.md) | Scheduled run creation.                         |
| [Webhook](https://veryfront.com/docs/reference/sdk/webhook.md)    | Run creation from an HTTP request.              |
| [Integration](https://veryfront.com/docs/integrations.md)         | External service capabilities.                  |
| MCP server                                   | Assistant-facing tools, prompts, and resources. |
| [Sandbox](https://veryfront.com/docs/sandboxes/run-code.md)       | Isolated command and file execution.            |

Most live in a folder named after them, such as `agents/`, `tools/` and `workflows/`. Studio edits the same files.

When you add something to a project, use the smallest primitive that does the job.

## Next steps

* [Create an agent](https://veryfront.com/docs/agents/create-agent.md)
* [Learn about runs](https://veryfront.com/docs/concepts/runs.md)
