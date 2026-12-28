from unittest import mock

import pytest

from pytest_appdaemon import HassDriver
from pytest_appdaemon.pytest_plugin import automation_fixture


class DummyApp:
    def __init__(self, driver, config):
        self.driver = driver
        self.config = config
        self.initialized = False

    def initialize(self):
        self.initialized = True


class AsyncDummyApp(DummyApp):
    async def initialize(self):
        self.initialized = True


@pytest.fixture
def hass_driver():
    return HassDriver()


@automation_fixture(DummyApp, initialize=False)
def uninitialized_app():
    pass


@automation_fixture(DummyApp, args={"custom": "value"})
def configured_app():
    pass


@automation_fixture(AsyncDummyApp)
async def async_app(hass_driver):
    hass_driver.callback_executed = True


def test_initialization_disabled(uninitialized_app):
    assert uninitialized_app.initialized is False


def test_configuration_arguments(configured_app):
    assert configured_app.config.custom == "value"


def test_async_initialization_and_callback(async_app):
    assert async_app.initialized is True
    assert async_app.driver.callback_executed is True


@pytest.fixture
def preconfigured_hass_driver():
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

