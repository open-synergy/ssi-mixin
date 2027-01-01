# Activate Data Requirement Type

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_type`\
> **Menu:** Data Requirement > Configuration > Data Requirement > Types\
> **Actor:** user in group _Data Requirement Type_\
> **Active:** `false` → `true`\
> **Requires:** `04-deactivate`

## Pre-Condition

- **Record:** The record is currently archived.
- **Access:** User is in group _Data Requirement Type_.

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement > Types** menu.
2. Enable the **Archived** filter in the search bar.
3. Select the records to reactivate (check the checkbox).
4. Click **Actions** > **Unarchive**. **(14.0: "Action")**

## Post-Condition

- The records are restored and appear again in the default list.
