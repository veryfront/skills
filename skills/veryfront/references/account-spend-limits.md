<!-- Generated from https://veryfront.com/docs/account/spend-limits.md (sha256 5273a0ec31de647ea32e3ed60fb06055fe19603c85b996ef0e6f4041882a02ec). Do not edit: run scripts/generate-references.mjs. -->
# Set spend limits

Set a monthly budget on an API key or a project member to cap what it spends on AI. Once the budget is used up, its calls fail until you raise it.

## Before you start

You need an API key in a project. See [Create an API key](https://veryfront.com/docs/authentication/api-keys.md).

## Limit a key

**Studio**

1. In your project, open **Project settings** > **API keys**.
2. Open the **⋯** menu on the key's row.
3. Click **Set budget**.
4. Enter `5` as the **Budget**, in credits a month.
5. Click **Save**. You should now see **Budget saved**.

## Limit a person

**Studio**

1. In your project, open **Project settings** > **Members**.
2. Open the **⋯** menu on the row of someone you invited ([Invite people](https://veryfront.com/docs/account/team.md)).
3. Click **Set budget**.
4. Enter `20` as the **Budget**.
5. Click **Save**. You should now see **Budget** show 20 in their row.

## Troubleshooting

**If a call fails with "This API key has reached its monthly AI budget."**, the key used its budget. Raise its **Budget**.

## Next steps

* [Track spend](https://veryfront.com/docs/account/spend.md)
* [Buy credits](https://veryfront.com/docs/account/credits.md)
