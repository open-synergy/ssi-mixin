# Create Custom Information Template

> **Module:** `ssi_custom_information_mixin`\
> **Model:** `custom_info.template`\
> **Menu:** Settings > Technical > Custom Information > Templates\
> **Actor:** user in group _Settings_ (`base.group_system`)

## Pre-Condition

- **Config:** Developer mode is active (the **Technical** menu is visible).
- **Data:** The properties to add exist in **Properties**.
- **Access:** The user is in group _Settings_.

## Flow

1. Open the **Settings > Technical > Custom Information > Templates** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Name of the template. It must be unique for the **Referenced
     Model**, including archived templates.
   - **Referenced Model** _(required)_: Model the template applies to.
   - **Model**: Filled automatically from **Referenced Model**.
   - **Sequence** _(required)_: Order of the template within its model.
   - **Active**: Checked by default. Clear it to archive the template.
4. On the **Details** tab, click **Add a line** for each property:
   - **Sequence**: Drag the handle to order the lines.
   - **Property** _(required)_: Property to add. It can appear only once on the
     template.
   - **Category**: Optional grouping of the property.
5. On the **Computation** tab, set the condition of the template:
   - **Computation Method** _(required)_: **Domain** or **Python Code**.
   - **Domain**: Shown for **Domain**.
   - **Python Code**: Shown for **Python Code**; set `result` to True or False.
6. Optionally, open the **Note** tab and fill in the note.
7. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
