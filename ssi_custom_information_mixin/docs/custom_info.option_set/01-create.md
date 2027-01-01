# Create Custom Information Option Set

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.option_set`\
> **Menu:** Settings > Technical > Custom Information > Option Sets\
> **Actor:** user in group _Settings_ (`base.group_system`)

## Pre-Condition

- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Data:** The options to group exist in **Options**.
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Option Sets** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Name of the option set.
   - **Code** _(required)_: Short code of the option set.
   - **Active**: Checked by default. Clear it to archive the option set.
4. Open the **Options** tab, click **Add a line** and select the options in the dialog
   that opens:
   - **Name**: Label of the option.
   - **Code**: Code of the option.
5. Optionally, open the **Note** tab and fill in **Note**.
6. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
