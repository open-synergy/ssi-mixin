# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class DataRequirementConfigurator(models.Model):
    """
    Child record that links a specific ``data_requirement_package`` to an
    ``ir.model``, defining which data requirements apply to records of that
    model. Used as the backing storage for
    ``mixin.data_requirement_configurator``.
    """

    _name = "data_requirement_configurator"
    _description = "Data Requirement Configurator"

    model_id = fields.Many2one(
        string="Document Type",
        comodel_name="ir.model",
        index=True,
        readonly=False,
        default=lambda self: self._default_model_id(),
    )
    model_name = fields.Char(
        related="model_id.model",
        index=True,
        store=True,
        readonly=False,
    )
    object_id = fields.Many2oneReference(
        string="Document ID",
        index=True,
        required=True,
        readonly=False,
        model_field="model_name",
    )
    type_id = fields.Many2one(
        string="Data Requirement Type",
        comodel_name="data_requirement_type",
        required=True,
    )
    title = fields.Char(
        string="Title",
    )

    def name_get(self):
        """Return a readable label instead of ``model,id``."""
        result = []
        for record in self:
            name = "%s - %s" % (
                record.model_id.name or "/",
                record.title or record.type_id.name or "",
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
            "|",
            ("title", operator, name),
            ("type_id.name", operator, name),
            ("type_id.code", operator, name),
            ("model_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    @api.model
    def _default_model_id(self):
        """Return the ``ir.model`` named by the ``model`` context key.

        :return: ``ir.model`` recordset, or ``False``
        """
        model = False
        obj_ir_model = self.env["ir.model"]
        model_name = self.env.context.get("model", False)
        if model_name:
            criteria = [("model", "=", model_name)]
            model = obj_ir_model.search(criteria)
        return model
