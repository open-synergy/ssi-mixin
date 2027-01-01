# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiDataRequirement(HttpSavepointCase):
    """Tour tests for the data requirement instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the master data and the documents used by the tours.

        ``base.user_admin`` is in the validator group, so it can run every
        tour. The documents belong to ``admin`` to pass the record rules.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.data_type = cls.env["data_requirement_type"].create(
            {"name": "TOUR DR Type", "code": "/"}
        )
        cls.partner = cls.env["res.partner"].create(
            {"name": "TOUR DR Partner", "is_company": True}
        )
        cls.contact = cls.env["res.partner"].create(
            {
                "name": "TOUR DR Contact",
                "parent_id": cls.partner.id,
                "type": "contact",
            }
        )
        cls._create_document("TOURDR/START")
        confirm = cls._create_document("TOURDR/CONFIRM")
        cls._run(confirm, "action_open")
        approve = cls._create_document("TOURDR/APPROVE")
        cls._run(approve, "action_open")
        cls._run(approve, "action_confirm")
        cls._create_document("TOURDR/CANCEL")
        cls.env["base.cancel_reason"].create(
            {"name": "TOUR DR Cancel Reason", "code": "TOURDR", "global_use": True}
        )

    @classmethod
    def _create_document(cls, name):
        """Create one draft data requirement.

        :param name: document number used by the tour to find the row
        :return: the new ``data_requirement``
        """
        return cls.env["data_requirement"].create(
            {
                "name": name,
                "title": name,
                "partner_id": cls.partner.id,
                "contact_partner_id": cls.contact.id,
                "type_id": cls.data_type.id,
                "date_commitment": "2030-01-15",
                "url": "https://example.com/tour",
                "user_id": cls.admin.id,
            }
        )

    @classmethod
    def _run(cls, document, method):
        """Run a transition as ``admin`` and drop the stale policy cache.

        :param document: the ``data_requirement`` to move
        :param method: transition method name
        """
        getattr(document.with_user(cls.admin), method)()
        document.invalidate_cache()

    def test_create(self):
        """Run the create tour.

        IK: docs/data_requirement/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_create",
            login="admin",
        )

    def test_start(self):
        """Run the start tour.

        IK: docs/data_requirement/07-start.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_start",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour.

        IK: docs/data_requirement/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour.

        IK: docs/data_requirement/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_approve",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour.

        IK: docs/data_requirement/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_cancel",
            login="admin",
        )
