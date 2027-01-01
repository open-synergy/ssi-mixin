# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class MixinTransactionAccountMoveWithField(models.AbstractModel):
    """
    Combines ``mixin.account_move`` with ``mixin.transaction`` and adds the
    concrete Odoo fields required to store a journal entry on a transactional
    record (``journal_id``, ``account_id``, ``analytic_account_id``,
    ``move_id``, ``move_line_id``, and a ``realized`` computed flag).
    """

    _name = "mixin.transaction_account_move_with_field"
    _description = "Accounting Entry Header Mixin - With Field"
    _inherit = [
        "mixin.account_move",
        "mixin.transaction",
    ]
    _journal_id_field_name = "journal_id"
    _move_id_field_name = "move_id"
    _currency_id_field_name = "currency_id"
    _company_currency_id_field_name = "company_currency_id"
    _number_field_name = "name"
    _type_id_field_name = "type_id"

    # Accounting
    currency_id = fields.Many2one(
        comodel_name="res.currency",
        string="Currency",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
    )
    journal_id = fields.Many2one(
        comodel_name="account.journal",
        string="Journal",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
    )
    analytic_account_id = fields.Many2one(
        comodel_name="account.analytic.account",
        string="Analytic Account",
        required=False,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
    )
    account_id = fields.Many2one(
        comodel_name="account.account",
        string="Account",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
    )
    move_id = fields.Many2one(comodel_name="account.move", string="Move", readonly=True)
    move_line_id = fields.Many2one(
        comodel_name="account.move.line", string="Move Line", readonly=True
    )
    realized = fields.Boolean(
        related="move_line_id.reconciled", string="Realized", store=True
    )
