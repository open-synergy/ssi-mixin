# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCustomInfoCategory(HttpSavepointCase):
    """Tour tests for the ``custom_info.category`` work instructions."""

    def test_create(self):
        """Run the create tour for ``custom_info.category``.

        IK: docs/custom_info.category/01-create.md
        """
        self.start_tour(
            "/web?debug=1",
            "ssi_custom_information_mixin_custom_info_category_create",
            login="admin",
        )
