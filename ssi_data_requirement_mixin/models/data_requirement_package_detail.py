# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class DataRequirementPackageDetail(models.Model):
    """
    Child-line model for ``data_requirement_package`` that links a
    ``data_requirement`` record to its owning package and tracks basic
    fulfilment metadata.
    """

    _name = "data_requirement_package.detail"
    _description = "Data Requirement Package Detail"
    _order = "package_id, sequence"

    package_id = fields.Many2one(
        string="# Package",
        comodel_name="data_requirement_package",
        required=True,
        ondelete="cascade",
    )
    sequence = fields.Integer(
        string="Sequence",
        default=10,
        required=True,
    )
    type_id = fields.Many2one(
        string="Data Requirement Type",
        comodel_name="data_requirement_type",
        required=True,
        ondelete="restrict",
    )
    data_id = fields.Many2one(
        string="# Data",
        comodel_name="data_requirement",
        readonly=False,
        ondelete="cascade",
    )

    def name_get(self):
        """Return a readable label instead of ``model,id``."""
        result = []
        for record in self:
            name = "%s - %s" % (
                record.package_id.name or "/",
                record.type_id.name or "",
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
            ("package_id.name", operator, name),
            ("type_id.name", operator, name),
            ("type_id.code", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    def _create_data_requirement(self):
        """Create a data requirement and link it in ``data_id``."""
        self.ensure_one()
        data = self.env["data_requirement"].create(
            self._prepare_create_data_requirement()
        )
        self.write(
            {
                "data_id": data.id,
            }
        )

    def _prepare_create_data_requirement(self):
        """Build the ``data_requirement`` values for this package line.

        Extension point for glue modules.

        :return: dict of ``data_requirement`` values
        """
        self.ensure_one()
        package = self.package_id
        return {
            "package_id": package.id,
            "partner_id": package.partner_id.id,
            "contact_partner_id": package.contact_partner_id.id,
            "type_id": self.type_id.id,
            "mode": self.type_id.mode,
            "date": package.date,
            "duration_id": package.duration_id and package.duration_id.id or False,
            "date_commitment": package.date_commitment,
        }

    def _cleanup_data_requirement(self):
        """Unlink and delete the data requirement of this line."""
        self.ensure_one()
        data = self.data_id
        self.write(
            {
                "data_id": False,
            }
        )
        data.unlink()
