# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, models

# Languages whose selection label copy is deferred until the end of the
# module loading process, per database name.
_PENDING_COPY_LANGS = {}


class IrTranslation(models.Model):
    _inherit = "ir.translation"

    # Extension of ``ir.translation``: copy the translation of selection
    # labels declared by a mixin module to the selection records of the
    # concrete models inheriting them (their xmlids stay in the module
    # that declared the value, but each concrete model has its own record).

    @api.model
    def _ssi_copy_inherited_selection_terms(self, langs):
        """Copy donor selection label translations to inheriting models.

        A target is an ``ir.model.fields.selection`` record without a
        translation in a language. A donor is a record declared in the
        same module (same xmlid module) with the same field name, value
        and source label that has a non-empty translation. Existing
        translations are never overwritten.

        :param langs: language codes to process (``en_US`` is ignored)
        :return: number of inserted translation rows
        """
        langs = [lang for lang in (langs or []) if lang != "en_US"]
        if not langs:
            return 0
        self.env.cr.execute(
            """
            INSERT INTO ir_translation
                (name, lang, res_id, src, type, value, module, state)
            SELECT DISTINCT ON (s.id, t.lang)
                t.name, t.lang, s.id, t.src, t.type, t.value,
                t.module, t.state
            FROM ir_translation t
            JOIN ir_model_fields_selection d
                ON t.type = 'model'
                AND t.name = 'ir.model.fields.selection,name'
                AND t.res_id = d.id
            JOIN ir_model_fields df ON df.id = d.field_id
            JOIN ir_model_data dmd
                ON dmd.model = 'ir.model.fields.selection'
                AND dmd.res_id = d.id
            JOIN ir_model_data smd
                ON smd.model = 'ir.model.fields.selection'
                AND smd.module = dmd.module
            JOIN ir_model_fields_selection s
                ON s.id = smd.res_id
                AND s.id != d.id
                AND s.value = d.value
                AND s.name = d.name
            JOIN ir_model_fields sf
                ON sf.id = s.field_id AND sf.name = df.name
            LEFT JOIN ir_model dm ON dm.id = df.model_id
            LEFT JOIN ir_model_data dmm
                ON dmm.model = 'ir.model'
                AND dmm.res_id = dm.id
                AND dmm.module = dmd.module
            WHERE t.lang IN %s
                AND t.value IS NOT NULL
                AND t.value != ''
            ORDER BY s.id, t.lang, (dmm.id IS NOT NULL) DESC, d.id
            ON CONFLICT DO NOTHING
            """,
            (tuple(langs),),
        )
        count = self.env.cr.rowcount
        if count:
            self.clear_caches()
            self.env["ir.model.fields.selection"].invalidate_cache(["name"])
        return count

    def _load_module_terms(self, modules, langs, overwrite=False):
        """Extend loading to copy mixin selection labels to concrete models.

        Runs after the standard loading. The ``modules`` argument is
        deliberately not used to filter: while a concrete module loads,
        it only lists itself, yet donor and target records belong to
        the mixin module.

        While the registry is not ready (module install/upgrade) the
        copy is only recorded, and ``_register_hook`` runs it once for
        the whole loading process. Otherwise it runs immediately.

        :param modules: names of the modules being loaded
        :param langs: language codes being loaded
        :param overwrite: standard overwrite flag, never applied to
            copied rows
        :return: result of the standard method
        """
        res = super()._load_module_terms(modules, langs, overwrite=overwrite)
        if self.pool.ready:
            self._ssi_copy_inherited_selection_terms(langs)
        else:
            pending = [lang for lang in (langs or []) if lang != "en_US"]
            if pending:
                dbname = self.env.cr.dbname
                _PENDING_COPY_LANGS.setdefault(dbname, set()).update(pending)
        return res

    def _register_hook(self):
        """Run the deferred selection label copy once per loading process.

        Called by the standard loading after all modules are loaded.
        When no copy is pending this is a no-op.

        :return: result of the standard method
        """
        res = super()._register_hook()
        langs = _PENDING_COPY_LANGS.pop(self.env.cr.dbname, None)
        if langs:
            self._ssi_copy_inherited_selection_terms(sorted(langs))
        return res
