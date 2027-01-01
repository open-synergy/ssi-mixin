# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiDataRequirementPackage(HttpSavepointCase):
    """Tour tests for the data requirement package instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the master data and the packages used by the tours.

        ``base.user_admin`` is in the validator group, so it can run every
        tour. The packages belong to ``admin`` to pass the record rules.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        data_type = cls.env["data_requirement_type"].create(
            {"name": "TOUR PK Data", "code": "/"}
        )
        cls.package_type = cls.env["data_requirement_package_type"].create(
            {
                "name": "TOUR PK Type",
                "code": "/",
                "detail_ids": [(0, 0, {"data_type_id": data_type.id})],
            }
        )
        cls.partner = cls.env["res.partner"].create(
            {"name": "TOUR PK Partner", "is_company": True}
        )
        cls.contact = cls.env["res.partner"].create(
            {
                "name": "TOUR PK Contact",
                "parent_id": cls.partner.id,
                "type": "contact",
            }
        )
        cls._create_package("TOURPK/CONFIRM")
        approve = cls._create_package("TOURPK/APPROVE")
        approve.with_user(cls.admin).action_confirm()
        approve.invalidate_cache()
        cls._create_package("TOURPK/CANCEL")
        cls.env["base.cancel_reason"].create(
            {"name": "TOUR PK Cancel Reason", "code": "TOURPK", "global_use": True}
        )

    @classmethod
    def _create_package(cls, name):
        """Create one draft package.

        :param name: document number used by the tour to find the row
        :return: the new ``data_requirement_package``
        """
        return cls.env["data_requirement_package"].create(
            {
                "name": name,
                "title": name,
                "partner_id": cls.partner.id,
                "contact_partner_id": cls.contact.id,
                "type_id": cls.package_type.id,
                "date": "2030-01-01",
                "date_commitment": "2030-01-15",
                "user_id": cls.admin.id,
            }
        )

    def test_create(self):
        """Run the create tour.

        IK: docs/data_requirement_package/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_package_create",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour.

        IK: docs/data_requirement_package/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_package_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour.

        IK: docs/data_requirement_package/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_package_approve",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour.

        IK: docs/data_requirement_package/10-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_data_requirement_mixin_data_requirement_package_cancel",
            login="admin",
        )
