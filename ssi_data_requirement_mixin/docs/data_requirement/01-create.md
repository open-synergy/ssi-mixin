# Create Data Requirement

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement`\
> **Menu:** Data Requirement > Data Requirements\
> **Actor:** user in group _Data Requirement_ — _User_\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** The partner, its contact and a data requirement type exist.
- **Access:** User is in group _Data Requirement_ — _User_.

## Flow

1. Open the **Data Requirement > Data Requirements** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the fields:
   - **Partner** _(required)_: Partner that owes the data.
   - **Contact** _(required)_: Contact of the partner.
   - **Type** _(required)_: Data requirement type. It fills **Title**, **Duration** and
     **Instruction URL**.
   - **Date** _(required)_: Request date, today by default.
   - **Duration**: With **Date** it proposes the **Commitment Date**.
   - **Commitment Date** _(required)_: Date the data is due.
   - **Title** _(required)_: Short description of the requirement.
   - **Mode** _(required)_: **URL**, **Attachment** or **Free Text**.
   - **URL**, **Attachment** or the **Data** tab: The submitted data, according to
     **Mode**.
4. Click **Save**.

## Post-Condition

- A new record is saved in **Draft** status, numbered **/**.
