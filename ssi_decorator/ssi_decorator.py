# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).


def attrsetter(attr, value):
    """Build a decorator that stores ``value`` on a method attribute.

    :param attr: name of the marker attribute to set
    :param value: value assigned to that attribute
    :return: a decorator returning the very same method
    """
    return lambda method: setattr(method, attr, value) or method


# CONFIRM
def pre_confirm_check(*args):
    """Set ``_pre_confirm_check``: raising check before confirm."""
    return attrsetter("_pre_confirm_check", args)


def post_confirm_check(*args):
    """Set ``_post_confirm_check``: raising check after confirm."""
    return attrsetter("_post_confirm_check", args)


def pre_confirm_action(*args):
    """Set ``_pre_confirm_action``: side effect before confirm."""
    return attrsetter("_pre_confirm_action", args)


def post_confirm_action(*args):
    """Set ``_post_confirm_action``: side effect after confirm."""
    return attrsetter("_post_confirm_action", args)


# APPROVE
def pre_approve_check(*args):
    """Set ``_pre_approve_check``: raising check before approve."""
    return attrsetter("_pre_approve_check", args)


def post_approve_check(*args):
    """Set ``_post_approve_check``: raising check after approve."""
    return attrsetter("_post_approve_check", args)


def pre_approve_action(*args):
    """Set ``_pre_approve_action``: side effect before approve."""
    return attrsetter("_pre_approve_action", args)


def post_approve_action(*args):
    """Set ``_post_approve_action``: side effect after approve."""
    return attrsetter("_post_approve_action", args)


# REJECT
def pre_reject_check(*args):
    """Set ``_pre_reject_check``: raising check before reject."""
    return attrsetter("_pre_reject_check", args)


def post_reject_check(*args):
    """Set ``_post_reject_check``: raising check after reject."""
    return attrsetter("_post_reject_check", args)


def pre_reject_action(*args):
    """Set ``_pre_reject_action``: side effect before reject."""
    return attrsetter("_pre_reject_action", args)


def post_reject_action(*args):
    """Set ``_post_reject_action``: side effect after reject."""
    return attrsetter("_post_reject_action", args)


# OPEN
def pre_open_check(*args):
    """Set ``_pre_open_check``: raising check before open."""
    return attrsetter("_pre_open_check", args)


def post_open_check(*args):
    """Set ``_post_open_check``: raising check after open."""
    return attrsetter("_post_open_check", args)


def pre_open_action(*args):
    """Set ``_pre_open_action``: side effect before open."""
    return attrsetter("_pre_open_action", args)


def post_open_action(*args):
    """Set ``_post_open_action``: side effect after open."""
    return attrsetter("_post_open_action", args)


# READY
def pre_ready_check(*args):
    """Set ``_pre_ready_check``: raising check before ready."""
    return attrsetter("_pre_ready_check", args)


def post_ready_check(*args):
    """Set ``_post_ready_check``: raising check after ready."""
    return attrsetter("_post_ready_check", args)


def pre_ready_action(*args):
    """Set ``_pre_ready_action``: side effect before ready."""
    return attrsetter("_pre_ready_action", args)


def post_ready_action(*args):
    """Set ``_post_ready_action``: side effect after ready."""
    return attrsetter("_post_ready_action", args)


# QUEUE TO DONE
def pre_queue_done_check(*args):
    """Set ``_pre_queue_done_check``: raising check before queue_done."""
    return attrsetter("_pre_queue_done_check", args)


def post_queue_done_check(*args):
    """Set ``_post_queue_done_check``: raising check after queue_done."""
    return attrsetter("_post_queue_done_check", args)


def pre_queue_done_action(*args):
    """Set ``_pre_queue_done_action``: side effect before queue_done."""
    return attrsetter("_pre_queue_done_action", args)


def post_queue_done_action(*args):
    """Set ``_post_queue_done_action``: side effect after queue_done."""
    return attrsetter("_post_queue_done_action", args)


# DONE
def pre_done_check(*args):
    """Set ``_pre_done_check``: raising check before done."""
    return attrsetter("_pre_done_check", args)


def post_done_check(*args):
    """Set ``_post_done_check``: raising check after done."""
    return attrsetter("_post_done_check", args)


def pre_done_action(*args):
    """Set ``_pre_done_action``: side effect before done."""
    return attrsetter("_pre_done_action", args)


