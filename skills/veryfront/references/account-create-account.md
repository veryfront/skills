<!-- Generated from https://veryfront.com/docs/account/create-account.md (sha256 9e693a30912d255175a9af941b2aecfea671e9b78b401adaeadcd1d8c03bb08f). Do not edit: run scripts/generate-references.mjs. -->
# Create a team account

A team account holds projects, people, credits and billing that several people share.

## Before you start

You need a Veryfront account. [Sign in](/sign-in) or create one.

## Create a team account

**Studio**

1. Open the account menu at the top of the sidebar.
2. Click **Create account**.
3. Enter `Northwind Studio` as the **Name**.
4. Click **Create account**.
5. Open **Account settings** > **Members**. You should now see yourself listed as **Owner**.

**REST**

1. Create the account with your [API key](https://veryfront.com/docs/authentication/api-keys.md):

```bash
curl -X POST https://api.veryfront.com/accounts \
  -H "Authorization: Bearer $VERYFRONT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name": "Northwind Studio"}'
```

2. Set `ACCOUNT_ID` to the `id` in the response: `export ACCOUNT_ID=<id>`.
3. List its members. You should now see yourself listed as `owner`:

```bash
curl https://api.veryfront.com/accounts/$ACCOUNT_ID/members \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

## With MCP

1. Call `veryfront__create_account` with `{ "name": "Northwind Studio" }`.
2. Call `veryfront__list_account_members` with `{ "account_id": "<the returned id>" }`. It worked when you are listed as `owner`.

## Next steps

* [Invite someone to the account](https://veryfront.com/docs/account/team.md)
* [Change plan](https://veryfront.com/docs/account/plan.md)
