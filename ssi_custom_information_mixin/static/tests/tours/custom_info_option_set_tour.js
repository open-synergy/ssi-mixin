// Copyright 2027 OpenSynergy Indonesia
// Copyright 2027 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_custom_information_mixin.custom_info_option_set_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/custom_info.option_set/01-create.md
    // The Technical menu is only rendered in developer mode. The level-3
    // "Custom Information" menu is a dropdown header, so it has no step.
    tour.register(
        "ssi_custom_information_mixin_custom_info_option_set_create",
        {test: true, url: "/web?debug=1"},
        [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the Settings app",
                trigger: '.o_app[data-menu-xmlid="base.menu_administration"]',
            },
            {
                content: "Open the Technical menu",
                trigger: '.o_menu_sections [data-menu-xmlid="base.menu_custom"]',
            },
            {
                content: "Open the Option Sets menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_custom_information_mixin.custom_info_option_set_menu"]',
            },
            {
                content: "Option Sets list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Custom Information Option Sets)",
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
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Fill in Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR Option Set",
            },
            {
                content: "Fill in Code",
                trigger: ".o_field_widget[name='code']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOURSET",
            },
            {
                content: "Open the Options tab",
                trigger: ".o_notebook .nav-link:contains(Options)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Click Add a line",
                trigger:
                    ".o_field_widget[name='option_ids'] .o_field_x2many_list_row_add a",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Select the option",
                trigger: ".o_data_row:contains(TOUR Fixture Option) .o_data_cell:first",
            },
            {
                content: "The option is listed on the form",
                trigger:
                    ".o_field_widget[name='option_ids'] .o_data_row:contains(TOUR Fixture Option)",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                extra_trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Option Set)",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
