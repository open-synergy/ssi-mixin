# Deactivate Data Requirement Type

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_type`\
> **Menu:** Data Requirement > Configuration > Data Requirement > Types\
> **Actor:** user in group _Data Requirement Type_\
> **Active:** `true` → `false`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record is currently active.
- **Access:** User is in group _Data Requirement Type_.

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement > Types** menu.
2. Select the records to deactivate (check the checkbox).
3. Click **Actions** > **Archive**. **(14.0: "Action")**
4. Click **Archive** to confirm. **(14.0: "OK")**

## Post-Condition

- The records are archived and no longer appear in the default list.
- Records that already use them are not changed.
