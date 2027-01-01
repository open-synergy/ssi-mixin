# Delete Data Requirement Package

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package`\
> **Menu:** Data Requirement > Data Requirement Packages\
> **Actor:** user in group _Data Requirement Package_ — _User_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** Document number is still **/** (not yet generated).
- **Access:** User is in group _Data Requirement Package_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirement Packages** menu.
2. Select the records to delete (check the checkbox).
3. Click **Actions** > **Delete**. **(14.0: "Action")**
4. Click **Delete** to confirm. **(14.0: "OK")**

## Post-Condition

- The selected records are permanently removed.
