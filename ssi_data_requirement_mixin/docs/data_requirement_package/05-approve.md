# Approve Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _Validator_\
> **State:** `confirm` → `done`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `sequence.template` exists for this model.
- **Config:** An active `policy.template` for this model grants `approve_ok` for state
  `confirm` to the actor's group.
- **Access:** User is an approver on the pending approval level.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Open the record to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- When every approval level is fulfilled, status changes to **Done**.
- The document number is generated from the sequence.
