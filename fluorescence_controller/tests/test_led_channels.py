# (C) Copyright 2024-2026 Blue Ocean Technologies, Inc., Toronto, ON
# All rights reserved.
#
# This software is provided without warranty under the terms of the AGPL-3.0
# license included in LICENSE and may be redistributed only under the
# conditions described in the aforementioned license. The license is also
# available online at https://www.gnu.org/licenses/agpl-3.0.txt
#
# Thanks for using Microdrop open source!

# (C) Copyright 2026-2026 Blue Ocean Technologies, Inc., Toronto, ON
# All rights reserved.
#
# This software is provided without warranty under the terms of the AGPL-3.0
# license included in LICENSE and may be redistributed only under the
# conditions described in the aforementioned license. The license is also
# available online at https://www.gnu.org/licenses/agpl-3.0.txt
#
# Thanks for using Microdrop open source!

"""Hardware-free tests for the connected board's light-channel names: a
BOARD_ID identity's optional "leds" list is stored in app globals (else the
LED_WAVELENGTHS channels), and a disconnect resets it. App globals are a
plain dict here — the pure-unit partition has no Redis."""

# Third-party imports.
import pytest

# Microdrop package imports.
import fluorescence_controller.led_channels as led_channels
from fluorescence_controller.consts import (
    FLUORESCENCE_LED_NAMES_KEY,
    LED_WAVELENGTHS,
)
from fluorescence_controller.led_channels import (
    live_led_names,
    store_board_led_names,
)

CUSTOM_LEDS = ["L1", "L2", "Z1", "Z2"]


@pytest.fixture
def app_globals(monkeypatch):
    store = {}
    monkeypatch.setattr(
        led_channels, "get_microdrop_redis_globals_manager", lambda: store
    )

    return store


def test_board_naming_its_leds_stores_those_names(app_globals):
    names = store_board_led_names({"device_id": "fluo_board", "leds": CUSTOM_LEDS})

    assert names == tuple(CUSTOM_LEDS)
    assert app_globals[FLUORESCENCE_LED_NAMES_KEY] == CUSTOM_LEDS
    assert live_led_names() == tuple(CUSTOM_LEDS)


def test_board_without_leds_stores_the_default_channels(app_globals):
    names = store_board_led_names({"device_id": "fluo_board"})

    assert names == LED_WAVELENGTHS
    assert app_globals[FLUORESCENCE_LED_NAMES_KEY] == list(LED_WAVELENGTHS)


def test_reset_drops_the_previous_boards_names(app_globals):
    store_board_led_names({"device_id": "fluo_board", "leds": CUSTOM_LEDS})

    store_board_led_names()

    assert app_globals[FLUORESCENCE_LED_NAMES_KEY] == list(LED_WAVELENGTHS)
    assert live_led_names() == LED_WAVELENGTHS


def test_nothing_stored_reads_as_the_default_channels(app_globals):
    assert live_led_names() == LED_WAVELENGTHS


def test_unavailable_app_globals_read_as_the_default_channels(monkeypatch):
    def no_redis_client():
        raise AttributeError("broker has no client")

    monkeypatch.setattr(
        led_channels, "get_microdrop_redis_globals_manager", no_redis_client
    )

    assert store_board_led_names({"leds": CUSTOM_LEDS}) == tuple(CUSTOM_LEDS)
    assert live_led_names() == LED_WAVELENGTHS
