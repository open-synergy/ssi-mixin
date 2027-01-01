# Copyright 2023 OpenSynergy Indonesia
# Copyright 2023 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import base64

from pytz import timezone

from odoo import models, tools
from odoo.tools.float_utils import float_compare


class MixinLocaldict(models.AbstractModel):
    """
    Mixin that provides a standard ``_get_default_localdict`` method which
    assembles a safe-eval context dictionary (``env``, ``document``,
    ``time``, ``datetime``, ``dateutil``, ``timezone``, ``float_compare``,
    ``b64encode``, ``b64decode``) ready for use in computed fields or
    Python-code configuration fields.
    """

    _name = "mixin.localdict"
    _description = "Mixin for Object With Localdict"

    def _get_default_localdict(self):
        """Return the default ``safe_eval`` localdict for this record.

        The dictionary holds ``env``, ``document`` (this record),
        ``time``, ``datetime``, ``dateutil``, ``timezone`` (the
        ``pytz.timezone`` function), ``float_compare``, ``b64encode``
        and ``b64decode``.

        Extension point: override and update the result of ``super``
        to expose more names to the evaluated Python code.

        :return: dict of names available to the evaluated code
        :raises ValueError: if ``self`` is not a single record
        """
        self.ensure_one()
        return {
            "env": self.env,
            "document": self,
            "time": tools.safe_eval.time,
            "datetime": tools.safe_eval.datetime,
            "dateutil": tools.safe_eval.dateutil,
            "timezone": timezone,
            "float_compare": float_compare,
            "b64encode": base64.b64encode,
            "b64decode": base64.b64decode,
        }
