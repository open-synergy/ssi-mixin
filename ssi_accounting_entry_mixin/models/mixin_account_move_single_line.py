# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class MixinAccountMoveSingleLine(models.AbstractModel):
    """
    Mixin that creates a single ``account.move.line`` inside an existing
    ``account.move``.

    Like ``mixin.account_move_double_line``, all source-field names are
    configured via class-level attributes so the mixin adapts to any model.
    The ``_normal_amount`` attribute controls whether a positive amount
    becomes a debit (``'debit'``) or credit (``'credit'``) entry.
    """

    _name = "mixin.account_move_single_line"
    _description = "Accounting Move Single Line Mixin"

    _move_id_field_name = "move_id"
    _account_id_field_name = "account_id"
    _partner_id_field_name = False
    _analytic_account_id_field_name = False
    _label_field_name = False
    _product_id_field_name = False
    _uom_id_field_name = False
    _quantity_field_name = False
    _price_unit_field_name = False
    _currency_id_field_name = "currency_id"
    _company_currency_id_field_name = "company_currency_id"
    _amount_currency_field_name = "amount"
    _company_id_field_name = "company_id"
    _date_field_name = "date"

    _need_date_due = False
    _date_due_field_name = "date_due"

    _normal_amount = "debit"

    def _create_standard_ml(self):
        """Create the journal item of this record.

        The item is created without balance validation. No field of this record
        is written.

        :return: the new ``account.move.line`` record
        """
        self.ensure_one()
        ML = self.env["account.move.line"]
        ml = ML.with_context(check_move_validity=False).create(
            self._prepare_standard_ml()
        )
        return ml

    def _prepare_standard_ml(self):
        """Build the ``account.move.line`` values for this record.

        Extension point: override to add values to the journal item.

        :return: dict of ``account.move.line`` values
        """
        self.ensure_one()
        debit, credit, amount_currency = self._get_standard_amount()
        partner = self._get_standard_partner()
        aa = self._get_standard_aa()
        move = self._get_standard_move()
        label = self._get_standard_label()
        date_due = self._get_standard_date_due()
        product = self._get_standard_product()
        uom = self._get_standard_uom()
        quantity = self._get_standard_quantity()
        price_unit = self._get_standard_price_unit()
        return {
            "move_id": move.id,
            "product_id": product and product.id or False,
            "product_uom_id": uom and uom.id or False,
            "quantity": quantity,
            "price_unit": price_unit,
            "name": label,
            "account_id": getattr(self, self._account_id_field_name).id,
            "debit": debit,
            "credit": credit,
            "currency_id": getattr(self, self._currency_id_field_name).id,
            "amount_currency": amount_currency,
            "partner_id": partner and partner.id or False,
            "analytic_account_id": aa and aa.id or False,
            "date_maturity": date_due,
        }

    def _get_standard_move(self):
        """Return the journal entry the journal item belongs to.

        :return: ``account.move`` held by ``_move_id_field_name``
        """
        self.ensure_one()
        move = getattr(self, self._move_id_field_name)
        return move

    def _get_standard_product(self):
        """Return the product of the journal item.

        :return: value of the field named by ``_product_id_field_name``, or
            ``False`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = False
        if self._product_id_field_name and hasattr(self, self._product_id_field_name):
            result = getattr(self, self._product_id_field_name)
        return result

    def _get_standard_partner(self):
        """Return the partner of the journal item.

        :return: value of the field named by ``_partner_id_field_name``, or
            ``False`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = False
        if self._partner_id_field_name and hasattr(self, self._partner_id_field_name):
            result = getattr(self, self._partner_id_field_name)
        return result

    def _get_standard_uom(self):
        """Return the unit of measure of the journal item.

        :return: value of the field named by ``_uom_id_field_name``, or
            ``False`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = False
        if self._uom_id_field_name and hasattr(self, self._uom_id_field_name):
            result = getattr(self, self._uom_id_field_name)
        return result

    def _get_standard_quantity(self):
        """Return the quantity of the journal item.

        :return: value of the field named by ``_quantity_field_name``, or
            ``0.0`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = 0.0
        if self._quantity_field_name and hasattr(self, self._quantity_field_name):
            result = getattr(self, self._quantity_field_name)
        return result

    def _get_standard_price_unit(self):
        """Return the unit price of the journal item.

        :return: value of the field named by ``_price_unit_field_name``, or
            ``0.0`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = 0.0
        if self._price_unit_field_name and hasattr(self, self._price_unit_field_name):
            result = getattr(self, self._price_unit_field_name)
        return result

    def _get_standard_label(self):
        """Return the label of the journal item.

        :return: value of the field named by ``_label_field_name``, or
            ``False`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = False
        if self._label_field_name and hasattr(self, self._label_field_name):
            result = getattr(self, self._label_field_name)
        return result

    def _get_standard_date_due(self):
        """Return the due date of the journal item.

        A date is only returned when ``_need_date_due`` is set. When the field
        named by ``_date_due_field_name`` gives nothing, the field named by
        ``_accounting_date_field_name`` is read; the inheriting model has to
        define that attribute.

        :return: due date, or ``False`` when no due date is needed
        """
        self.ensure_one()
        result = False

        if not self._need_date_due:
            return result

        if self._date_due_field_name and hasattr(self, self._date_due_field_name):
            result = getattr(self, self._date_due_field_name)

        if self._need_date_due and not result:
            result = getattr(self, self._accounting_date_field_name)
        return result

    def _get_standard_aa(self):
        """Return the analytic account of the journal item.

        :return: value of the field named by ``_analytic_account_id_field_name``, or
            ``False`` when it is not configured or does not exist
        """
        self.ensure_one()
        result = False
        if self._analytic_account_id_field_name and hasattr(
            self, self._analytic_account_id_field_name
        ):
            result = getattr(self, self._analytic_account_id_field_name)
        return result

    def _get_standard_amount(self):
        """Compute the debit, credit, and currency amount of the journal item.

        The absolute amount is converted to the company currency.
        ``_normal_amount`` decides the side of a positive amount; a negative
        amount is booked on the opposite side. With a ``"credit"`` normal amount
        the sign of the currency amount is inverted.

        :return: tuple of debit, credit, and amount in currency
        """
        self.ensure_one()
        debit = credit = amount = 0.0
        amount_currency = getattr(self, self._amount_currency_field_name)
        currency = getattr(self, self._currency_id_field_name)
        company_currency = getattr(self, self._company_currency_id_field_name)
        getattr(self, self._company_id_field_name)
        getattr(self, self._date_field_name)

        amount = currency.compute(
            abs(amount_currency),
            company_currency,
        )

        if self._normal_amount == "debit" and amount_currency > 0:
            debit = amount
        elif self._normal_amount == "debit" and amount_currency < 0:
            credit = amount
        elif self._normal_amount == "credit" and amount_currency > 0:
            credit = amount
            amount_currency *= -1
        elif self._normal_amount == "credit" and amount_currency < 0:
            debit = amount
            amount_currency *= -1

        return debit, credit, amount_currency
