// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_data_requirement_mixin.data_requirement_type_category_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/data_requirement_type_category/01-create.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_type_category_create",
        {test: true, url: "/web"},
        [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Data Requirement app",
                trigger:
                    '.o_app[data-menu-xmlid="ssi_data_requirement_mixin.menu_root_data_requirement"]',
            },
            {
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_data_requirement_mixin.menu_data_requirement_configuration"]',
            },
            {
                content: "Open the Data Requirement Type Categories menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_data_requirement_mixin.data_requirement_type_category_menu"]',
            },
            {
                content: "Data Requirement Type Categories list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Data Requirement Type Categories)",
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
                content: "Fill in Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR Category",
            },
            {
                content: "Fill in Code",
                trigger: ".o_field_widget[name='code']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR-Category",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Record name is shown",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Category)",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
