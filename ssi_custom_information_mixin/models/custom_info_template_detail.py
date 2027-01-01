# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.osv import expression


class CustomInfoTemplateDetail(models.Model):
    """
    Child record linking a ``custom_info.property`` to a
    ``custom_info.template``, optionally grouped by a
    ``custom_info.category``.

    A Python constraint prevents the same property from appearing more than
    once on a template.
    """

    _description = "Custom Information Template Detail"
    _name = "custom_info.template_detail"
    _order = "template_id, sequence, id"

    template_id = fields.Many2one(
        string="Template",
        comodel_name="custom_info.template",
        required=True,
        ondelete="cascade",
    )
    sequence = fields.Integer(
        string="Sequence",
        required=True,
        default=True,
    )
    property_id = fields.Many2one(
        string="Property",
        comodel_name="custom_info.property",
        required=True,
    )
    category_id = fields.Many2one(
        string="Category",
        comodel_name="custom_info.category",
    )

    def name_get(self):
        """Display the line as ``<template name> - <property name>``.

        :return: list of ``(id, display name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.template_id.name or "/",
                record.property_id.name or "",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search lines by template name, property name or property code.

        Empty terms and negative operators fall back to ``super()``.

        :param name: text typed by the user
        :param args: additional domain
        :param operator: comparison operator
        :param limit: maximum number of results
        :param name_get_uid: user used for the access rights check
        :return: ids of the matching records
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
            ("template_id.name", operator, name),
            ("property_id.name", operator, name),
            ("property_id.code", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    @api.constrains(
        "template_id",
        "property_id",
    )
    def _check_template_detail_property_unique(self):
        """Reject a property that appears twice on the same template.

        :raises ValidationError: when the condition method returns False
        """
        for document in self.sudo():
            if not document._check_template_detail_property_unique_condition():
                error_message = (
                    _(
                        """
Context: Save custom information template line
Database ID: %s
Problem: Another Property with that name exists for that Template.
Solution: Remove the duplicated property line.
"""
                    )
                    % (document.id,)
                )
                raise ValidationError(error_message)

    def _check_template_detail_property_unique_condition(self):
        """Tell whether the property appears only once on the template.

        :return: True when no other line has the same template and property
        """
        self.ensure_one()
        criteria = [
            ("template_id", "=", self.template_id.id),
            ("property_id", "=", self.property_id.id),
            ("id", "!=", self.id),
        ]
        return not self.with_context(active_test=False).search_count(criteria)
