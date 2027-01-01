// Copyright 2027 OpenSynergy Indonesia
// Copyright 2027 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_custom_information_mixin.custom_info_template_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/custom_info.template/01-create.md
    // The Technical menu is only rendered in developer mode. The level-3
    // "Custom Information" menu is a dropdown header, so it has no step.
    tour.register(
        "ssi_custom_information_mixin_custom_info_template_create",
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
                content: "Open the Templates menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_custom_information_mixin.custom_info_template_menu"]',
            },
            {
                content: "Templates list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Custom Information Templates)",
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
                run: "text TOUR Template",
            },
            {
                content: "Search Referenced Model",
                trigger: ".o_field_many2one[name='model_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text Partner Title",
            },
            {
                content: "Pick Referenced Model",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(Partner Title)",
            },
            {
                content: "Open the Details tab",
                trigger: ".o_notebook .nav-link:contains(Details)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Click Add a line",
                trigger:
                    ".o_field_widget[name='detail_ids'] .o_field_x2many_list_row_add a",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Search Property",
                trigger: ".o_selected_row .o_field_many2one[name='property_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR Fixture Property",
            },
            {
                content: "Pick Property",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR Fixture Property)",
            },
            {
                content: "Open the Computation tab",
                trigger: ".o_notebook .nav-link:contains(Computation)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "The computation method is displayed",
                trigger: "select.o_field_widget[name='computation_method']",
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
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Template)",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
