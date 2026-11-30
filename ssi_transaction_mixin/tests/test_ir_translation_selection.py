# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged

LANG = "id_ID"
TRANS_NAME = "ir.model.fields.selection,name"


@tagged("post_install", "-at_install")
class TestIrTranslationSelection(YamlTransactionCase):
    """Test copying of mixin selection translations to concrete models."""

    def setUp(self):
        """Prepare donor and target selection records for ``draft``.

        Pure Python -- trigger P1 (L-01: the returned value of
        ``get_field_selection`` is discarded by ``action: call``).
        """
        super().setUp()
        self.env["res.lang"]._activate_lang(LANG)
        self.translation = self.env["ir.translation"]
        self.donor = self.env.ref(
            "ssi_transaction_mixin.selection__mixin_transaction__state__draft"
        )
        self.donor_label = "Draft-ID-Donor"
        self._set_translation(self.donor, self.donor_label)
        self.target = self._get_target()
        self.model_name = self.target.field_id.model

    def _get_target(self):
        """Find another ``draft`` state selection in this module.

        :return: ``ir.model.fields.selection`` record of a model other
            than ``mixin.transaction``
        """
        data = self.env["ir.model.data"].search(
            [
                ("module", "=", "ssi_transaction_mixin"),
                ("model", "=", "ir.model.fields.selection"),
                ("res_id", "!=", self.donor.id),
            ]
        )
        selections = self.env["ir.model.fields.selection"].browse(data.mapped("res_id"))
        target = selections.filtered(
            lambda r: r.field_id.name == "state"
            and r.value == "draft"
            and r.field_id.model != "mixin.transaction"
        )[:1]
        self.assertTrue(target, "No target selection record found")
        return target

    def _find_translation(self, record, lang=LANG):
        """Return translation rows of a selection record in the test lang.

        :param record: ``ir.model.fields.selection`` record
        :param lang: language code
        :return: ``ir.translation`` recordset
        """
        return self.translation.search(
            [
                ("name", "=", TRANS_NAME),
                ("res_id", "=", record.id),
                ("lang", "=", lang),
            ]
        )

    def _set_translation(self, record, value, lang=LANG):
        """Create or update the translation of a selection record.

        :param record: ``ir.model.fields.selection`` record
        :param value: translated label
        :param lang: language code
        """
        existing = self._find_translation(record, lang)
        if existing:
            existing.write({"value": value})
        else:
            self.translation.create(
                {
                    "name": TRANS_NAME,
                    "res_id": record.id,
                    "lang": lang,
                    "type": "model",
                    "src": record.name,
                    "value": value,
                    "state": "translated",
                }
            )

    def _label(self, lang=LANG):
        """Return the translated label of ``draft`` on the target model.

        :param lang: language code
        :return: label string
        """
        self.env["ir.model.fields.selection"].invalidate_cache()
        selection = self.translation.with_context(lang=lang).get_field_selection(
            self.model_name, "state"
        )
        return dict(selection)["draft"]

    def test_01_copy_to_target(self):
        """Donor translation is copied to a target without one.

        Calls the copy helper directly so the module ``.po`` file is not
        reloaded first. Pure Python -- trigger P1 (L-01).
        """
        self._find_translation(self.target).unlink()
        self.translation._ssi_copy_inherited_selection_terms([LANG])
        self.assertEqual(self._label(), self.donor_label)

    def test_02_existing_translation_kept(self):
        """An existing target translation is never overwritten.

        Pure Python -- trigger P1 (L-01).
        """
        self._set_translation(self.target, "X-Manual")
        self.translation._ssi_copy_inherited_selection_terms([LANG])
        self.assertEqual(self._label(), "X-Manual")

    def test_03_different_source_not_copied(self):
        """A target whose source label differs gets no donor translation.

        Pure Python -- trigger P1 (L-01).
        """
        self._find_translation(self.target).unlink()
        self.env.cr.execute(
            "UPDATE ir_model_fields_selection SET name = %s WHERE id = %s",
            ("Other Label", self.target.id),
        )
        self.translation._ssi_copy_inherited_selection_terms([LANG])
        self.assertEqual(self._label(), "Other Label")

    def test_04_load_module_terms_hook(self):
        """The ``_load_module_terms`` override performs the copy.

        Uses a language without a ``.po`` file in this module, so only
        the override can fill the target. Pure Python -- trigger P1
        (L-01).
        """
        lang = "fr_FR"
        self.env["res.lang"]._activate_lang(lang)
        self._set_translation(self.donor, "Brouillon-Donor", lang)
        self._find_translation(self.target, lang).unlink()
        self.translation._load_module_terms(["ssi_transaction_mixin"], [lang])
        self.assertEqual(self._label(lang), "Brouillon-Donor")
