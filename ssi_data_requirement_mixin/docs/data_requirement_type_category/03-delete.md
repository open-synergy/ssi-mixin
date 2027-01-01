# Delete Data Requirement Type Category

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_type_category`\
> **Menu:** Data Requirement > Configuration > Data Requirement > Categories\
> **Actor:** user in group _Data Requirement Type Category_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** The record exists and is not used by other records.
- **Access:** User is in group _Data Requirement Type Category_ (menu) and _Data
  Requirement Type_ (create and change the records).

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement > Categories** menu.
2. Select the records to delete (check the checkbox).
3. Click **Actions** > **Delete**. **(14.0: "Action")**
4. Click **Delete** to confirm. **(14.0: "OK")**

## Post-Condition

- The selected records are removed.
