// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_data_requirement_mixin_operating_unit.data_requirement_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/data_requirement/01-create.md (E1 delta -- Additional Fields)
        // Navigation (open menu -> Create) comes from the base IK
        // ssi_data_requirement_mixin/docs/data_requirement/01-create.md steps 1-2.
        // The tour stops at the added field: nothing is filled or saved.
        tour.register(
            "ssi_data_requirement_mixin_operating_unit_data_requirement_create",
            {test: true, url: "/web"},
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the Data Requirement app",
                    trigger:
                        '.o_app[data-menu-xmlid="ssi_data_requirement_mixin.menu_root_data_requirement"]',
                },
                {
                    content: "Open the Data Requirements menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_data_requirement_mixin.data_requirement_menu"]',
                    run: function (actions) {
                        $(".o_control_panel").addClass("oe_tour_stale");
                        actions.click();
                    },
                },
                {
                    content: "Data Requirements action is remounted",
                    trigger: ".o_control_panel:not(.oe_tour_stale)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Click Create",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Operating Unit field is shown on the form",
                    trigger:
                        ".o_form_view.o_form_editable .o_field_widget[name='operating_unit_id']",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        );
    }
);
