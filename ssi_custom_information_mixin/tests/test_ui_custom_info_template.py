# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCustomInfoTemplate(HttpSavepointCase):
    """Tour tests for the ``custom_info.template`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the property picked by the tour."""
        super().setUpClass()
        cls.env["custom_info.property"].create(
            {"name": "TOUR Fixture Property", "code": "TOURFPROP", "field_type": "str"}
        )

    def test_create(self):
        """Run the create tour for ``custom_info.template``.

        IK: docs/custom_info.template/01-create.md
        """
        self.start_tour(
            "/web?debug=1",
            "ssi_custom_information_mixin_custom_info_template_create",
            login="admin",
        )
