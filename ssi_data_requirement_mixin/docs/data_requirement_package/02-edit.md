# Edit Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _User_\
> **Requires:** `01-create`\
> **Inline Actions:** `action_reload_detail` (Reload Detail), `action_create_data_requirement`
> (Create Data Requirement)

## Pre-Condition

- **Record:** Status is **Draft**.
- **Access:** User is in group _Data Requirement Package_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Find and open the record to edit.
3. Click the **Edit** button. **(14.0)**
4. Change the fields described in `01-create`. On the **Details** tab, rows can be added
   with **Add a line**:
   - **Data Requirement Type** _(required)_: Data type being asked for.
   - **# Data**: Existing requirement of the same partner and type.
5. Click **Save**.
6. After changing **Type**, click **Reload Detail** on the **Details** tab to rebuild
   the rows from the package type.
7. Click **Create Data Requirement** to create a requirement for every row without **#
   Data**.

## Post-Condition

- The record is updated with the new values.
