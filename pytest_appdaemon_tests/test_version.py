from importlib.metadata import version

import pytest_appdaemon


def test_package_version_matches_distribution():
    assert pytest_appdaemon.__version__ == version("pytest-appdaemon")
