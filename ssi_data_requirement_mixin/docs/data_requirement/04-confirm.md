# Confirm Data Requirement

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement`\
> **Menu:** Data Requirement > Data Requirements\
> **Actor:** user in group _Data Requirement_ — _User_\
> **State:** `open` → `confirm`\
> **Requires:** `07-start`

## Pre-Condition

- **Record:** Status is **In Progress**.
- **Record:** **URL** is filled in when **Mode** is **URL**, or **Attachment** when
  **Mode** is **Attachment**.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `open` to the actor's group.
- **Config:** An active `approval.template` for this model matches the record.
- **Access:** User is in group _Data Requirement_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirements** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created from the approval template.
