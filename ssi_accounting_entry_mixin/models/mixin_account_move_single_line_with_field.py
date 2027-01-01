# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class MixinAccountMoveSingleLineWithField(models.AbstractModel):
    """
    Extends ``mixin.account_move_single_line`` with concrete fields that link
    back to the source move line (``source_move_line_id``) and the resulting
    move line (``move_line_id``), together with convenience related fields for
    the source entry's move, partner, and date.
    """

    _name = "mixin.account_move_single_line_with_field"
    _description = "Accounting Move Single Line With Field Mixin"
    _inherit = [
        "mixin.account_move_single_line",
    ]

    source_move_line_id = fields.Many2one(
        string="Source Journal Item",
        comodel_name="account.move.line",
        readonly=True,
    )
    source_move_id = fields.Many2one(
        string="Source Journal Entry",
        comodel_name="account.move",
        related="source_move_line_id.move_id",
        store=True,
    )
    source_partner_id = fields.Many2one(
        string="Source Partner",
        comodel_name="res.partner",
        related="source_move_line_id.partner_id",
        store=True,
    )
    source_date = fields.Date(
        string="Source Date",
        related="source_move_line_id.date",
        store=True,
    )
    move_line_id = fields.Many2one(
        string="Journal Item",
        comodel_name="account.move.line",
        readonly=True,
    )
