// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_data_requirement_mixin.data_requirement_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/data_requirement/01-create.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_create",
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
                content: "Type the Partner",
                trigger: ".o_field_many2one[name='partner_id'] input",
                run: "text TOUR DR Partner",
            },
            {
                content: "Pick the Partner",
                trigger:
                    ".ui-autocomplete:visible .ui-menu-item a:contains(TOUR DR Partner)",
                in_modal: false,
            },
            {
                content: "Type the Contact",
                trigger: ".o_field_many2one[name='contact_partner_id'] input",
                run: "text TOUR DR Contact",
            },
            {
                content: "Pick the Contact",
                trigger:
                    ".ui-autocomplete:visible .ui-menu-item a:contains(TOUR DR Contact)",
                in_modal: false,
            },
            {
                content: "Type the Type",
                trigger: ".o_field_many2one[name='type_id'] input",
                run: "text TOUR DR Type",
            },
            {
                content: "Pick the Type",
                trigger:
                    ".ui-autocomplete:visible .ui-menu-item a:contains(TOUR DR Type)",
                in_modal: false,
            },
            {
                content: "Fill in Commitment Date",
                trigger: ".o_field_widget[name='date_commitment'] input",
                run: "text 01/15/2030",
            },
            {
                content: "Fill in Title",
                trigger: ".o_field_widget[name='title']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR DR Created",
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
                content: "Status is Draft",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );

    // IK: docs/data_requirement/04-confirm.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_confirm",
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
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURDR/CONFIRM) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Confirm button",
                trigger: ".o_statusbar_buttons button[name='action_confirm']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Waiting for Approval",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='confirm'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );

    // IK: docs/data_requirement/05-approve.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_approve",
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
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURDR/APPROVE) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Approve button",
                trigger: ".o_statusbar_buttons button[name='action_approve_approval']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Done",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='done'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );

    // IK: docs/data_requirement/07-start.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_start",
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
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURDR/START) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Start button",
                trigger: ".o_statusbar_buttons button[name='action_open']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is In Progress",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='open'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );

    // IK: docs/data_requirement/10-cancel.md
    tour.register(
        "ssi_data_requirement_mixin_data_requirement_cancel",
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
                content: "Open the record",
                trigger: ".o_data_row:contains(TOURDR/CANCEL) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Cancel button",
                trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Select the cancellation reason",
                trigger:
                    ".o_field_widget[name='cancel_reason_id'] .o_radio_item label:contains(TOUR DR Cancel Reason)",
            },
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Cancelled",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
