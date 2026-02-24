import logging

from clipy.log import setup_logging


def test_setup_logging_default_sets_info_level():
    setup_logging(verbosity=0, debug=False)
    assert logging.getLogger().level == logging.INFO


def test_setup_logging_verbose_sets_debug_level():
    setup_logging(verbosity=1, debug=False)
    assert logging.getLogger().level == logging.DEBUG


def test_setup_logging_quiet_sets_warning_level():
    setup_logging(verbosity=-1, debug=False)
    assert logging.getLogger().level == logging.WARNING


def test_setup_logging_debug_flag_sets_debug_level():
    setup_logging(verbosity=0, debug=True)
    assert logging.getLogger().level == logging.DEBUG


def test_setup_logging_debug_overrides_quiet():
    setup_logging(verbosity=-1, debug=True)
    assert logging.getLogger().level == logging.DEBUG
