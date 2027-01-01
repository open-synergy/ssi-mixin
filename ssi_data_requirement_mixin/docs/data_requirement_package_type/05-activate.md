# Activate Data Requirement Package Type

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_package_type`\
> **Menu:** Data Requirement > Configuration > Data Requirement Package > Types\
> **Actor:** user in group _Data Requirement Package Type_\
> **Active:** `false` → `true`\
> **Requires:** `04-deactivate`

## Pre-Condition

- **Record:** The record is currently archived.
- **Access:** User is in group _Data Requirement Package Type_ (menu) and _Data
  Requirement Type_ (create and change the records).

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement Package > Types**
   menu.
2. Enable the **Archived** filter in the search bar.
3. Select the records to reactivate (check the checkbox).
4. Click **Actions** > **Unarchive**. **(14.0: "Action")**

## Post-Condition

- The records are restored and appear again in the default list.
