// Copyright 2027 OpenSynergy Indonesia
// Copyright 2027 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_custom_information_mixin.custom_info_property_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/custom_info.property/01-create.md
    // The Technical menu is only rendered in developer mode. The level-3
    // "Custom Information" menu is a dropdown header, so it has no step.
    tour.register(
        "ssi_custom_information_mixin_custom_info_property_create",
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
                content: "Open the Properties menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_custom_information_mixin.custom_info_property_menu"]',
            },
            {
                content: "Properties list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Custom Information Properties)",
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
                run: "text TOUR Property",
            },
            {
                content: "Fill in Code",
                trigger: ".o_field_widget[name='code']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOURPROP",
            },
            {
                content: "Choose the Selection field type",
                trigger: "select.o_field_widget[name='field_type']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text Selection",
            },
            {
                content: "Search Option Set",
                trigger: ".o_field_many2one[name='option_set_id'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR Fixture Set",
            },
            {
                content: "Pick Option Set",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR Fixture Set)",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                extra_trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR Property)",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
