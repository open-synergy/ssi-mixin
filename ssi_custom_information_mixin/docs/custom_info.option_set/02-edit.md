# Edit Custom Information Option Set

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.option_set`\
> **Menu:** Settings > Technical > Custom Information > Option Sets\
> **Actor:** user in group _Settings_ (`base.group_system`)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record exists.
- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Option Sets** menu.
2. Find and open the record to edit.
3. Click the **Edit** button. **(14.0)**
4. Change the fields described in `01-create`. Clear **Active** to archive the record,
   or check it to restore an archived record.
5. Click **Save**.

## Post-Condition

- The record is updated with the new values.
