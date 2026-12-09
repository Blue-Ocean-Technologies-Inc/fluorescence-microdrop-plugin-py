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

"""The connected light board's channel names, in led-index order.

A board may name its own channels in its BOARD_ID identity ("leds"); one
that does not has the LED_WAVELENGTHS channels. The names are stored under
FLUORESCENCE_LED_NAMES_KEY so the protocol column resolves a capture's
channel name against the board actually connected.
"""

# Third-party imports.
from redis.exceptions import RedisError

# Microdrop package imports.
from microdrop_application.helpers import get_microdrop_redis_globals_manager

# Local imports.
from .consts import FLUORESCENCE_LED_NAMES_KEY, LED_WAVELENGTHS

# Logger import.
from logger.logger_service import get_logger

logger = get_logger(__name__)

#: No app globals: Redis down, or a broker without a Redis client (tests).
APP_GLOBALS_ERRORS = (RedisError, AttributeError)


def led_names_from_identity(identity):
    """The channel names a BOARD_ID identity reports under ``"leds"``, or
    LED_WAVELENGTHS when it reports none. Names past the LED_WAVELENGTHS
    count are dropped: that is how many channels the mix and the request
    models (``LedIndex``) address."""
    reported = identity.get("leds") if isinstance(identity, dict) else None

    if not isinstance(reported, list) or not reported:
        return LED_WAVELENGTHS

    if not all(isinstance(name, str) and name for name in reported):
        logger.warning(f"Ignoring malformed light-channel names {reported!r}")

        return LED_WAVELENGTHS

    if len(reported) > len(LED_WAVELENGTHS):
        logger.warning(
            f"Board reports {len(reported)} light channels; only the first "
            f"{len(LED_WAVELENGTHS)} are addressable"
        )

    return tuple(reported[: len(LED_WAVELENGTHS)])


def store_board_led_names(identity=None):
    """Store the channel names of the board announcing ``identity`` (the
    one writer of FLUORESCENCE_LED_NAMES_KEY) and return them. No identity
    — a board disconnecting, a backend starting — stores LED_WAVELENGTHS,
    so no board's names outlive it."""
    names = led_names_from_identity(identity)

    try:
        get_microdrop_redis_globals_manager()[FLUORESCENCE_LED_NAMES_KEY] = list(names)
    except APP_GLOBALS_ERRORS as e:
        logger.error(f"Could not store the light-channel names {names}: {e}")

    return names


def live_led_names():
    """The connected board's channel names; LED_WAVELENGTHS when none are
    stored or app globals are unavailable."""
    try:
        stored = get_microdrop_redis_globals_manager().get(FLUORESCENCE_LED_NAMES_KEY)
    except APP_GLOBALS_ERRORS as e:
        logger.debug(f"Light-channel names unavailable, using the defaults: {e}")

        return LED_WAVELENGTHS

    return led_names_from_identity({"leds": stored})
