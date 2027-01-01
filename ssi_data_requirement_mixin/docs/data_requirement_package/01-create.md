# Create Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _User_\
> **State:** `—` → `draft`\
> **Inline Actions:** `action_reload_detail` (Reload Detail), `action_create_data_requirement`
> (Create Data Requirement)

## Pre-Condition

- **Data:** The partner, its contact and a package type with detail rows exist.
- **Access:** User is in group _Data Requirement Package_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Partner** _(required)_: Partner that owes the data.
   - **Contact** _(required)_: Contact of the partner.
   - **Type** _(required)_: Data requirement package type.
   - **Upload URL**: Link where the partner uploads the data.
   - **Date** _(required)_: Request date.
   - **Duration**: With **Date** it proposes the **Commitment Date**.
   - **Commitment Date** _(required)_: Date the data is due.
   - **Title** _(required)_: Short description of the package.
4. Click **Save**.
5. Open the **Details** tab and click **Reload Detail** to fill the rows from the
   package type. In edit mode, rows can also be added with **Add a line**, filling in
   each row:
   - **Data Requirement Type** _(required)_: Data type being asked for.
   - **# Data**: Existing requirement of the same partner and type.
6. Click **Create Data Requirement** to create a requirement for every row without **#
   Data**.

## Post-Condition

- A new record is saved in **Draft** status, numbered **/**.
- Every row has a requirement and **Data Requirement Status** is **In Progress**.
