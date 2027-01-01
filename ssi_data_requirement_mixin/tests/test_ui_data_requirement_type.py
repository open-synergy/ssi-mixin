# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiDataRequirementType(HttpSavepointCase):
    """Tour tests for the data requirement type instructions."""

    def test_create(self):
        """Run the create tour.

        IK: docs/data_requirement_type/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_type_create",
            login="admin",
        )
