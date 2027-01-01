# Create Custom Information Property

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.property`\
> **Menu:** Settings > Technical > Custom Information > Properties\
> **Actor:** user in group _Settings_ (`base.group_system`)

## Pre-Condition

- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Data:** For **Selection** types, the option set exists in **Option Sets**.
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Properties** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Name of the property.
   - **Code** _(required)_: Short code of the property.
   - **Active**: Checked by default. Clear it to archive the property.
   - **Field Type** _(required)_: Data type of the values. Defaults to **Text**.
   - **Option Set**: Shown and required only when **Field Type** is **Selection** or
     **Multiple Selection**.
   - **Options**: Read-only, taken from the **Option Set**.
4. Optionally, open the **Note** tab and fill in **Note**.
5. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
