# Create Data Requirement Type

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement_type`\
> **Menu:** Data Requirement > Configuration > Data Requirement > Types\
> **Actor:** user in group _Data Requirement Type_

## Pre-Condition

- **Access:** User is in group _Data Requirement Type_.

## Flow

1. Open the **Data Requirement > Configuration > Data Requirement > Types** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Name** _(required)_: Name of the record.
   - **Code** _(required)_: Unique short code, or `/` for none.
   - **Mode** _(required)_: How the data is submitted: **URL**, **Attachment** or **Free
     Text**.
   - **Category**: Category of the data type.
   - **Duration**: Used to propose the commitment date of a requirement.
   - **Instruction URL**: Link to the instructions for the partner.
   - **Text Template**: Tab shown for **Free Text**; default content of the data.
4. Click **Save**.

## Post-Condition

- A new record is saved and appears in the list.
