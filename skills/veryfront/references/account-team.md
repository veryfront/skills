<!-- Generated from https://veryfront.com/docs/account/team.md (sha256 24c24b768fc107cbc77e107c6eb065ce6761c704c078c3a92e2fdea5340d15bd). Do not edit: run scripts/generate-references.mjs. -->
# Invite someone to the account

Invite someone to your team account, and they see its projects as a **Member** or an **Admin**.

## Before you start

You need a team account where you are an owner or admin. See [Create a team account](https://veryfront.com/docs/account/create-account.md).

Each person takes a seat ([Buy more seats](https://veryfront.com/docs/account/seats.md)).

## Invite someone to the account

**Studio**

1. Open **Account settings** > **Members**.

2. Click **Invite member**.

3. Enter `maya@example.com` as the **Email**.

4. Pick **Member** as the **Role**.

   ![The Invite member dialog with maya@example.com as the Email and Member as the Role](/docs-assets/platform/guides/account/invite-member.png "docs-screenshot:640x396")

5. Click **Invite**.

6. Maya opens the emailed link.

7. Maya clicks **Accept**.

8. Open **Members**. You should now see Maya listed as **Member**.

### Troubleshooting

**If Studio says "You have used up all your seats. Upgrade to continue."**, the Free plan has one seat. Click **Upgrade plan**.

**REST**

1. Set `ACCOUNT_ID` to your account's id, the part after `/accounts/` in its Studio settings address: `export ACCOUNT_ID=<id>`.
2. Invite a `member` or an `admin`:

```bash
curl -X POST https://api.veryfront.com/accounts/$ACCOUNT_ID/invitations \
  -H "Authorization: Bearer $VERYFRONT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"email": "maya@example.com", "role": "member"}'
```

3. List the invitations. You should now see the person as `pending`:

```bash
curl https://api.veryfront.com/accounts/$ACCOUNT_ID/invitations \
  -H "Authorization: Bearer $VERYFRONT_API_KEY"
```

## With MCP

1. Call `veryfront__create_account_invitation` with `{ "account_id": "<the account id>", "email": "maya@example.com", "role": "member" }`.
2. Call `veryfront__list_account_invitations` with the same `account_id`. It worked when Maya is `pending`.

## Next steps

* [Set roles](https://veryfront.com/docs/account/roles.md)
* [Give someone project access](https://veryfront.com/docs/authentication/project-users.md)
