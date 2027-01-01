# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


class MixinAccountMove(models.AbstractModel):
    """
    Base mixin for creating, posting, and deleting ``account.move`` (journal
    entries) from transactional models.

    Concrete models mix this in and configure behaviour through class-level
    attribute names (e.g. ``_journal_id_field_name``, ``_move_id_field_name``).
    The mixin delegates all read/write of actual field values via ``getattr``
    so it never depends on a specific field being present on the inheriting
    class.
    """

    _name = "mixin.account_move"
    _description = "Accounting Entry Header Mixin"

    _journal_id_field_name = "journal_id"
    _move_id_field_name = "move_id"
    _accounting_date_field_name = "date"
    _currency_id_field_name = "currency_id"
    _company_currency_id_field_name = "company_currency_id"
    _number_field_name = "name"

    # Tax computation
    _tax_lines_field_name = False
    _tax_on_self = False
    _tax_source_recordset_field_name = False
    _price_unit_field_name = False
    _quantity_field_name = False

    def _create_standard_move(self):
        """Create the journal entry of this record and link it.

        The ``account.move`` is created without balance validation, then stored
        in the field named by ``_move_id_field_name``.
        """
        self.ensure_one()
        Move = self.env["account.move"]
        move = Move.with_context(check_move_validity=False).create(
            self._prepare_standard_move()
        )
        self.write(
            {
                self._move_id_field_name: move.id,
            }
        )

    def _post_standard_move(self):
        """Post the journal entry linked to this record."""
        self.ensure_one()
        move = getattr(self, self._move_id_field_name)
        move.action_post()

    def _prepare_standard_move(self):
        """Build the ``account.move`` values for this record.

        Extension point: override to add values to the journal entry header.

        :return: dict of ``account.move`` values
        """
        self.ensure_one()
        return {
            "name": self._get_standard_accounting_entry_number(),
            "journal_id": getattr(self, self._journal_id_field_name).id,
            "date": getattr(self, self._accounting_date_field_name),
        }

    def _get_standard_accounting_entry_number(self):
        """Return the number to use as the journal entry name.

        :return: value of the ``_number_field_name`` field, or ``"/"`` when that
            field is not configured or does not exist
        """
        result = "/"
        if self._number_field_name and hasattr(self, self._number_field_name):
            result = getattr(self, self._number_field_name)
        return result

    def _delete_standard_move(self):
        """Unlink, cancel, and delete the journal entry of this record.

        The link field is cleared before the ``account.move`` is cancelled and
        force-deleted.

        :return: ``True`` when there is no journal entry, otherwise ``None``
        """
        self.ensure_one()
        move = getattr(self, self._move_id_field_name)

        if not move:
            return True

        self.write(
            {
                self._move_id_field_name: False,
            }
        )
        move.button_cancel()
        move.with_context(force_delete=True).unlink()

    def _get_standard_tax_lines(self):
        """Return the tax lines of this record.

        :return: recordset held by ``_tax_lines_field_name``, or ``False`` when
            that field is not configured or does not exist
        """
        self.ensure_one()
        result = False
        if self._tax_lines_field_name and hasattr(self, self._tax_lines_field_name):
            result = getattr(self, self._tax_lines_field_name)
        return result

    def _recompute_standard_tax(self):
        """Replace the tax lines of this record with freshly computed ones.

        The existing tax lines are deleted and the new ones are written to the
        ``tax_ids`` field.
        """
        self.ensure_one()

        tax_lines = self._get_standard_tax_lines()

        taxes_grouped = self._get_standard_tax_values()

        tax_lines.unlink()
        list_tax = []
        for tax in taxes_grouped.values():
            list_tax.append((0, 0, tax))
        self.write({"tax_ids": list_tax})

    def _get_standard_tax_values(self):
        """Return the grouped tax values of this record.

        Taxes are taken from the record itself when ``_tax_on_self`` is set (the
        inheriting model must then provide ``_get_standard_tax_on_self``),
        otherwise from the source recordset.

        :return: dict of tax line values keyed by tax grouping key
        """
        self.ensure_one()
        tax_grouped = {}

        if self._tax_on_self:
            tax_grouped = self._get_standard_tax_on_self()
        else:
            tax_grouped = self._get_standard_tax_on_recordset()
        return tax_grouped

    def _get_standard_tax_on_recordset(self):
        """Compute and group the taxes of the source lines of this record.

        The source lines are read from ``_tax_source_recordset_field_name``. The
        quantity defaults to 1.0 when no quantity field is available.

        :return: dict of tax line values keyed by tax grouping key
        """
        self.ensure_one()
        cur = getattr(self, self._currency_id_field_name)
        round_curr = cur.round
        recordset = getattr(self, self._tax_source_recordset_field_name)
        tax_grouped = {}
        for record in recordset:
            price_unit = getattr(record, self._price_unit_field_name)
            if self._quantity_field_name and hasattr(record, self._quantity_field_name):
                quantity = getattr(record, self._quantity_field_name)
            else:
                quantity = 1.0
            taxes = record.tax_ids.compute_all(price_unit, cur, quantity)["taxes"]
            for tax in taxes:
                val = self._prepare_standard_tax_line_values(record, tax)
                key = self._get_standard_tax_grouping_key(val)

                if key not in tax_grouped:
                    tax_grouped[key] = val
                    tax_grouped[key]["base_amount"] = round_curr(val["base_amount"])
                else:
                    tax_grouped[key]["tax_amount"] += val["tax_amount"]
                    tax_grouped[key]["base_amount"] += round_curr(val["base_amount"])
        return tax_grouped

    def _get_standard_tax_grouping_key(self, tax_line):
        """Build the key used to merge tax lines.

        Extension point: override to group by additional values.

        :param tax_line: dict of tax line values
        :return: string made of the tax, account, and analytic account IDs
        """
        self.ensure_one()
        return (
            str(tax_line["tax_id"])
            + "-"
            + str(tax_line["account_id"])
            + "-"
            + str(tax_line["analytic_account_id"])
        )

    def _prepare_standard_tax_line_values(self, record, tax):
        """Build the tax line values for one computed tax of a source line.

        Extension point: override to add values to the tax line.

        :param record: source line the tax is computed from
        :param tax: dict of one tax returned by ``account.tax.compute_all``
        :return: dict of tax line values
        """
        self.ensure_one()
        vals = {
            "name": tax["name"],
            "tax_id": tax["id"],
            "tax_amount": tax["amount"],
            "base_amount": tax["base"],
            "manual": False,
            "account_id": tax["account_id"],
            "analytic_account_id": record.analytic_account_id.id,
        }
        return vals
