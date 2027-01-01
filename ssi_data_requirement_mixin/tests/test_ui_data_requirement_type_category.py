# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiDataRequirementTypeCategory(HttpSavepointCase):
    """Tour tests for the data requirement type category instructions."""

    def test_create(self):
        """Run the create tour.

        IK: docs/data_requirement_type_category/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_type_category_create",
            login="admin",
        )
