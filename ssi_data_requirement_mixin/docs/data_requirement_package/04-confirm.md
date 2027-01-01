# Confirm Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _User_\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches the record.
- **Config:** The same `approval.template` has at least one approver level.
- **Access:** User is in group _Data Requirement Package_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created from the approval template.
