# Create Data Requirement Package

> **Module:** `ssi_data_requirement_mixin_operating_unit`\
> **Extends:** `ssi_data_requirement_mixin` — model `data_requirement_package`, aksi `01-create`

## Additional Fields

When this module is installed, the create form gains one field after **Company**:

- **Operating Unit**: The operating unit of the data requirement package. It is filled
  with the default operating unit of the user, can be changed and is not required. Only
  visible to users in the group `operating_unit.group_multi_operating_unit`.

## Modified — Record Visibility

- Users in the data ownership group _Data Requirement Package_ — _Operating Unit_ can
  see and change the data requirement packages whose **Operating Unit** is one of their
  allowed operating units. This is added to the records they already reach through their
  other data ownership groups (record rules of different groups are combined). The group
  _Company_ implies it.
