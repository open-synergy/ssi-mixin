# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiDataRequirementPackage(HttpSavepointCase):
    """Tour test for the Operating Unit field of the package."""

    @classmethod
    def setUpClass(cls):
        """Grant ``admin`` the groups the create form needs.

        The Operating Unit field is only rendered for members of
        ``operating_unit.group_multi_operating_unit``. The base user group
        gives the menu and the Create button.
        """
        super().setUpClass()
        admin = cls.env.ref("base.user_admin")
        admin.write(
            {
                "groups_id": [
                    (4, cls.env.ref("operating_unit.group_multi_operating_unit").id),
                    (
                        4,
                        cls.env.ref(
                            "ssi_data_requirement_mixin.data_requirement_package_user_group"
                        ).id,
                    ),
                ]
            }
        )

    def test_create(self):
        """Run the create tour.

        IK: docs/data_requirement_package/01-create.md
        Navigation: ssi_data_requirement_mixin IK 01-create.
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_operating_unit_data_requirement_package_create",
            login="admin",
        )
