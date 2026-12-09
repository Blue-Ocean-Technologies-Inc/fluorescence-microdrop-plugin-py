# (C) Copyright 2024-2026 Blue Ocean Technologies, Inc., Toronto, ON
# All rights reserved.
#
# This software is provided without warranty under the terms of the AGPL-3.0
# license included in LICENSE and may be redistributed only under the
# conditions described in the aforementioned license. The license is also
# available online at https://www.gnu.org/licenses/agpl-3.0.txt
#
# Thanks for using Microdrop open source!

# Standard library imports.
import json

# Third-party imports.
from pydantic import ValidationError

# Enthought library imports.
from traits.api import Instance

# Microdrop package imports.
from device_viewer.consts import CameraSourceSelected, CameraState
from fluorescence_controller.consts import (
    FIRMWARE_UPLOAD_FINISHED,
    FIRMWARE_UPLOAD_LOG,
    FIRMWARE_UPLOAD_STARTED,
    LED_WAVELENGTHS,
)
from fluorescence_controller.datamodels import ProtocolFluorescenceSessionData
from fluorescence_controller.led_channels import led_names_from_identity
from pluggable_protocol_tree.models.cell_sync import (
    ProtocolTreeRowSelectedMessage,
)
from template_status_and_controls.base_message_handler import BaseMessageHandler

# Local imports.
from .live_state import fluorescence_live_state
from .model import FluorescenceStatusModel

# Logger import.
from logger.logger_service import get_logger

logger = get_logger(__name__)


