# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
#
# Migration: 14.0.3.2.3 -> 14.0.3.3.0
#
# Changes: the uniqueness of custom_info.template (name, model) and
#          custom_info.template_detail (template, property) is now enforced
#          by @api.constrains instead of _sql_constraints, so violations
#          raise a readable ValidationError. Removing the Python definition
#          does not drop the physical constraints on an installed database,
#          so they are dropped here.

from openupgradelib import openupgrade


@openupgrade.migrate()
def migrate(env, version):
    """Drop the obsolete unique SQL constraints of the template models.

    :param env: the migration environment
    :param version: the version being migrated from (unused)
    :return: nothing; alters ``custom_info_template`` and
        ``custom_info_template_detail``
    """
    openupgrade.delete_sql_constraint_safely(
        env,
        "ssi_custom_information_mixin",
        "custom_info_template",
        "name_model",
    )
    openupgrade.delete_sql_constraint_safely(
        env,
        "ssi_custom_information_mixin",
        "custom_info_template_detail",
        "template_property",
    )
