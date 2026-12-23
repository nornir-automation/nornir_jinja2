.. image:: https://img.shields.io/badge/docs-passing-green.svg
   :target: https://nornir.tech/nornir_jinja2/
   :alt: Documentation

.. image:: https://github.com/nornir-automation/nornir_jinja2/workflows/test_nornir_jinja2/badge.svg
   :target: https://github.com/nornir-automation/nornir_jinja2/actions?query=workflow%3Atest_nornir_jinja2
   :alt: test_nornir_jinja2

nornir_jinja2
=============

Collection of simple plugins for `Nornir <https://github.com/nornir-automation/nornir/>`_.

Installation
------------

Version 1.1.0 supports Python 3.10 through 3.15 and requires Nornir 3.7.0 or
later in the 3.x series. This is the last release to support Python 3.10.

.. code::

    pip install nornir-jinja2

Plugins
-------

Tasks
_____

* **template_file** - Render a jinja2 template from a file
* **template_string** Render a jinja2 template from a string
