# Cancel Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _Validator_\
> **State:** `draft` | `confirm` | `done` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval** or **Done**.
- **Data:** A cancel reason exists for this model.
- **Config:** An active `policy.template` for this model grants `cancel_ok` for state
  `draft`, `confirm` or `done` to the actor's group.
- **Access:** User is in group _Data Requirement Package_ — _Validator_.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Open the record to cancel.
3. Click the **Cancel** button.
4. In the wizard, select the **Cancellation Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**.
