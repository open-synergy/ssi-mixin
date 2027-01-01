# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import _, api, fields, models
from odoo.exceptions import UserError
from odoo.tools.safe_eval import safe_eval

from odoo.addons.ssi_decorator import ssi_decorator


class MixinCustomInfo(models.AbstractModel):
    """
    Mixin that adds custom information to any model.

    A consumer model gets a template field and the list of custom values
    driven by the template lines. Set ``_custom_info_create_page`` to True to
    insert the custom information page into the form view.
    """

    _description = "Inheritable abstract model to add custom info in any model"
    _inherit = [
        "mixin.decorator",
    ]
    _name = "mixin.custom_info"

    _custom_info_create_page = False
    _custom_info_page_xpath = "//page[last()]"

    custom_info_template_id = fields.Many2one(
        string="Custom Information Template",
        comodel_name="custom_info.template",
        domain=lambda self: [("model", "=", self._name)],
    )
    custom_info_ids = fields.One2many(
        string="Custom Properties",
        comodel_name="custom_info.value",
        inverse_name="res_id",
        domain=lambda self: [("model", "=", self._name)],
        auto_join=True,
    )

    @ssi_decorator.insert_on_form_view()
    def _custom_info_insert_form_element(self, view_arch):
        """Insert the custom information page into the form view.

        :param view_arch: form view architecture being built
        :return: the view architecture, unchanged when the page is disabled
        """
        if self._custom_info_create_page:
            view_arch = self._add_view_element(
                view_arch=view_arch,
                qweb_template_xml_id="ssi_custom_information_mixin.custom_information_page",
                xpath=self._custom_info_page_xpath,
                position="after",
            )
        return view_arch

    def onchange(self, values, field_name, field_onchange):
        """Add the custom value subfields to the onchange specification.

        The web client does not request these subfields by itself.

        :param values: current form values
        :param field_name: changed field names
        :param field_onchange: onchange specification of the view
        :return: the result of the parent ``onchange``
        """
        x2many_field = "custom_info_ids"
        if x2many_field in field_onchange:
            subfields = getattr(self, x2many_field)._fields.keys()
            for subfield in subfields:
                field_onchange.setdefault(
                    "{}.{}".format(x2many_field, subfield),
                    "",
                )
        return super(MixinCustomInfo, self).onchange(
            values,
            field_name,
            field_onchange,
        )

    @api.onchange(
        "custom_info_template_id",
    )
    def onchange_custom_info_ids(self):
        """Add the template properties missing from the custom values.

        Values already filled in are kept.
        """
        values = self.custom_info_ids.filtered(lambda r: r.value)
        if self.custom_info_template_id:
            template = self.custom_info_template_id
            allowed_details = template.detail_ids
            to_remove_details = self.custom_info_ids.mapped("detail_id")
            to_add_details = allowed_details - to_remove_details
            for detail in to_add_details:
                newvalue = self.custom_info_ids.new(
                    {
                        "detail_id": detail.id,
                        "res_id": self.id,
                        "model": self._name,
                    }
                )
                values += newvalue
        self.custom_info_ids = values

    def _onchange_custom_info_template_id(self):
        """Run ``onchange_custom_info_ids``.

        Deprecated alias, kept for modules that call or override the old
        name.
        """
        return self.onchange_custom_info_ids()

    def action_reload_custom_info_template(self):
        """Reassign the matching template and reload the custom values."""
        for record in self:
            record.write(
                {
                    "custom_info_template_id": self._get_template_custom_info(),
                }
            )
            record._reload_custom_info()

    def action_reload_custom_info(self):
        """Reload the custom values from the current template."""
        for record in self:
            record._reload_custom_info()

    def _reload_custom_info(self):
        """Synchronize the custom values with the current template.

        Values of properties no longer on the template are deleted, missing ones
        are created. Without a template all values are deleted.
        """
        self.ensure_one()
        if self.custom_info_template_id:
            template = self.custom_info_template_id
            allowed_details = template.detail_ids
            self.custom_info_ids.filtered(
                lambda r: r.detail_id.id not in allowed_details.ids
            ).unlink()
            to_be_added = template.detail_ids - self.custom_info_ids.mapped("detail_id")
            for detail in to_be_added:
                self.custom_info_ids.create(
                    {
                        "detail_id": detail.id,
                        "res_id": self.id,
                        "model": self._name,
                    }
                )
        else:
            self.custom_info_ids.unlink()

    def unlink(self):
        """Remove linked custom info this way, as can't be handled
        automatically.
        """
        info_values = self.mapped("custom_info_ids")
        res = super(MixinCustomInfo, self).unlink()
        if res:
            info_values.unlink()
        return res

    def _get_custom_info_localdict(self):
        """Return the variables available to template Python code.

        :return: dict with ``env`` and ``document``
        """
        self.ensure_one()
        return {
            "env": self.env,
            "document": self,
        }

    def _evaluate_custom_info(self, template):
        """Tell whether a template applies to this record.

        :param template: ``custom_info.template`` record, may be empty
        :return: boolean result of the template computation method
        :raises UserError: when the evaluation fails
        """
        self.ensure_one()
        if not template:
            return False
        try:
            method_name = "_evaluate_custom_info_" + template.computation_method
            result = getattr(self, method_name)(template)
        except Exception as error:
            msg_err = _("Error evaluating conditions.\n %s") % error
            raise UserError(msg_err)
        return result

    def _evaluate_custom_info_use_python(self, template):
        """Evaluate the Python code of a template.

        :param template: ``custom_info.template`` record
        :return: the ``result`` variable set by the code
        :raises UserError: when the code fails or sets no ``result``
        """
        self.ensure_one()
        res = False
        localdict = self._get_custom_info_localdict()
        try:
            safe_eval(template.python_code, localdict, mode="exec", nocopy=True)
            res = localdict["result"]
        except Exception as error:
            raise UserError(_("Error evaluating conditions.\n %s") % error)
        return res

    def _evaluate_custom_info_use_domain(self, template):
        """Evaluate the domain of a template against this record.

        :param template: ``custom_info.template`` record
        :return: True when this record matches the domain
        """
        self.ensure_one()
        result = False
        domain = [("id", "=", self.id)] + safe_eval(template.domain, {})

        count_result = self.search_count(domain)
        if count_result > 0:
            result = True
        return result

    def _get_template_custom_info(self):
        """Find the first template that applies to this record.

        Templates of this model are evaluated by descending ``sequence``.

        :return: id of the template, or False when none applies
        """
        result = False
        obj_template = self.env["custom_info.template"]
        criteria = [
            ("model_id.model", "=", str(self._name)),
        ]
        templates = obj_template.search(
            criteria,
            order="sequence desc",
        )
        for template in templates:
            if self._evaluate_custom_info(template):
                result = template.id
                break
        return result
