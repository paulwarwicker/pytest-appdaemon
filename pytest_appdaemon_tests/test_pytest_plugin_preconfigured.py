from unittest import mock

import pytest

from pytest_appdaemon import HassDriver
from pytest_appdaemon.pytest_plugin import automation_fixture


class DummyApp:
    def __init__(self, driver, config):
        self.driver = driver
        self.config = config

    def initialize(self):
        pass


@pytest.fixture
def hass_driver():
    driver = HassDriver()

    for name in (
        "config",
        "state",
        "plugins",
        "http",
        "logging",
        "events",
        "services",
    ):
        setattr(driver, name, mock.Mock())

    return driver


@automation_fixture(DummyApp, initialize=False)
def preconfigured_app():
    pass


def test_existing_attributes_are_preserved(
    hass_driver,
    preconfigured_app,
):
    for name in (
        "config",
        "state",
        "plugins",
        "http",
        "logging",
        "events",
        "services",
    ):
        assert getattr(preconfigured_app.driver, name) is getattr(
            hass_driver, name
        )