class FluorescenceMessageHandler(BaseMessageHandler):
    """Dramatiq message handler for the fluorescence UI.

    Inherits the common connected / disconnected handlers from
    BaseMessageHandler; adds fluorescence-specific signal handlers.
    """

    model = Instance(FluorescenceStatusModel)

    def _on_row_selected_triggered(self, body):
        """Worker-thread listener for PROTOCOL_TREE_ROW_SELECTED: parse
        the broadcast and ferry it straight to the GUI thread via
        live_state — this handler must never touch the model or run a
        dialog itself (the controller's dispatch="ui" observer does,
        safely, on the GUI thread)."""
        try:
            row_selected_msg = ProtocolTreeRowSelectedMessage.deserialize(body)
        except Exception as e:
            logger.warning(f"Unparseable row-selected payload: {e}")
            return
        fluorescence_live_state.tree_row_selected = row_selected_msg

    def _on_fluorescence_applied_triggered(self, body):
        """Backend ack for an LED apply — consumed by the protocol
        executor's ack mailbox (the signals/# subscription lands it here
        too, so it needs a handler, else a missing-handler error is logged
        on every step) AND by the burst capture service's own Event, for
        the pane's Run Capture path which has no executor mailbox.

        `capture_service` is imported lazily (same convention as
        `controller.run_capture`): importing it at module load time would
        bind it as an attribute on the `fluorescence_controls_ui` package,
        which shadows tests' `sys.modules` monkeypatching of it."""
        logger.debug(f"Fluorescence applied ack: {body}")
        from . import capture_service

        capture_service.notify_applied()

    def _on_connected_triggered(self, body):
        """Base handler flips the connected flag; also ferry the board's
        serial port to live_state so the firmware-upload dialog keeps its
        port combo in sync with the auto-detected port. The monitor
        republishes a "<device>_connected" sentinel (not a port) when asked
        to start monitoring an already-connected board — ignore that."""
        super()._on_connected_triggered(body)
        port = str(body)
        if port and not port.endswith("_connected"):
            fluorescence_live_state.board_port = port

    def _on_disconnected_triggered(self, body):
        """Base handler clears the connected flag; also clear the ferried
        port and device id so the firmware-upload dialog shows no
        auto-detected port and a blank board id while disconnected (a value
        there again only after the next whoami), and drop the board's
        light-channel choices back to LED_WAVELENGTHS, as the backend just
        stored them."""
        super()._on_disconnected_triggered(body)
        self.model.led_names = list(LED_WAVELENGTHS)
        fluorescence_live_state.board_port = ""
        fluorescence_live_state.board_device_id = ""

    def _on_firmware_upload_started_triggered(self, body):
        """Backend accepted an upload — ferry to the GUI thread via
        live_state (the firmware-upload dialog's dispatch="ui" observer
        applies it; never touch a model here)."""
        fluorescence_live_state.firmware_upload_message = (
            FIRMWARE_UPLOAD_STARTED,
            body,
        )

    def _on_firmware_upload_log_triggered(self, body):
        """One uploader progress line — ferry to the GUI thread."""
        fluorescence_live_state.firmware_upload_message = (FIRMWARE_UPLOAD_LOG, body)

    def _on_firmware_upload_finished_triggered(self, body):
        """Upload outcome — ferry to the GUI thread."""
        fluorescence_live_state.firmware_upload_message = (
            FIRMWARE_UPLOAD_FINISHED,
            body,
        )

    def _on_protocol_step_fluorescence_triggered(self, body):
        """The entry a running protocol is firing right now — ferry to the
        GUI thread via live_state (the controller's dispatch="ui" observer
        mirrors it into the panel and highlights the firing chain row).
        Never touch the model here (worker thread)."""
        try:
            payload = json.loads(body)
        except Exception:
            logger.error(f"Unparseable protocol-step payload: {body!r}")
            return
        fluorescence_live_state.protocol_step_applied = payload

    def _on_protocol_fluorescence_session_triggered(self, body):
        """A capture session start/end. Open/close the run's own headless
        camera on the GUI thread (Qt camera objects), and ferry the flag to
        live_state so the controller turns the Device View Camera Feed on
        for the run (and back off at its end, if the run turned it on) and
        drops its live mirror on end."""
        try:
            active = ProtocolFluorescenceSessionData.model_validate_json(body).active
        except ValidationError:
            logger.error(f"Unparseable protocol-session payload: {body!r}")
            return

        from pyface.api import GUI

        from . import camera_session

        GUI.invoke_later(
            camera_session.activate if active else camera_session.deactivate
        )
        fluorescence_live_state.protocol_session_active = active

    def _on_state_triggered(self, body):
        """The device viewer's camera state (DEVICE_VIEWER_CAMERA_STATE) ->
        capture_service, whose latest value a protocol run snapshots so it
        can put the viewer's camera back at its end."""
        try:
            state = CameraState.model_validate_json(body)
        except ValidationError:
            logger.error(f"Unparseable device-viewer camera state: {body!r}")
            return

        from . import capture_service

        capture_service.notify_camera_state(state)

    def _on_source_selected_triggered(self, body):
        """The device viewer's answer to a select-source request: log the
        outcome (the end-of-run restore does not wait for it) and hand it to
        a protocol run waiting on its request_id."""
        try:
            reply = CameraSourceSelected.model_validate_json(body)
        except ValidationError:
            logger.error(f"Unparseable camera source-selected reply: {body!r}")
            return

        if reply.ok:
            logger.info(
                f"Device viewer camera: {reply.label} "
                f"({'on' if reply.active else 'off'})"
            )
        else:
            logger.warning(
                f"Device viewer could not select camera {reply.label!r}: {reply.error}"
            )

        from . import capture_service

        capture_service.notify_source_selected(reply)

    def _on_searching_triggered(self, body):
        """Backend scan state (json bool) -> the model, which drives the
        status-bar icon's click affordance and tooltip."""
        try:
            self.model.searching = json.loads(body)
        except Exception:
            logger.error(f"Unparseable searching payload: {body!r}")

    def _on_telemetry_triggered(self, body):
        """Raw board ack line -> the Log readout."""
        self.model.last_reading = body

    def _on_board_id_triggered(self, body):
        """Identity from the connect-time whoami probe -> the Board readout
        (device_id first, like the heater pane) and the light-channel
        choices (the board's "leds", else LED_WAVELENGTHS). The exact
        device_id also goes to live_state so the firmware-upload dialog
        flashes this board."""
        try:
            identity = json.loads(body)
        except Exception:
            logger.error(f"Unparseable board id payload: {body!r}")
            return

        self.model.board_id_text = str(
            identity.get("device_id") or identity.get("uid") or "unknown"
        )
        self.model.led_names = list(led_names_from_identity(identity))
        fluorescence_live_state.board_device_id = str(identity.get("device_id") or "")
