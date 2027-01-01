# Start Data Requirement

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement`\
> **Menu:** Data Requirement > Data Requirements\
> **Actor:** user in group _Data Requirement_ — _User_\
> **State:** `draft` → `open`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `open_ok` for state
  `draft` to the actor's group.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group _Data Requirement_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirements** menu.
2. Open the record to start.
3. Click the **Start** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **In Progress**.
- The document number is generated from the sequence.
