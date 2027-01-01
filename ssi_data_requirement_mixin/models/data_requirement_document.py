# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class DataRequirementDocument(models.Model):  # pylint: disable=too-few-public-methods
    """Link between any document and a data requirement raised for it."""

    _name = "data_requirement.document"
    _description = "Data Requirement Document Link"

    res_model = fields.Char(
        string="Related Document Model",
        index=True,
        required=True,
    )
    res_id = fields.Integer(
        string="Related Document ID",
        index=True,
        required=True,
    )
    data_requirement_id = fields.Many2one(
        string="Data Requirement",
        comodel_name="data_requirement",
        required=True,
        ondelete="cascade",
    )

    def name_get(self):
        """Return a readable label instead of ``model,id``."""
        result = []
        for record in self:
            name = "%s - %s,%s" % (
                record.data_requirement_id.name or "/",
                record.res_model or "",
                record.res_id,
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
            ("data_requirement_id.name", operator, name),
            ("data_requirement_id.title", operator, name),
            ("res_model", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
