<!-- Generated from https://veryfront.com/docs/authentication/remove-member.md (sha256 bc1df9c44709a3c3bee7d386dd6f544fae78b6d7f67a7045bc10bae02d2cc488). Do not edit: run scripts/generate-references.mjs. -->
# Remove an account member

Remove someone from your account, and they lose its projects at once.

## Before you start

You need an account member who is not an owner. See [Invite someone to the account](https://veryfront.com/docs/account/team.md).

## Remove an account member

**Studio**

1. Open **Account settings** > **Members**.

2. Open the **⋯** menu on the person's row.

3. Click **Remove user**. It is greyed out on an owner's row.

   ![The Remove account member? dialog over the Account members page](/docs-assets/platform/guides/authentication/remove-member.png "docs-screenshot:512x262")

4. Click **Remove account member**. You should now see "Account member removed". They lose access to the account's projects too, and the projects they own pass to the account's longest-standing other owner.

**If you see "Reassign project leads"**, the person leads a project. Click **Open projects**, give each of their projects another lead, then remove them again.

## With MCP

1. Call `veryfront__list_account_members` with `{ "account_id": "<the account id>" }`, and take Maya's `user_id`, found by her `email`.
2. Call `veryfront__delete_account_member` with `{ "account_id": "<the account id>", "user_id": "<Maya's user_id>", "confirm": true }`.
3. Call `veryfront__list_account_members` again. It worked when Maya is no longer listed. She has lost the account's projects too.

## Next steps

* [Set roles](https://veryfront.com/docs/account/roles.md)
* [Revoke an account invitation](https://veryfront.com/docs/authentication/revoke-invitation.md)
