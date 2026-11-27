<!-- Generated from https://veryfront.com/docs/account/spend-limits.md (sha256 a8baa046f4e6c51c72f353d38e2f5349bb35878c6e5ecf94b1d37d8f86a7986b). Do not edit: run scripts/generate-references.mjs. -->
# Limit an API key's spend

Set a monthly budget on an API key to cap what it spends on AI. Once the budget is used up, its calls fail until you raise it.

## Before you start

You need an API key in a project. See [Create an API key](https://veryfront.com/docs/authentication/api-keys.md).

## Limit a key

**Studio**

1. In your project, open **Project settings** > **API keys**.

2. Open the **⋯** menu on the key's row.

3. Click **Set budget**.

4. Enter `5` as the **Budget**, in credits a month.

   ![The Set budget dialog with 5 as the Budget](/docs-assets/platform/guides/account/api-key-budget.png "docs-screenshot:640x346")

5. Click **Save**. You should now see **Budget saved**.

## Troubleshooting

**If a call fails with "This API key has reached its monthly AI budget."**, the key used its budget. Raise its **Budget**.

## Next steps

* [Limit a person's spend](https://veryfront.com/docs/account/person-spend-limit.md)
* [Track spend](https://veryfront.com/docs/account/spend.md)
