<!-- Generated from https://veryfront.com/docs/observability/debug.md (sha256 42dcc5b0701c3be18d4c92bca1982f95cb177d42a3b2efee1e223969e5fec907). Do not edit: run scripts/generate-references.mjs. -->
# Debug a run

Find why a [run](https://veryfront.com/docs/concepts/runs.md) failed or is waiting from its page, which shows its input, model calls, events and errors.

## Before you start

You need a run. See [Start a run](https://veryfront.com/docs/orchestration/start-run.md).

## Read a run

**Studio**

1. In your project, open **Orchestration** > **Runs**.
2. Click **Open** on the run. It shows its **Input**, **Output** and cost. A **Failed** run shows its **Error** under **Execution**.
3. Scroll to **Calls by model**. Each call shows its **Model**, **Tokens**, **Credits** and **Duration**.
4. Below, **Event history** lists every event. You should now see **Run queued** as the first event.
5. Open the **⋯** menu at the top. You should now see **Analyze this run**, **Create report** and **Export JSON**.

**Code**

1. [Sign in](https://veryfront.com/docs/start/sign-in.md) to the CLI.
2. Set `PROJECT` to your project's ID ([Find your IDs](https://veryfront.com/docs/authentication/api-keys.md#find-your-ids)): `export PROJECT=<id>`.
3. List the project's runs, newest first:

```bash
npx veryfront project runs project-list --project-reference $PROJECT
```

4. Set `RUN_ID` to the `id` of the run you want, from the list above: `export RUN_ID=<id>`.
5. Get the run. It shows its `status`, `input`, `output` and `usage`. A `failed` run has an `error` with its `code` and `message`:

```bash
npx veryfront project runs get --run-id $RUN_ID
```

6. List its request and model-call events, oldest first. You should now see `AGENT_RUN_REQUEST_ENQUEUED` first for an agent's run, and a `MODEL_CALL_COMPLETED` for each model call:

```bash
npx veryfront project runs events --run-id $RUN_ID --query '{"event_type":["AGENT_RUN_REQUEST_ENQUEUED","MODEL_CALL_COMPLETED"],"limit":100}'
```

**REST**

1. Set `PROJECT` to your project's ID ([Find your IDs](https://veryfront.com/docs/authentication/api-keys.md#find-your-ids)): `export PROJECT=<id>`.
2. List the project's runs, newest first, with your [API key](https://veryfront.com/docs/authentication/api-keys.md):

```bash
curl https://api.veryfront.com/projects/$PROJECT/runs \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

3. Set `RUN_ID` to the `id` of the run you want, from the list above: `export RUN_ID=<id>`.
4. Get the run: its `status`, `input`, `output`, `usage`, and a failed run's `error`:

```bash
curl https://api.veryfront.com/runs/$RUN_ID \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

5. List its request and model-call events, oldest first. You should now see `AGENT_RUN_REQUEST_ENQUEUED` first, and a `MODEL_CALL_COMPLETED` per model call:

```bash
curl "https://api.veryfront.com/runs/$RUN_ID/events?event_type=AGENT_RUN_REQUEST_ENQUEUED&event_type=MODEL_CALL_COMPLETED&limit=100" \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

## Troubleshooting

**If a run is Completed but the agent says a tool failed**, the tool's `TOOL_CALL_RESULT` event has the error: a tool error doesn't fail the run. Add a missing variable to the **Preview** environment ([Set variables](https://veryfront.com/docs/runtime/environments.md)): runs on the main branch read Preview's.

**If a run stays Waiting after an integration's tool call**, the integration isn't connected: [connect it](https://veryfront.com/docs/integrations/connect-app.md), then ask again.

## With MCP

1. Call `veryfront__list_project_runs` with `"project_reference": "my-project"`, your project's slug or ID. The newest run is first.
2. Call `veryfront__get_run` with `"run_id"` set to the `id` of the run you want, from the list. It shows its `status`, input, output and usage. A failed run has its error.
3. Call `veryfront__list_run_events` with the same `id` as `"run_id"`, `"event_type": ["AGENT_RUN_REQUEST_ENQUEUED", "MODEL_CALL_COMPLETED"]` and `"limit": 100`. It worked when `AGENT_RUN_REQUEST_ENQUEUED` comes first for an agent's run, with a `MODEL_CALL_COMPLETED` for each model call.
4. To find a tool's error, call `veryfront__list_run_events` with the same `"run_id"` and `"event_type": ["TOOL_CALL_RESULT"]`. A result with `"isError": true` carries the tool's error: tell the user the cause and the fix from **Troubleshooting**.

## Next steps

* [Search logs](https://veryfront.com/docs/observability/logs.md)
* [Write an eval](https://veryfront.com/docs/agents/write-eval.md)
