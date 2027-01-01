# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.3.9.3 -> 14.0.3.10.0
#
# Changes: Rename the XML ID of the add_data_requirement wizard ACL so the
#          existing record is reused and its empty group is overwritten by
#          the data requirement user group when the CSV file is loaded.

from openupgradelib import openupgrade

_XMLID_RENAMES = [
    (
        "ssi_data_requirement_mixin.access_add_data_requirement_all",
        "ssi_data_requirement_mixin.add_data_requirement_user_access",
    ),
]


@openupgrade.migrate()
def migrate(env, version):
    """Rename the wizard ACL XML ID before the security CSV is loaded.

    :param env: environment supplied by ``openupgradelib``
    :param version: installed module version
    """
    openupgrade.rename_xmlids(env.cr, _XMLID_RENAMES)
