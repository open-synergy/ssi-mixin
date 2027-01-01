// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_data_requirement_mixin.data_requirement_package_type_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/data_requirement_package_type/01-create.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_package_type_create",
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
                content: "Open the Data Requirement Package Types menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_data_requirement_mixin.data_requirement_package_type_menu"]',
            },
            {
                content: "Data Requirement Package Types list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Data Requirement Package Types)",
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
                run: "text TOUR Package Type",
            },
            {
                content: "Fill in Code",
                trigger: ".o_field_widget[name='code']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR-Package-Type",
            },
            {
                content: "Open the Details tab",
                trigger: ".nav-link:contains(Details)",
            },
            {
                content: "Add a row",
                trigger:
                    ".o_field_x2many[name='detail_ids'] .o_field_x2many_list_row_add a",
            },
            {
                content: "Type the data type",
                trigger: ".o_selected_row .o_field_many2one[name='data_type_id'] input",
                run: "text TOUR PKGT Data",
            },
            {
                content: "Pick the data type",
                trigger:
                    ".ui-autocomplete:visible .ui-menu-item a:contains(TOUR PKGT Data)",
                in_modal: false,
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
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Package Type)",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
