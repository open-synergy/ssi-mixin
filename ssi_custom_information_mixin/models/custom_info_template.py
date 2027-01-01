# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools.safe_eval import test_python_expr


class CustomInfoTemplate(models.Model):
    """
    Master-data model representing a set of custom information properties that
    can be applied to the records of one referenced model.

    The template carries the property lines (``detail_ids``) and the condition
    that decides which template fits a given record. A template name is unique
    per referenced model.
    """

    _description = "Custom information template"
    _name = "custom_info.template"
    _order = "model_id, sequence, name, id"

    DEFAULT_PYTHON_CODE = """# Available variables:
#  - env: Odoo Environment on which the action is triggered.
#  - document: record on which the action is triggered; may be void."""

    name = fields.Char(required=True, translate=True)
    model_id = fields.Many2one(
        string="Referenced Model",
        comodel_name="ir.model",
        ondelete="cascade",
        index=True,
        required=True,
    )
    model = fields.Char(
        related="model_id.model",
        index=True,
        store=True,
    )

    @api.model
    def _default_company_id(self):
        """Return the default company of a new template.

        :return: the ``res.company`` record for this model
        """
        return self.env["res.company"]._company_default_get("custom_info.template")

    company_id = fields.Many2one(
        string="Company",
        comodel_name="res.company",
        default=lambda self: self._default_company_id(),
    )
    sequence = fields.Integer(
        default=1,
        required=True,
    )
    active = fields.Boolean(
        default=True,
    )
    note = fields.Text(
        string="Note",
    )
    computation_method = fields.Selection(
        string="Computation Method",
        selection=[
            ("use_domain", "Domain"),
            ("use_python", "Python Code"),
        ],
        default="use_python",
        required=True,
    )
    domain = fields.Char(
        string="Domain",
    )
    python_code = fields.Text(
        string="Python Code",
        default=DEFAULT_PYTHON_CODE
        + "\n#  - result: Return result, the value is boolean.",
        copy=True,
    )
    detail_ids = fields.One2many(
        string="Details",
        comodel_name="custom_info.template_detail",
        inverse_name="template_id",
    )

    def name_get(self):
        """Display the template as ``[model] name``.

        :return: list of ``(id, display name)`` tuples
        """
        result = []
        for record in self:
            name = "[{}] {}".format(record.model, record.name)
            result.append((record.id, name))
        return result

    @api.constrains(
        "python_code",
    )
    def _check_python_code(self):
        """Reject templates whose ``python_code`` is not valid Python.

        :raises ValidationError: when the code cannot be compiled
        """
        for action in self.sudo().filtered("python_code"):
            msg = test_python_expr(expr=action.python_code.strip(), mode="exec")
            if msg:
                raise ValidationError(msg)

    @api.constrains(
        "name",
        "model_id",
    )
    def _check_template_name_model_unique(self):
        """Reject a second template with the same name for the same model.

        :raises ValidationError: when the condition method returns False
        """
        for document in self.sudo():
            if not document._check_template_name_model_unique_condition():
                error_message = (
                    _(
                        """
Context: Save custom information template
Database ID: %s
Problem: Another template with that name exists for that model.
Solution: Use another name or edit the existing template.
"""
                    )
                    % (document.id,)
                )
                raise ValidationError(error_message)

    def _check_template_name_model_unique_condition(self):
        """Tell whether the template name is unique for its model.

        Archived templates count. The untranslated name is compared, which
        is the value stored in the database column.

        :return: True when no other template has the same name and model
        """
        self.ensure_one()
        template = self.with_context(lang=None, active_test=False)
        criteria = [
            ("name", "=", template.name),
            ("model_id", "=", template.model_id.id),
            ("id", "!=", template.id),
        ]
        return not template.search_count(criteria)
