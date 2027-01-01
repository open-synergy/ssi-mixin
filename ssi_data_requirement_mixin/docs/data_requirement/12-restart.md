# Restart Data Requirement

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement`\
> **Menu:** Data Requirement > Data Requirements\
> **Actor:** user in group _Data Requirement_ — _Validator_\
> **State:** `cancel` | `reject` → `draft`\
> **Requires:** `10-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled** or **Rejected**.
- **Config:** An active `policy.template` for this model grants `restart_ok` for state
  `cancel` or `reject` to the actor's group.
- **Access:** User is in group _Data Requirement_ — _Validator_.

## Flow

1. Open the **Data Requirement > Data Requirements** menu.
2. Open the record to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**.
- The approval records are removed and the approval template is cleared.
