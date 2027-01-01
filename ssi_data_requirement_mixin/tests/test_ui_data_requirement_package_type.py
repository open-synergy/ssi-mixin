# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiDataRequirementPackageType(HttpSavepointCase):
    """Tour tests for the package type instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the data type picked in the package type row."""
        super().setUpClass()
        cls.env["data_requirement_type"].create({"name": "TOUR PKGT Data", "code": "/"})

    def test_create(self):
        """Run the create tour.

        IK: docs/data_requirement_package_type/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_package_type_create",
            login="admin",
        )
