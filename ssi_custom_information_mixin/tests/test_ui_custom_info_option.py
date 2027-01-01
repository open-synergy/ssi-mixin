# Copyright 2027 OpenSynergy Indonesia
# Copyright 2027 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCustomInfoOption(HttpSavepointCase):
    """Tour tests for the ``custom_info.option`` work instructions."""

    def test_create(self):
        """Run the create tour for ``custom_info.option``.

        IK: docs/custom_info.option/01-create.md
        """
        self.start_tour(
            "/web?debug=1",
            "ssi_custom_information_mixin_custom_info_option_create",
            login="admin",
        )
