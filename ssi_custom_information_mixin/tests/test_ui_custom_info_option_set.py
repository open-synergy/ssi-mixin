# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCustomInfoOptionSet(HttpSavepointCase):
    """Tour tests for the ``custom_info.option_set`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the option picked by the tour."""
        super().setUpClass()
        cls.env["custom_info.option"].create(
            {"name": "TOUR Fixture Option", "code": "TOURFOPT"}
        )

    def test_create(self):
        """Run the create tour for ``custom_info.option_set``.

        IK: docs/custom_info.option_set/01-create.md
        """
        self.start_tour(
            "/web?debug=1",
            "ssi_custom_information_mixin_custom_info_option_set_create",
            login="admin",
        )