def post_done_action(*args):
    """Set ``_post_done_action``: side effect after done."""
    return attrsetter("_post_done_action", args)


# QUEUE TO CANCEL
def pre_queue_cancel_check(*args):
    """Set ``_pre_queue_cancel_check``: raising check before queue_cancel."""
    return attrsetter("_pre_queue_cancel_check", args)


def post_queue_cancel_check(*args):
    """Set ``_post_queue_cancel_check``: raising check after queue_cancel."""
    return attrsetter("_post_queue_cancel_check", args)


def pre_queue_cancel_action(*args):
    """Set ``_pre_queue_cancel_action``: side effect before queue_cancel."""
    return attrsetter("_pre_queue_cancel_action", args)


def post_queue_cancel_action(*args):
    """Set ``_post_queue_cancel_action``: side effect after queue_cancel."""
    return attrsetter("_post_queue_cancel_action", args)


# CANCEL
def pre_cancel_check(*args):
    """Set ``_pre_cancel_check``: raising check before cancel."""
    return attrsetter("_pre_cancel_check", args)


def post_cancel_check(*args):
    """Set ``_post_cancel_check``: raising check after cancel."""
    return attrsetter("_post_cancel_check", args)


def pre_cancel_action(*args):
    """Set ``_pre_cancel_action``: side effect before cancel."""
    return attrsetter("_pre_cancel_action", args)


def post_cancel_action(*args):
    """Set ``_post_cancel_action``: side effect after cancel."""
    return attrsetter("_post_cancel_action", args)


# RESTART
def pre_restart_check(*args):
    """Set ``_pre_restart_check``: raising check before restart."""
    return attrsetter("_pre_restart_check", args)


def post_restart_check(*args):
    """Set ``_post_restart_check``: raising check after restart."""
    return attrsetter("_post_restart_check", args)


def pre_restart_action(*args):
    """Set ``_pre_restart_action``: side effect before restart."""
    return attrsetter("_pre_restart_action", args)


def post_restart_action(*args):
    """Set ``_post_restart_action``: side effect after restart."""
    return attrsetter("_post_restart_action", args)


# TERMINATE
def pre_terminate_check(*args):
    """Set ``_pre_terminate_check``: raising check before terminate."""
    return attrsetter("_pre_terminate_check", args)


def post_terminate_check(*args):
    """Set ``_post_terminate_check``: raising check after terminate."""
    return attrsetter("_post_terminate_check", args)


def pre_terminate_action(*args):
    """Set ``_pre_terminate_action``: side effect before terminate."""
    return attrsetter("_pre_terminate_action", args)


def post_terminate_action(*args):
    """Set ``_post_terminate_action``: side effect after terminate."""
    return attrsetter("_post_terminate_action", args)


# WIN
def pre_win_check(*args):
    """Set ``_pre_win_check``: raising check before win."""
    return attrsetter("_pre_win_check", args)


def post_win_check(*args):
    """Set ``_post_win_check``: raising check after win."""
    return attrsetter("_post_win_check", args)


def pre_win_action(*args):
    """Set ``_pre_win_action``: side effect before win."""
    return attrsetter("_pre_win_action", args)


def post_win_action(*args):
    """Set ``_post_win_action``: side effect after win."""
    return attrsetter("_post_win_action", args)


# LOST
def pre_lost_check(*args):
    """Set ``_pre_lost_check``: raising check before lost."""
    return attrsetter("_pre_lost_check", args)


def post_lost_check(*args):
    """Set ``_post_lost_check``: raising check after lost."""
    return attrsetter("_post_lost_check", args)


def pre_lost_action(*args):
    """Set ``_pre_lost_action``: side effect before lost."""
    return attrsetter("_pre_lost_action", args)


def post_lost_action(*args):
    """Set ``_post_lost_action``: side effect after lost."""
    return attrsetter("_post_lost_action", args)


# fields_view_get
def insert_on_tree_view(*args):
    """Set ``_insert_on_tree_view``: hook extending the tree view."""
    return attrsetter("_insert_on_tree_view", args)


def insert_on_form_view(*args):
    """Set ``_insert_on_form_view``: hook extending the form view."""
    return attrsetter("_insert_on_form_view", args)


def insert_on_search_view(*args):
    """Set ``_insert_on_search_view``: hook extending the search view."""
    return attrsetter("_insert_on_search_view", args)
