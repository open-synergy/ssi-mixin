# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from inspect import getmembers

from lxml import etree, html

from odoo import api, models


class MixinDecorator(models.AbstractModel):
    """
    View-decoration framework that allows methods on an Odoo model to
    declaratively inject XML fragments into form, tree, and search views.

    Methods decorated with the SSI decorator markers (``_insert_on_form_view``,
    ``_insert_on_tree_view``, ``_insert_on_search_view``) are discovered via
    introspection during ``fields_view_get`` and called in sequence to modify
    the view architecture before it is returned to the client.

    Concrete models inherit this mixin (and ``mixin.master_data`` or
    ``mixin.transaction``) and then add decorator-marked methods to
    programmatically extend views from other modules without writing XML
    ``inherit`` records.
    """

    _name = "mixin.decorator"
    _description = "SSI Decorator Mixin"

    @api.model
    def fields_view_get(
        self, view_id=None, view_type="form", toolbar=False, submenu=False
    ):
        """Let decorated model methods inject elements into the view.

        Overridden so that the ``insert_on_form_view``, ``insert_on_tree_view``
        and ``insert_on_search_view`` hooks modify the arch returned by the
        parent method, which is then post-processed again so that injected
        nodes get their field definitions and access rules.

        :param view_id: database id of the requested view, or ``None``
        :param view_type: ``form``, ``tree``, ``search`` or another view type
        :param toolbar: forwarded to the parent method
        :param submenu: forwarded to the parent method
        :return: the view description dict with updated ``arch`` and ``fields``
        """
        result = super().fields_view_get(
            view_id=view_id, view_type=view_type, toolbar=toolbar, submenu=submenu
        )
        View = self.env["ir.ui.view"]

        view_arch = etree.XML(result["arch"])

        if view_type == "form":
            view_arch = self._run_insert_on_form_view(view_arch)
        elif view_type == "search":
            view_arch = self._run_insert_on_search_view(view_arch)
        elif view_type == "tree":
            view_arch = self._run_insert_on_tree_view(view_arch)

        if view_id and result.get("base_model", self._name) != self._name:
            View = View.with_context(base_model_name=result["base_model"])
        new_arch, new_fields = View.postprocess_and_fields(view_arch, self._name)
        result["arch"] = new_arch
        new_fields.update(result["fields"])
        result["fields"] = new_fields

        return result

    @api.model
    def _run_insert_on_tree_view(self, view_arch):
        """Run every ``_insert_on_tree_view`` hook of this model on the arch.

        Hooks are the class members carrying that attribute, collected with
        ``getmembers`` and therefore run in method name order.

        :param view_arch: root element of the tree view
        :return: the arch returned by the last hook, or ``view_arch`` itself
        """
        cls = type(self)
        methods = []
        for _attr, func in getmembers(cls):
            if self.is_api_model_decorator(func, "_insert_on_tree_view"):
                methods.append(func)
        if methods:
            view_arch = self.run_decorator_field_view_get_method(methods, view_arch)
        return view_arch

    @api.model
    def _run_insert_on_search_view(self, view_arch):
        """Run every ``_insert_on_search_view`` hook of this model on the arch.

        Hooks are the class members carrying that attribute, collected with
        ``getmembers`` and therefore run in method name order.

        :param view_arch: root element of the search view
        :return: the arch returned by the last hook, or ``view_arch`` itself
        """
        cls = type(self)
        methods = []
        for _attr, func in getmembers(cls):
            if self.is_api_model_decorator(func, "_insert_on_search_view"):
                methods.append(func)
        if methods:
            view_arch = self.run_decorator_field_view_get_method(methods, view_arch)
        return view_arch

    @api.model
    def _run_insert_on_form_view(self, view_arch):
        """Run every ``_insert_on_form_view`` hook of this model on the arch.

        Hooks are the class members carrying that attribute, collected with
        ``getmembers`` and therefore run in method name order.

        :param view_arch: root element of the form view
        :return: the arch returned by the last hook, or ``view_arch`` itself
        """
        cls = type(self)
        methods = []
        for _attr, func in getmembers(cls):
            if self.is_api_model_decorator(func, "_insert_on_form_view"):
                methods.append(func)
        if methods:
            view_arch = self.run_decorator_field_view_get_method(methods, view_arch)
        return view_arch

    def is_decorator(self, func, decorator):
        """Tell whether ``func`` carries the ``decorator`` attribute.

        :param func: class member to inspect
        :param decorator: marker attribute name, e.g. ``_pre_confirm_check``
        :return: ``True`` if ``func`` is callable and has that attribute
        """
        self.ensure_one()
        return callable(func) and hasattr(func, decorator)

    def run_decorator_method(self, methods):
        """Call each hook method on this record without arguments.

        Methods run in the order of the given list and their return values
        are ignored.

        :param methods: functions whose names are resolved on ``self``
        """
        self.ensure_one()
        for method_name in methods:
            getattr(self, method_name.__name__)()

    def is_api_model_decorator(self, func, decorator):
        """Tell whether ``func`` carries the ``decorator`` attribute.

        Same predicate as ``is_decorator`` without requiring a single record,
        for use from model-level methods.

        :param func: class member to inspect
        :param decorator: marker attribute name
        :return: ``True`` if ``func`` is callable and has that attribute
        """
        return callable(func) and hasattr(func, decorator)

    def run_decorator_field_view_get_method(self, methods, view_arch):
        """Chain view hooks, feeding each one the arch of the previous one.

        Methods run in the order of the given list.

        :param methods: functions whose names are resolved on ``self``
        :param view_arch: root element of the view
        :return: the arch returned by the last method
        """
        for method_name in methods:
            view_arch = getattr(self, method_name.__name__)(view_arch)
        return view_arch

    @api.model
    def _add_view_element(
        self, view_arch, qweb_template_xml_id, xpath, position="after", order=False
    ):
        """Insert a rendered QWeb template next to the first xpath match.

        :param view_arch: root element of the view, modified in place
        :param qweb_template_xml_id: XML id of the template to render
        :param xpath: expression locating the anchor node
        :param position: ``after``, ``before`` or ``inside`` the anchor node
        :param order: value of the ``order`` attribute set on each inserted
            element; not set when falsy
        :return: ``view_arch``, unchanged when ``xpath`` matches nothing
        """
        additional_element = self.env["ir.qweb"]._render(qweb_template_xml_id)
        if len(view_arch.xpath(xpath)) == 0:
            return view_arch
        node_xpath = view_arch.xpath(xpath)[0]
        for frag in html.fragments_fromstring(additional_element):
            if order:
                frag.set("order", str(order))
            if position == "after":
                node_xpath.addnext(frag)
            elif position == "before":
                node_xpath.addprevious(frag)
            elif position == "inside":
                node_xpath.insert(0, frag)
        return view_arch
