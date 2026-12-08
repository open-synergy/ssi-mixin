.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
   :alt: License: AGPL-3

=================
Transaction Mixin
=================

``ssi_transaction_mixin`` provides the foundational abstract model —
``mixin.transaction`` — used by all SSI transactional documents.

It composes the following base capabilities:

* **mail.thread** / **mail.activity.mixin** — chatter and activity tracking.
* **mixin.decorator** — form-view injection framework.
* **mixin.sequence** — auto-generated document number.
* **mixin.policy** — policy-template-driven button visibility.
* **mixin.print_document** — print/download actions.

And adds:

* A ``name`` (document number) and ``date`` field with a configurable draft
  sequence state.
* Automatic form-view injection of status bar, policy fields, and action
  buttons.
* ``action_confirm``, ``action_restart``, and base lifecycle hooks that
  sub-mixins (confirm, open, done, cancel) extend.


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-mixin
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *Transaction Mixin*
6.  Install the module

Known issues / Roadmap
======================

* Selection labels (for example the ``state`` values) are translated per
  concrete model, so a model inheriting this mixin would otherwise show them
  untranslated. When translations are loaded, this module copies the
  translation of a mixin selection label to the selection records of the
  inheriting models that declare the same field, value and source label and
  have no translation yet. Existing translations are never overwritten, and
  no per-module entries are needed in the ``.po`` files of concrete modules.
  While modules are installed or upgraded, the copy is deferred and runs only
  once, at the end of the module loading process.
  Existing instances are fixed by upgrading the module.

Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/open-synergy/ssi-mixin/issues>`_. In case of trouble, please
check there if your issue has already been reported. If you spotted it first,
help us smash it by providing detailed and welcomed feedback.


Credits
=======

Contributors
------------

* Andhitia Rama <andhitia.r@gmail.com>
* Miftahussalam <miftahussalam08@gmail.com>

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
