# Edit Data Requirement Package Type

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package_type`\
> **Menu:** Data Requirement > Configuration > Data Requirement Package > Types\
> **Actor:** user in group _Data Requirement Package Type_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record exists.
- **Access:** User is in group _Data Requirement Package Type_ (menu) and _Data
  Requirement Type_ (create and change the records).

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement Package > Types**
   menu.
2. Find and open the record to edit.
3. Click the **Edit** button. **(14.0)**
4. Change the fields described in `01-create`.
5. On the **Details** tab, click **Add a line** to add a row, or change the existing
   rows:
   - **Data Requirement Type** _(required)_: Data type the package asks for.
   - **Sequence**: Drag the handle to set the order of the rows.
6. Click **Save**.

## Post-Condition

- The record is updated with the new values.
