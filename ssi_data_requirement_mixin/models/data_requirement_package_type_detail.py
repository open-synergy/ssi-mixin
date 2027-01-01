# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class DataRequirementPackageTypeDetail(models.Model):
    """
    Child-line model for ``data_requirement_package_type`` that defines the
    ordered list of ``data_requirement_type`` records expected within a
    package of that type.
    """

    _name = "data_requirement_package_type.detail"
    _description = "Data Requirement Package Type - Detail"
    _order = "type_id, sequence"

    type_id = fields.Many2one(
        string="Data Requirement Package Type",
        comodel_name="data_requirement_package_type",
        required=True,
        ondelete="cascade",
    )
    sequence = fields.Integer(
        string="Sequence",
        default=10,
        required=True,
    )
    data_type_id = fields.Many2one(
        string="Data Requirement Type",
        comodel_name="data_requirement_type",
        required=True,
        ondelete="restrict",
    )

    def name_get(self):
        """Return a readable label instead of ``model,id``."""
        result = []
        for record in self:
            name = "%s - %s" % (
                record.type_id.name or "/",
                record.data_type_id.name or "",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name="", args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search the fields that make up the display name.

        Empty names and negative operators use the standard search.

        :param name: text typed by the user
        :param args: additional search domain
        :param operator: search operator
        :param limit: maximum number of results
        :param name_get_uid: user used for access rights
        :return: matching record ids
        """
        if not name or operator in expression.NEGATIVE_TERM_OPERATORS:
            return super()._name_search(
                name,
                args=args,
                operator=operator,
                limit=limit,
                name_get_uid=name_get_uid,
            )
        domain = [
            "|",
            "|",
            ("type_id.name", operator, name),
            ("data_type_id.name", operator, name),
            ("data_type_id.code", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    def _create_package_detail(self, data_package):
        """Create the package line generated from this type line.

        :param data_package: ``data_requirement_package`` record
        """
        self.env["data_requirement_package.detail"].create(
            self._prepare_create_package_detail(data_package)
        )

    def _prepare_create_package_detail(self, data_package):
        """Build the ``data_requirement_package.detail`` values.

        Extension point for glue modules.

        :param data_package: ``data_requirement_package`` record
        :return: dict of detail values
        """
        self.ensure_one()
        return {
            "package_id": data_package.id,
            "type_id": self.data_type_id.id,
        }
