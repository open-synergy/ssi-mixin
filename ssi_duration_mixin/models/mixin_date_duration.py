# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class MixinDateDuration(models.AbstractModel):
    """
    Abstract mixin that adds configurable ``date_start`` and ``date_end`` date
    fields (using ``DateCallable`` for dynamic attribute passing) with a
    constraint that ensures ``date_end >= date_start``.

    Field labels, required flags, readonly flags, and state-based
    ``states`` dictionaries are all driven by class-level attributes, so
    subclasses can fully customise the behaviour without re-declaring the
    fields.
    """

    _name = "mixin.date_duration"
    _description = "Date Duration Mixin"
    _date_start_required = True
    _date_end_required = True
    _date_start_readonly = False
    _date_end_readonly = False
    _date_start_string = "Date Start"
    _date_end_string = "Date End"
    _date_start_states_list = []
    _date_start_states_required = []
    _date_start_states_readonly = []
    _date_end_states_list = []
    _date_end_states_required = []
    _date_end_states_readonly = []

    @api.model
    def _get_date_start_required(self):
        """Return the ``required`` flag of the ``date_start`` field.

        Passed as the callable ``required`` attribute of ``date_start``.
        Extension point: set ``_date_start_required`` on the inheriting model
        or override this method.

        :return: boolean
        """
        return self._date_start_required

    @api.model
    def _get_date_start_readonly(self):
        """Return the ``readonly`` flag of the ``date_start`` field.

        Passed as the callable ``readonly`` attribute of ``date_start``.
        Extension point: set ``_date_start_readonly`` on the inheriting model
        or override this method.

        :return: boolean
        """
        return self._date_start_readonly

    @api.model
    def _get_date_end_required(self):
        """Return the ``required`` flag of the ``date_end`` field.

        Passed as the callable ``required`` attribute of ``date_end``.
        Extension point: set ``_date_end_required`` on the inheriting model
        or override this method.

        :return: boolean
        """
        return self._date_end_required

    @api.model
    def _get_date_end_readonly(self):
        """Return the ``readonly`` flag of the ``date_end`` field.

        Passed as the callable ``readonly`` attribute of ``date_end``.
        Extension point: set ``_date_end_readonly`` on the inheriting model
        or override this method.

        :return: boolean
        """
        return self._date_end_readonly

    @api.model
    def _get_date_start_string(self):
        """Return the label of the ``date_start`` field.

        Passed as the callable ``string`` attribute of ``date_start``.
        Extension point: set ``_date_start_string`` on the inheriting model
        or override this method.

        :return: string
        """
        return self._date_start_string

    @api.model
    def _get_date_end_string(self):
        """Return the label of the ``date_end`` field.

        Passed as the callable ``string`` attribute of ``date_end``.
        Extension point: set ``_date_end_string`` on the inheriting model
        or override this method.

        :return: string
        """
        return self._date_end_string

    @api.model
    def _get_date_start_state(self):
        """Build the ``states`` dictionary of the ``date_start`` field.

        Only states listed in ``_date_start_states_list`` become keys. A state
        also listed in ``_date_start_states_required`` or
        ``_date_start_states_readonly`` gets the negation of
        ``_date_start_required`` or ``_date_start_readonly`` respectively;
        those two lists must be subsets of ``_date_start_states_list``.

        :return: dict mapping state name to a list of
            ``(attribute, boolean)`` tuples
        """
        result = {}
        if self._date_start_states_list:
            for state in self._date_start_states_list:
                result.update({state: []})

            if self._date_start_states_required:
                for state in self._date_start_states_required:
                    result[state].append(("required", not self._date_start_required))

            if self._date_start_states_readonly:
                for state in self._date_start_states_readonly:
                    result[state].append(("readonly", not self._date_start_readonly))
        return result

    @api.model
    def _get_date_end_state(self):
        """Build the ``states`` dictionary of the ``date_end`` field.

        Only states listed in ``_date_end_states_list`` become keys. A state
        also listed in ``_date_end_states_required`` or
        ``_date_end_states_readonly`` gets the negation of
        ``_date_end_required`` or ``_date_end_readonly`` respectively;
        those two lists must be subsets of ``_date_end_states_list``.

        :return: dict mapping state name to a list of
            ``(attribute, boolean)`` tuples
        """
        result = {}
        if self._date_end_states_list:
            for state in self._date_end_states_list:
                result.update({state: []})

            if self._date_end_states_required:
                for state in self._date_end_states_required:
                    result[state].append(("required", not self._date_end_required))

            if self._date_end_states_readonly:
                for state in self._date_end_states_readonly:
                    result[state].append(("readonly", not self._date_end_readonly))
        return result

    date_start = fields.DateCallable(
        string=_get_date_start_string,
        required=_get_date_start_required,
        readonly=_get_date_start_readonly,
        states=_get_date_start_state,
    )
    date_end = fields.DateCallable(
        string=_get_date_end_string,
        required=_get_date_end_required,
        readonly=_get_date_end_readonly,
        states=_get_date_end_state,
    )

    @api.constrains("date_start", "date_end")
    def _check_date_start_end(self):
        """Reject a record whose ``date_end`` is earlier than ``date_start``.

        The check is skipped when either date is empty.

        :raises UserError: if ``date_end`` is earlier than ``date_start``
        """
        for record in self:
            if record.date_start and record.date_end:
                strWarning = _("Date end must be greater than date start")
                if record.date_end < record.date_start:
                    raise UserError(strWarning)
