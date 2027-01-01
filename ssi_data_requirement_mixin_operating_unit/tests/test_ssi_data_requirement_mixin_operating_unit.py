# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSsiDataRequirementMixinOperatingUnit(YamlTransactionCase):
    """Operating unit storage on data requirements and their packages."""

    def test_ssi_data_requirement_mixin_operating_unit(self):
        """Run the operating unit propagation YAML scenarios."""
        self.run_yaml_scenario(
            "test_data_ssi_data_requirement_mixin_operating_unit.yaml"
        )
