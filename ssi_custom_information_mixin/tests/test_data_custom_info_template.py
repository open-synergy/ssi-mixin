# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import tagged

from odoo.addons.odoo_yaml_test import YamlTransactionCase


@tagged("post_install", "-at_install")
class TestDataCustomInfoTemplate(YamlTransactionCase):
    """Test custom information templates and their property lines."""

    def test_data_custom_info_template(self):
        """Run the template uniqueness and display name scenarios."""
        self.run_yaml_scenario("test_data_custom_info_template.yaml")

    def _create_template(self, name, sequence=1):
        """Create a template for ``res.partner``.

        :param name: template name
        :param sequence: template sequence
        :return: the new ``custom_info.template``
        """
        return self.env["custom_info.template"].create(
            {
                "name": name,
                "model_id": self.env.ref("base.model_res_partner").id,
                "sequence": sequence,
            }
        )

    def _create_line(self, template, name, code, sequence=1):
        """Create a property and add it to a template.

        :param template: ``custom_info.template`` receiving the line
        :param name: property name
        :param code: property code
        :param sequence: line sequence
        :return: the new ``custom_info.template_detail``
        """
        prop = self.env["custom_info.property"].create(
            {"name": name, "code": code, "field_type": "str"}
        )
        return self.env["custom_info.template_detail"].create(
            {
                "template_id": template.id,
                "property_id": prop.id,
                "sequence": sequence,
            }
        )

    def test_template_detail_name_search(self):
        """Find a property line by property name and template name.

        P1: asserts the return value of ``name_search`` (L-01).
        """
        template = self._create_template("Alpha Template")
        line = self._create_line(template, "Color", "P-COLOR")
        model = self.env["custom_info.template_detail"]
        for term in ("Color", "Alpha Template", "P-COLOR"):
            ids = [res[0] for res in model.name_search(term)]
            self.assertIn(line.id, ids, term)
        self.assertFalse(model.name_search("no-such-line"))

    def test_template_detail_sequence_order(self):
        """Order the property lines of a template by ``sequence``.

        P3: asserts the order of one2many lines (L-06).
        """
        template = self._create_template("Ordered Template")
        self._create_line(template, "Color", "P-COLOR", sequence=20)
        self._create_line(template, "Size", "P-SIZE", sequence=10)
        template.invalidate_cache()
        self.assertEqual(template.detail_ids.mapped("sequence"), [10, 20])

    def test_template_sequence_order(self):
        """Order templates of the same model by ``sequence``.

        P3: asserts the order of search results (L-06).
        """
        second = self._create_template("A Template", sequence=2)
        first = self._create_template("B Template", sequence=1)
        found = self.env["custom_info.template"].search([("model", "=", "res.partner")])
        ordered = [rec for rec in found if rec in first + second]
        self.assertEqual(ordered, [first, second])
