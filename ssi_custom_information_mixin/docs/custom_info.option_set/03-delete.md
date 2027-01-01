# Delete Custom Information Option Set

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
2. Select the records to delete (check the checkbox).
3. Click **Actions** > **Delete**. **(14.0: "Action")**
4. Click **Delete** to confirm. **(14.0: "OK")**

## Post-Condition

- The selected records are removed.
- Properties that used the option set no longer have an option set.
