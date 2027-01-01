# Delete Custom Information Template

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.template`\
> **Menu:** Settings > Technical > Custom Information > Templates\
> **Actor:** user in group _Settings_ (`base.group_system`)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record exists.
- **Data:** No custom value uses a line of the template; otherwise the template cannot
  be deleted.
- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Templates** menu.
2. Select the records to delete (check the checkbox).
3. Click **Actions** > **Delete**. **(14.0: "Action")**
4. Click **Delete** to confirm. **(14.0: "OK")**

## Post-Condition

- The selected records are removed.
- The template lines are deleted with the template.
