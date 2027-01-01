# Create Custom Information Option

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.option`\
> **Menu:** Settings > Technical > Custom Information > Options\
> **Actor:** user in group _Settings_ (`base.group_system`)

## Pre-Condition

- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Options** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Label of the option shown to users.
   - **Code** _(required)_: Short code of the option.
   - **Active**: Checked by default. Clear it to archive the option.
4. Optionally, open the **Note** tab and fill in **Note**.
5. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
