# Restart Approval of Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _Validator_\
> **State:** `confirm` → `confirm`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**, for example because no approver is
  available for the pending level.
- **Config:** An active `policy.template` for this model grants `restart_approval_ok`
  for state `confirm` to the actor's group.
- **Config:** An active `approval.template` for this model matches the record.
- **Access:** User is in group _Data Requirement Package_ — _Validator_.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Open the record.
3. Click the **Restart Approval Process** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The approval template is selected again and the approval records are rebuilt.
