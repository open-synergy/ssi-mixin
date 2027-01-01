# Create Data Requirement Package Type

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package_type`\
> **Menu:** Data Requirement > Configuration > Data Requirement Package > Types\
> **Actor:** user in group _Data Requirement Package Type_

## Pre-Condition

- **Data:** At least one data requirement type exists.
- **Access:** User is in group _Data Requirement Package Type_ (menu) and _Data
  Requirement Type_ (create and change the records).

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement Package > Types**
   menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Name of the record.
   - **Code** _(required)_: Unique short code, or `/` for none.
4. Open the **Details** tab, click **Add a line** and fill in each row:
   - **Data Requirement Type** _(required)_: Data type the package asks for.
   - **Sequence**: Drag the handle to set the order of the rows.
5. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
