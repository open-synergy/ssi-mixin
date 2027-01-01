# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestNameSearch(YamlTransactionCase):
    """Cover many2one searching of the four models without a ``name`` field."""

    def setUp(self):
        """Create a data type, a package type, a package and their lines."""
        super().setUp()
        self.data_type = self.env["data_requirement_type"].create(
            {"name": "Zebra Data Type", "code": "/"}
        )
        self.package_type = self.env["data_requirement_package_type"].create(
            {"name": "NS Package Type", "code": "/"}
        )
        self.type_detail = self.env["data_requirement_package_type.detail"].create(
            {"type_id": self.package_type.id, "data_type_id": self.data_type.id}
        )
        self.partner = self.env["res.partner"].create({"name": "NS Partner"})
        package = self.env["data_requirement_package"].create(
            {
                "partner_id": self.partner.id,
                "type_id": self.package_type.id,
                "date": "2026-01-01",
                "date_commitment": "2026-01-15",
            }
        )
        self.package_detail = self.env["data_requirement_package.detail"].create(
            {"package_id": package.id, "type_id": self.data_type.id}
        )

    def _search_ids(self, model, name):
        """Return the ids found by ``name_search``.

        :param model: model name to search
        :param name: text typed by the user
        :return: list of record ids
        """
        return [res[0] for res in self.env[model].name_search(name)]

    def test_search_detail_lines(self):
        """Find both detail line models by the data type name.

        P1 (L-01): ``name_search`` returns a list the YAML runner drops.
        """
        self.assertIn(
            self.type_detail.id,
            self._search_ids("data_requirement_package_type.detail", "Zebra"),
        )
        self.assertIn(
            self.package_detail.id,
            self._search_ids("data_requirement_package.detail", "Zebra"),
        )
        self.assertEqual(
            self._search_ids("data_requirement_package_type.detail", "tak-ada"),
            [],
        )

    def test_search_configurator_and_document(self):
        """Find a configurator by title and a link by its document model.

        P1 (L-01): ``name_search`` returns a list the YAML runner drops.
        """
        configurator = self.env["data_requirement_configurator"].create(
            {
                "model_id": self.env.ref("base.model_res_partner").id,
                "object_id": self.partner.id,
                "type_id": self.data_type.id,
                "title": "Quokka Title",
            }
        )
        data_requirement = self.env["data_requirement"].create(
            {
                "partner_id": self.partner.id,
                "type_id": self.data_type.id,
                "date_commitment": "2026-01-15",
            }
        )
        document = self.env["data_requirement.document"].create(
            {
                "res_model": "res.partner",
                "res_id": self.partner.id,
                "data_requirement_id": data_requirement.id,
            }
        )
        self.assertIn(
            configurator.id,
            self._search_ids("data_requirement_configurator", "Quokka"),
        )
        self.assertIn(
            document.id,
            self._search_ids("data_requirement.document", "res.partner"),
        )
        self.assertEqual(
            self._search_ids("data_requirement_configurator", "tak-ada"), []
        )
        self.assertEqual(self._search_ids("data_requirement.document", "tak-ada"), [])
