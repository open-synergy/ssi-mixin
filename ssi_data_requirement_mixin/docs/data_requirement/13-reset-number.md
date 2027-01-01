# Reset Document Number of Data Requirement

> **Module:** `ssi_data_requirement_mixin`\
> **Model:** `data_requirement`\
> **Menu:** Data Requirement > Data Requirements\
> **Actor:** user in group _Data Requirement_ — _Validator_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Config:** An active `policy.template` for this model grants `manual_number_ok` for
  state `draft` to the actor's group.
- **Access:** User is in group _Data Requirement_ — _Validator_.

## Flow

1. Open the **Data Requirement > Data Requirements** menu.
2. Open the record.
3. Click the **Reset Document Number** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- The document number returns to **/**; the next number is generated again by the
  sequence.
