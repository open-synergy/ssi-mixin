# Create Custom Information Category

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.category`\
> **Menu:** Settings > Technical > Custom Information > Categories\
> **Actor:** user in group _Settings_ (`base.group_system`)

## Pre-Condition

- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Categories** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Name of the category.
   - **Code** _(required)_: Short code of the category.
   - **Active**: Checked by default. Clear it to archive the category.
   - **Sequence**: Order of the category in the list.
4. Optionally, open the **Note** tab and fill in **Note**.
5. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
