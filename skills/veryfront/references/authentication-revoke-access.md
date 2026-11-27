<!-- Generated from https://veryfront.com/docs/authentication/revoke-access.md (sha256 281f8e51c5eb05ac31d1e9fa2b19c023670731ab323713a57787a2e42e577081). Do not edit: run scripts/generate-references.mjs. -->
# Revoke an API key

Revoke a project's [API key](https://veryfront.com/docs/start/authentication.md), and calls with it answer `401` at once.

## Before you start

You need a project with an API key. See [Create an API key](https://veryfront.com/docs/authentication/api-keys.md).

## Revoke an API key

**Studio**

1. In your project, open **Project settings** > **API keys**.

2. Open the **⋯** menu on the key's row.

3. Click **Revoke**.

   ![The Revoke API key confirmation for the Production deploy key](/docs-assets/platform/guides/authentication/revoke-api-key.png "docs-screenshot:512x288")

4. Click **Revoke API key**. You should now see "API key revoked", and a call with the key answers `401`.

**REST**

1. Set `PROJECT` to your project's ID ([Find your IDs](https://veryfront.com/docs/authentication/api-keys.md#find-your-ids)): `export PROJECT=<id>`.
2. List the project's API keys:

```bash
curl "https://api.veryfront.com/api-keys?project_reference=$PROJECT" \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

3. Set `KEY_ID` to the `id` of the key to revoke, found by its `name`: `export KEY_ID=<id>`.
4. Delete the key:

```bash
curl -X DELETE https://api.veryfront.com/api-keys/$KEY_ID \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

5. Call the API with the deleted key, the `vf_…` value you saved. You should now see the answer `401`:

```bash
export DELETED_KEY=<the key you saved>
curl -o /dev/null -w "%{http_code}\n" https://api.veryfront.com/projects/$PROJECT \
  -H "Authorization: Bearer $DELETED_KEY"
```

## With MCP

1. Call `veryfront__list_api_keys` with `{ "project_reference": "my-project" }`, and take the `id` of "Support bot".
2. Call `veryfront__delete_api_key` with `{ "api_key_id": "<the id>", "confirm": true }`.
3. Call `veryfront__list_api_keys` with `{ "project_reference": "my-project" }` again. It worked when "Support bot" is gone.

## Next steps

* [Create an account key](https://veryfront.com/docs/authentication/account-keys.md)
* [Set an API key's rate limit](https://veryfront.com/docs/authentication/key-limits.md)
