<!-- Generated from https://veryfront.com/docs/observability/run-cost.md (sha256 434d569cc38f1102efb505c08caa9a11f0f295e7820a3620749cb03d5c48c1f4). Do not edit: run scripts/generate-references.mjs. -->
# See what a run cost

Every reply an agent writes is a [run](https://veryfront.com/docs/concepts/runs.md): see the tokens it used and the credits it cost.

## Before you start

You need a reply from an agent. See [Chat with an agent](https://veryfront.com/docs/agents/chat.md).

## See what a run cost

**Studio**

1. In your project, open **Chat**. It opens your last conversation.
2. Click **Show sidebar**.
3. Click the conversation with your agent.
4. Hover the agent's reply.
5. Click the token count under it. **Run usage** shows **Model calls**, the tokens and **Model credits**.
6. Click **View run**.
7. Scroll to **Analytics**. You should now see the run's **Model credits**, **Provider cost** and **Total cost**.

**Code**

1. [Sign in](https://veryfront.com/docs/start/sign-in.md) to the CLI.
2. Set `PROJECT` to your project's ID ([Find your IDs](https://veryfront.com/docs/authentication/api-keys.md#find-your-ids)): `export PROJECT=<id>`.
3. List the project's runs, newest first:

```bash
npx veryfront project runs project-list --project-reference $PROJECT
```

4. Set `RUN_ID` to the `id` of the run you want, from the list above: `export RUN_ID=<id>`.
5. Get the run. You should now see `usage` with its `model_calls`, `tokens`, and `cost` with its `credits`:

```bash
npx veryfront project runs get --run-id $RUN_ID
```

**REST**

1. Set `PROJECT` to your project's ID ([Find your IDs](https://veryfront.com/docs/authentication/api-keys.md#find-your-ids)): `export PROJECT=<id>`.
2. List the project's runs, newest first, with your [API key](https://veryfront.com/docs/authentication/api-keys.md):

```bash
curl https://api.veryfront.com/projects/$PROJECT/runs \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

3. Set `RUN_ID` to the `id` of the run you want, from the list above: `export RUN_ID=<id>`.
4. Get the run. You should now see `usage` with its `model_calls`, `tokens`, and `cost` with its `credits`:

```bash
curl https://api.veryfront.com/runs/$RUN_ID \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

## With MCP

1. Call `veryfront__list_project_runs` with `"project_reference": "my-project"`, your project's slug or ID. The newest run is first.
2. Call `veryfront__get_run` with `"run_id"` set to the `id` of the run you want, from the list. It worked when you see its `usage` with `model_calls` and `tokens`, and `usage.cost` with its `credits`.

## Next steps

* [Debug a run](https://veryfront.com/docs/observability/debug.md)
* [See what a project costs](https://veryfront.com/docs/observability/project-analytics.md)
