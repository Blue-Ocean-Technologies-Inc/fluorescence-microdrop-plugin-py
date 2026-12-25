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
import threading
import time

# Enthought library imports.
from pyface.api import GUI
from traits.api import Any, Bool, observe

# Microdrop package imports.
from fluorescence_controller.datamodels import set_led_intensities_publisher
from fluorescence_protocol_controls.capture_chain import (
    ChainEntry,
    chain_label,
    dump_chain,
    parse_chain,
    ticked,
)
from fluorescence_protocol_controls.consts import FLUORESCENCE_CHAIN_COLUMN_ID
from microdrop_application.dialogs.pyface_wrapper import YES, choose, confirm, error
from pluggable_protocol_tree.consts import (
    protocol_tree_add_step_publisher,
    protocol_tree_set_cell_publisher,
)
from template_status_and_controls.base_controller import BaseStatusController

# Microdrop utils imports.
from microdrop_utils.dramatiq_pub_sub_helpers import publish_message
from microdrop_utils.traitsui_qt_helpers import stretch_group_layouts_horizontally

# Local imports.
from .cameras.camera_settings import asi_camera_settings
from .cameras.consts import ASI_GAIN_MAX, ASI_GAIN_MIN
from .chain_model import FluorescenceChainRow
from .consts import (
    ALL_LEDS_OFF,
    CHAIN_TABLE_MIN_VISIBLE_ROWS,
    EXPOSURE_MS_MAX,
    EXPOSURE_MS_MIN,
    LED_PROPORTION_TRAITS,
    MULTI_CHANNEL,
    SET_LED,
    SET_LED_FREQUENCY,
)
from .layout_helpers import set_minimum_visible_rows
from .live_state import fluorescence_live_state

# Logger import.
from logger.logger_service import get_logger

logger = get_logger(__name__)

#: The panel<->chain-row params kept in lockstep by the live binding: a
#: row click loads these into the panel (driving the LED live through the
#: existing single-set observers below), a panel edit re-saves them into
#: the selected row.
CHAIN_ROW_PARAM_TRAITS = (
    "image_tag",
    "wavelength",
    "intensity",
    "frequency",
    "exposure",
    "gain",
    "camera_lead_time_ms",
    "auto_exposure",
    "auto_gain",
    "capture_start",
    "capture_end",
)
CHAIN_ROW_PARAM_TRAITS_EXPRESSION = f"[{','.join(CHAIN_ROW_PARAM_TRAITS)}]"
LED_PROPORTION_TRAITS_EXPRESSION = f"[{','.join(LED_PROPORTION_TRAITS)}]"

#: How long after a local chain push a DIFFERING row_selected echo for the
#: attached step is still treated as our own stale edit echo (and skipped)
#: rather than a genuine external change. Rapid edits — a slider drag —
#: push per tick while the tree's rebroadcasts trail asynchronously; a
#: stale echo reloading the chain would clobber the newer local value AND
#: drop the row selection (the "slider only half-applies" bug). Genuine
#: external rewrites of an attached chain barely exist (the pane is its
#: one writer — the capture lock's point); the realistic case is a
#: protocol file (re)load, which is never within this window of a local
#: edit.
SELF_EDIT_ECHO_WINDOW_S = 2.0


class FluorescenceControlsController(BaseStatusController):
    """Fluorescence LED controls controller — port of the standalone app's
    LED slots (on_light_button_click, update_*), reworked around a single
    LED/camera param set (issue #6): the br/fl/dual mode split is gone.
    The panel doubles as the editor for whichever capture-chain row is
    selected — a row click loads its params into the panel (driving the
    LED live, exactly like a manual edit, via the same observers below)
    and a panel edit re-saves into the selected row and pushes the chain
    out to wherever it lives (an attached step's cell, or the free-mode
    stash).

    Live-command gating: edits publish only while the stream is on AND
    the light is on AND idle (``_live()``). A capture burst from the pane is
    not idle: edits made during it are staged and the light, if wanted, is
    lit when it ends (``_burst_finished``). Wavelength switches publish
    ONE exclusive set_led request — the backend runs the legacy off->on
    sequence atomically (two pub/sub messages would have no ordering
    guarantee). For the same reason a request that lights a channel carries
    its frequency, and loading a chain row sends one request at the end
    instead of one per param.

    Multi-Channel lights a mix (every channel at intensity x its
    proportion) as one set_led_intensities request. Like any wavelength it
    is also a chain-row param: the selected row takes the mode and the
    panel's shares, share edits re-save into it, Add seeds a mix row, and
    a mix row click loads its shares into the panel. Leaving the mode for
    one LED is the usual exclusive set_led (all off, then that LED).

    The standalone 0.5 s duplicate-command debounce is unnecessary here:
    trait observers only fire on actual value changes.

    Run gating (device-viewer semantics): while a protocol runs, the
    protocol steps own the LED board and camera — every hardware publish
    here is gated on ``model.protocol_running`` and the pane becomes a
    passive mirror of what the run applies.

    Capture-chain / free-mode attach flow: the pane live-tracks the
    protocol tree's selected row (``PROTOCOL_TREE_ROW_SELECTED``, ferried
    through ``live_state.tree_row_selected``). A selected step's chain
    loads into the pane; a group or deselection returns to free mode; a
    free-mode chain holding unsaved captures offers the operator a
    four-way Append / Replace / New step / Cancel choice before the pane
    switches away from it (see ``_on_tree_row_selected``). With several
    steps selected the chain loads from the tree's current row (the
    primary) and every chain edit is written to all selected steps.
    """

    #: Guards the panel<->row live binding against write-back loops while
    #: a row selection is loading its values into the panel traits.
    _loading_row = Bool(False)

    #: monotonic() of the last attached-chain push — the reference point
    #: for SELF_EDIT_ECHO_WINDOW_S.
    _last_local_push = Any(0.0)

    # ------------------------------------------------------------------ #
    # UI build hook                                                        #
    # ------------------------------------------------------------------ #
    def init(self, info):
        """Stretch the collapsible sections to the full pane width once the
        UI is built (TraitsUI otherwise left-hugs each group to its
        content), floor the capture-chain table at a few visible rows (a
        short pane otherwise squashes it to one), and hook the
        tree-row-selection live-tracking observer on the shared
        live-state singleton."""
        stretch_group_layouts_horizontally(info.ui.control)

        chain_table = info.ui.get_editors("chain_rows")[0].control
        set_minimum_visible_rows(chain_table, CHAIN_TABLE_MIN_VISIBLE_ROWS)

        fluorescence_live_state.observe(
            self._on_tree_row_selected, "tree_row_selected", dispatch="ui"
        )
        fluorescence_live_state.observe(
            self._on_protocol_step_applied, "protocol_step_applied", dispatch="ui"
        )
        fluorescence_live_state.observe(
            self._on_protocol_session_active, "protocol_session_active", dispatch="ui"
        )
        return super().init(info)

    def closed(self, info, is_ok):
        """Unhook the singleton observers wired in init (the pane can be
        unmounted and remounted at runtime via plugin hot load)."""
        for handler, name in (
            (self._on_tree_row_selected, "tree_row_selected"),
            (self._on_protocol_step_applied, "protocol_step_applied"),
            (self._on_protocol_session_active, "protocol_session_active"),
        ):
            fluorescence_live_state.observe(handler, name, dispatch="ui", remove=True)
        return super().closed(info, is_ok)

    # ------------------------------------------------------------------ #
    # Helpers                                                              #
    # ------------------------------------------------------------------ #
    @staticmethod
    def _publish(topic, payload):
        publish_message(message=json.dumps(payload), topic=topic)

    def _publish_duty(self):
        """Re-send the duty of the channels already lit: every channel at its
        share of the intensity knob in Multi-Channel mode, or the one LED."""
        if self.model.multi_channel:
            set_led_intensities_publisher.publish(
                intensities=self.model.led_intensities()
            )
        else:
            self._publish(
                SET_LED, {"led": self.model.led_index, "duty": self.model.intensity}
            )

    def _publish_lighting(self, exclusive=False):
        """Light the panel's selection at its frequency, in one request: the
        Multi-Channel mix (which lists every channel, so it needs no off
        first), or the one LED."""
        if self.model.multi_channel:
            set_led_intensities_publisher.publish(
                intensities=self.model.led_intensities(),
                frequency=self.model.frequency,
            )

            return

        payload = {
            "led": self.model.led_index,
            "duty": self.model.intensity,
            "frequency": self.model.frequency,
        }

        if exclusive:
            payload["exclusive"] = True

        self._publish(SET_LED, payload)

    def _publish_frequency(self, frequency):
        """The PWM frequency of the panel's LED — every channel in
        Multi-Channel mode."""
        if self.model.multi_channel:
            leds = range(self.model.led_channel_count)
        else:
            leds = [self.model.led_index]

        for led in leds:
            self._publish(SET_LED_FREQUENCY, {"led": led, "frequency": frequency})

    def _live(self):
        return (
            self.model.stream_active
            and self.model.light_on
            and not self.model.protocol_running
            and not self.model.burst_running
            and not self._loading_row
        )

    def _lighting_params(self):
        """What the panel would light: a change means the board is behind."""
        shares = self.model.led_proportions() if self.model.multi_channel else {}

        return (
            self.model.wavelength,
            self.model.intensity,
            self.model.frequency,
            shares,
        )

    # ------------------------------------------------------------------ #
    # Controller Interface                                                 #
    # ------------------------------------------------------------------ #
    def frequency_setattr(self, info, object, traitname, value):
        return super().setattr(info, object, traitname, int(value))

    def camera_lead_time_ms_setattr(self, info, object, traitname, value):
        # Same xslider as frequency, same int cast: the editor can hand back
        # floats (its range arrows clamp to a Float window bound).
        return super().setattr(info, object, traitname, int(value))

    # ------------------------------------------------------------------ #
    # Master light toggle                                                  #
    # ------------------------------------------------------------------ #
    @observe("model:light_on")
    def _light_toggled(self, event):
        # Mirror the live light state (deliberately never persisted).
        fluorescence_live_state.light_on = bool(event.new)
        # During a run the protocol steps command the LEDs; the pane's
        # toggle only mirrors their state.
        if self.model.protocol_running:
            return
        if not self.model.stream_active:
            # Staged: applies when the stream starts.
            if event.new:
                self.model.stream_off_edit_warning = True
            return

        # Staged: `_burst_finished` lights a light still wanted.
        if self.model.burst_running:
            return

        if event.new:
            self._publish_lighting()
        else:
            self._publish(ALL_LEDS_OFF, {})

    # ------------------------------------------------------------------ #
    # Stream master gate (heater pane parity)                             #
    # ------------------------------------------------------------------ #
    @observe("model:stream_active")
    def _stream_toggled(self, event):
        """Starting re-asserts the staged lighting state: the light as one
        exclusive off->on set at the set's frequency if staged on, else the
        frequency alone. Stopping turns the lights out and forces the light toggle off
        — the board is silent while the stream is off. During a capture burst
        nothing is sent: the burst turns the LEDs off itself when it ends."""
        if self.model.protocol_running:
            return

        if self.model.burst_running:
            if not event.new:
                self.model.light_on = False

            return

        if event.new:
            if self.model.light_on:
                self._publish_lighting(exclusive=True)
            else:
                self._publish_frequency(self.model.frequency)
        else:
            # Forcing the toggle off is a stream-session action; one
            # explicit all-off silences the board (the light toggle
            # observer publishes nothing here — the gate is already off).
            self.model.light_on = False
            self._publish(ALL_LEDS_OFF, {})

    # ------------------------------------------------------------------ #
    # Single LED/camera param set (live only while lit, stream on, idle)   #
    # ------------------------------------------------------------------ #
    @observe("model:intensity")
    def _intensity_changed(self, event):
        if self._live():
            self._publish_duty()

    @observe(f"model:{LED_PROPORTION_TRAITS_EXPRESSION}")
    def _proportion_changed(self, event):
        """Relight the mix, and re-save the shares into a selected mix row
        (the proportions counterpart of the panel<->row binding below)."""
        if not self.model.multi_channel:
            return

        if self._live():
            self._publish_duty()

        if not self._loading_row and self.model.chain_selection is not None:
            self.model.chain_selection.proportions = self.model.led_proportions()
            self._push_chain_to_step()

    @observe("model:frequency")
    def _frequency_changed(self, event):
        if self._live():
            self._publish_frequency(event.new)

    @observe("model:wavelength")
    def _wavelength_changed(self, event):
        if self.model.following_board_channels:
            return

        if self._live():
            self._publish_lighting(exclusive=True)

    # ------------------------------------------------------------------ #
    # Multi-Channel mix presets                                            #
    # ------------------------------------------------------------------ #
    @observe("model:save_led_mix_preset_button")
    def _save_led_mix_preset_button_clicked(self, event):
        self.save_led_mix_preset()

    @observe("model:delete_led_mix_preset_button")
    def _delete_led_mix_preset_button_clicked(self, event):
        self.delete_led_mix_preset()

    @observe("model:led_mix_preset")
    def _led_mix_preset_picked(self, event):
        """Load the picked preset's shares onto the sliders — the path a
        slider drag takes, so a lit mix relights and a selected mix row
        re-saves. Picking no preset leaves the sliders as they are."""
        shares = self.model.led_mix_presets.get(event.new)

        if shares is None:
            return

        self.model.trait_set(
            **{
                name: shares.get(index, 0)
                for index, name in enumerate(LED_PROPORTION_TRAITS)
            }
        )

    def save_led_mix_preset(self):
        """File the panel's shares under the typed name (overwriting a
        preset of that name) and show it as the picked preset."""
        name = self.model.led_mix_preset_name.strip()

        if not name:
            return

        self.model.led_mix_presets = {
            **self.model.led_mix_presets,
            name: self.model.led_proportions(),
        }
        self.model.led_mix_preset = name

    def delete_led_mix_preset(self):
        """Forget the picked preset; the sliders keep their shares."""
        name = self.model.led_mix_preset

        if not name:
            return

        # Clear the pick first: the picker must never hold a name its
        # choices no longer list.
        self.model.led_mix_preset = ""
        self.model.led_mix_presets = {
            key: shares
            for key, shares in self.model.led_mix_presets.items()
            if key != name
        }

    # ------------------------------------------------------------------ #
    # Camera settings — the pane is the ONLY editor (no device-viewer      #
    # settings row): pushed straight into the shared ASI settings, which  #
    # a running camera feed applies live.                                 #
    # ------------------------------------------------------------------ #
    @observe("model:exposure")
    @observe("model:gain")
    def _push_camera_settings(self, event):
        # During a run the protocol column mirrors each step's camera
        # state into the shared ASI settings itself.
        if self.model.protocol_running:
            return
        # The pane shows milliseconds; the camera takes microseconds.
        asi_camera_settings.exposure = int(self.model.exposure * 1000)
        asi_camera_settings.gain = int(self.model.gain)

    @observe("model:device_viewer_stream")
    def _push_device_viewer_stream(self, event):
        asi_camera_settings.device_viewer_stream = self.model.device_viewer_stream

    @observe("model:auto_exposure")
    @observe("model:auto_gain")
    def _push_auto_flags(self, event):
        # During a run the protocol column mirrors each step's auto flags
        # into the shared ASI settings itself.
        if self.model.protocol_running:
            return
        asi_camera_settings.auto_exposure = self.model.auto_exposure
        asi_camera_settings.auto_gain = self.model.auto_gain
        # Toggling auto OFF adopts the camera's converged value as the
        # manual setting (persisted via the model's preference push), so
        # disabling auto keeps the current look instead of snapping back
        # to the stale manual value.
        if event:
            if event.old and not event.new:
                self._adopt_auto_value(event.name)

    def _adopt_auto_value(self, auto_flag_name):
        if auto_flag_name == "auto_exposure":
            exposure_us = asi_camera_settings.auto_current_exposure
            if exposure_us < 0:  # no camera report yet
                return
            # The camera runs microseconds; the pane shows milliseconds,
            # clamped to the manual slider's range.
            self.model.exposure = min(
                max(exposure_us / 1000.0, float(EXPOSURE_MS_MIN)),
                float(EXPOSURE_MS_MAX),
            )
        else:
            gain = asi_camera_settings.auto_current_gain
            if gain < 0:  # no camera report yet
                return
            self.model.gain = int(min(max(gain, ASI_GAIN_MIN), ASI_GAIN_MAX))

    # ------------------------------------------------------------------ #
    # Panel <-> chain-row live binding                                     #
    # ------------------------------------------------------------------ #
    @observe("model:chain_selection")
    def _load_selected_row(self, event):
        """A row click loads its params into the panel, then drives the LED
        live with one request holding all of them (`_loading_row` keeps the
        single-param observers quiet: they would first apply the row's
        intensity and frequency to the LED being switched off)."""
        row = event.new
        if row is None:
            return

        lit_params = self._lighting_params()
        self._loading_row = True

        try:
            self.model.image_tag = row.image_tag
            # Start then End: for every valid row/panel pair the only
            # transient both-off state is start switching off ahead of
            # end, which the model's phase invariant resolves by turning
            # end on — exactly the row's value, set next anyway.
            self.model.capture_start = row.capture_start
            self.model.capture_end = row.capture_end
            # Auto flags FIRST: an auto OFF-transition adopts the camera's
            # current values into model.exposure/gain (_adopt_auto_value),
            # and the row's stored numbers below must win that write.
            self.model.auto_exposure = row.auto_exposure
            self.model.auto_gain = row.auto_gain
            self.model.intensity = row.intensity
            self.model.frequency = row.frequency
            self.model.exposure = row.exposure
            self.model.gain = row.gain
            self.model.camera_lead_time_ms = row.camera_lead_time_ms
            if row.wavelength == MULTI_CHANNEL:
                self.model.trait_set(
                    **{
                        name: row.proportions.get(index, 0)
                        for index, name in enumerate(LED_PROPORTION_TRAITS)
                    }
                )

            # A row naming another board's channel keeps the panel's choice:
            # the panel only offers the connected board's channels.
            if row.wavelength in self.model.wavelength_choices:
                self.model.wavelength = row.wavelength
            else:
                logger.warning(
                    f"Capture {row.label!r}: the light board has no "
                    f"{row.wavelength!r} channel (available: "
                    f"{', '.join(self.model.led_names)})"
                )
        finally:
            self._loading_row = False

        if self._live() and self._lighting_params() != lit_params:
            self._publish_lighting(exclusive=self.model.wavelength != lit_params[0])

    @observe(f"model:{CHAIN_ROW_PARAM_TRAITS_EXPRESSION}")
    def _sync_panel_to_selected_row(self, event):
        """A panel edit re-saves into the selected row (guarded against
        echoing a row-click load, and against the panel following a
        board's channel list) and pushes the chain out. Switching the row
        to Multi-Channel hands it the panel's shares too."""
        row = self.model.chain_selection
        if self._loading_row or self.model.following_board_channels or row is None:
            return

        if event.name == "wavelength" and self.model.multi_channel:
            row.proportions = self.model.led_proportions()

        setattr(row, event.name, event.new)
        self._push_chain_to_step()

    def _relabel_chain(self, rows=None):
        """Labels are DERIVED, never authored: image_tag_wavelength_index
        (1-based chain position, tag omitted when empty — see
        capture_chain.chain_label). Position makes them unique within a
        chain by construction, which is what retired the old
        suffix-on-collision machinery. Nothing observes row.label, so the
        rewrites below fire no reentrant events."""
        rows = self.model.chain_rows if rows is None else rows
        for i, row in enumerate(rows):
            expected = chain_label(
                row.image_tag, row.wavelength, i + 1, row.proportions
            )
            if row.label != expected:
                row.label = expected

    @observe("model:chain_rows:items:run")
    def _push_chain_on_run_toggle(self, event):
        """A Run-column tick/untick (panel or direct table edit) persists
        immediately, same as a label edit — otherwise an attached step's
        stored cell goes stale (ticked/total display, the capture lock,
        and the executed-entry set all read the stale cell). Guarded like
        the row-load binding: a row load never mutates `run`, but stay
        consistent with the panel<->row observers above."""
        if self._loading_row:
            return
        self._push_chain_to_step()

    @observe("model:chain_rows:items")
    def _push_chain_on_membership_change(self, event):
        """Row removal (delete button / right-click / Delete key) and
        drag-reorders (the table is `reorderable`, and chain order IS the
        execution order) persist like any other edit. Whole-list
        REPLACEMENTS (row loads, attach, free-mode swaps) don't fire this
        items observer — those paths push explicitly where needed."""
        if self._loading_row:
            return
        self._push_chain_to_step()

    def _push_chain_to_step(self):
        """Persist `chain_rows` to wherever it currently lives: every
        attached step's cell — one set_cell per `target_step_ids` entry,
        blanking the cells when the chain empties — or the free-mode stash
        (nothing to write to the tree while unattached). Every persist
        path funnels through here, so this is also where derived labels
        are refreshed.

        N writes cost one echo, not N: the tree rebroadcasts row_selected
        only for its current row, the primary."""
        self._relabel_chain()

        if not self.model.attached_step_id:
            self.model.free_chain = list(self.model.chain_rows)
            return

        entries = [ChainEntry(**r.to_entry_dict()) for r in self.model.chain_rows]
        value = dump_chain(entries) or None
        self._last_local_push = time.monotonic()

        for step_id in self.model.target_step_ids:
            protocol_tree_set_cell_publisher.publish(
                step_id=step_id,
                col_id=FLUORESCENCE_CHAIN_COLUMN_ID,
                value=value,
            )

    # ------------------------------------------------------------------ #
    # Chain-table button wiring (model:add_capture_button/run_capture_button
    # are Button traits — see model.py; the click fires an Event, the value
    # itself is unused here, only the firing matters).                      #
    # ------------------------------------------------------------------ #
    @observe("model:add_capture_button")
    def _add_capture_button_clicked(self, event):
        self.add_capture()

    @observe("model:run_capture_button")
    def _run_capture_button_clicked(self, event):
        self.run_capture()

    @observe("model:delete_capture_button")
    def _delete_capture_button_clicked(self, event):
        self.delete_capture()

    @observe("model:capture_selected_button")
    def _capture_selected_button_clicked(self, event):
        self.capture_selected()

    @observe("model:move_up_button")
    def _move_up_button_clicked(self, event):
        self.move_capture(-1)

    @observe("model:move_down_button")
    def _move_down_button_clicked(self, event):
        self.move_capture(1)

    # ------------------------------------------------------------------ #
    # Delete — three routes into _remove_chain_row (route-table parity):   #
    # the toolbar button (selected row, else the last one), the table's    #
    # right-click Menu Action, and the Delete key over the pane.           #
    # ------------------------------------------------------------------ #
    def delete_capture(self):
        """Delete the selected chain row; with no selection, the last row
        (the protocol tree's delete-last quick-action convention)."""
        rows = self.model.chain_rows
        if not rows:
            return
        self._remove_chain_row(self.model.chain_selection or rows[-1])

    def delete_chain_row(self, info, rows):
        """Right-click 'Delete' on a chain row. TraitsUI calls the View
        handler (this controller) with the length-1 clicked-row list —
        the route table's RouteLayerTableHandler signature."""
        if rows:
            self._remove_chain_row(rows[0])

    def handle_delete_key(self, info, *args, **kwargs):
        """Delete keypress over the pane removes the SELECTED row only
        (no last-row fallback on a keystroke — route-view parity)."""
        if self.model.chain_selection is not None:
            self._remove_chain_row(self.model.chain_selection)

    def _remove_chain_row(self, row):
        if row not in self.model.chain_rows:
            return
        if self.model.chain_selection is row:
            self.model.chain_selection = None
        # In-place removal fires the items observer above, which persists
        # the shrunken chain (attached cell or free-mode stash).
        self.model.chain_rows.remove(row)

    # ------------------------------------------------------------------ #
    # Add                                                                   #
    # ------------------------------------------------------------------ #
    def add_capture(self):
        """Append a new row seeded from the panel's current values,
        select it (re-loading it into the panel — a no-op), and persist
        the chain; the push derives the new row's label from its tag,
        wavelength (a mix row also takes the panel's shares), and
        position."""
        row = FluorescenceChainRow(
            image_tag=self.model.image_tag,
            wavelength=self.model.wavelength,
            intensity=self.model.intensity,
            frequency=self.model.frequency,
            exposure=self.model.exposure,
            gain=self.model.gain,
            camera_lead_time_ms=self.model.camera_lead_time_ms,
            auto_exposure=self.model.auto_exposure,
            auto_gain=self.model.auto_gain,
            capture_start=self.model.capture_start,
            capture_end=self.model.capture_end,
            proportions=self.model.led_proportions(),
        )
        self.model.chain_rows = self.model.chain_rows + [row]
        self.model.chain_selection = row
        self._push_chain_to_step()

    # ------------------------------------------------------------------ #
    # Free-mode attach flow                                                #
    # ------------------------------------------------------------------ #
    @staticmethod
    def _step_display_context(cells):
        """The selected step's description + 1-indexed dotted id, from
        the broadcast's `name`/`id` cells (`id` carries the 0-indexed
        path — a tuple in-process, a list off the wire)."""
        name = cells.get("name")
        path = cells.get("id") or ()
        return (
            name if isinstance(name, str) else "",
            ".".join(str(i + 1) for i in path),
        )

    @staticmethod
    def _selected_step_ids(msg):
        """row_selected's `selected_step_ids`; a core predating the field
        has no such attribute on its message model, which reads as []
        (the primary alone — `target_step_ids`)."""
        return list(getattr(msg, "selected_step_ids", None) or [])

    def _attach_to_step(self, msg, entries):
        """Adopt `entries` (a list[ChainEntry]) as the pane's chain,
        attached to the selection in row_selected `msg` (primary
        `msg.step_id`), and push the write-back to every target step."""
        (self.model.attached_step_desc, self.model.attached_step_dotted) = (
            self._step_display_context(msg.cells)
        )
        self.model.attached_step_id = msg.step_id
        self.model.selected_step_ids = self._selected_step_ids(msg)
        self.model.attached_group_id = ""
        self.model.chain_selection = None
        self.model.chain_rows = [FluorescenceChainRow.from_entry(e) for e in entries]
        self._push_chain_to_step()

    def _load_step_chain(self, msg):
        """Plain step selection: no free-mode captures were in play, so
        just load the primary step's own stored chain (`msg.cells` — the
        tree sends only the current row's cells, so with several steps
        selected the others' chains are not shown; the first edit writes
        the primary's chain to all of them).

        A panel edit on this same attached step publishes set_cell, which
        the tree applies and then rebroadcasts PROTOCOL_TREE_ROW_SELECTED
        for the still-selected step — that echo lands right back here. If
        the selection is unchanged and the incoming chain matches what
        `chain_rows` already holds, this is that echo (not a genuine
        external change): skip the reload so `chain_selection` survives
        it. A changed selection (same primary, steps added or dropped)
        reloads like a fresh selection."""
        # Display context first — idempotent for the echo case below, and
        # it keeps the burst-folder naming fresh across rebroadcasts.
        (self.model.attached_step_desc, self.model.attached_step_dotted) = (
            self._step_display_context(msg.cells)
        )
        entries = parse_chain(msg.cells.get(FLUORESCENCE_CHAIN_COLUMN_ID))
        same_selection = (
            msg.step_id == self.model.attached_step_id
            and self._selected_step_ids(msg) == self.model.selected_step_ids
        )

        if same_selection:
            same = [e.model_dump() for e in entries] == [
                r.to_entry_dict() for r in self.model.chain_rows
            ]
            # A DIFFERING echo right after our own push is a STALE echo
            # of a superseded local edit (rapid edits — slider drags —
            # outrun the tree's async rebroadcasts); reloading from it
            # would clobber the newer value and drop the row selection.
            recently_pushed = (
                time.monotonic() - self._last_local_push < SELF_EDIT_ECHO_WINDOW_S
            )
            if same or recently_pushed:
                return

        self.model.attached_step_id = msg.step_id
        self.model.selected_step_ids = self._selected_step_ids(msg)
        self.model.attached_group_id = ""
        self.model.chain_selection = None
        self.model.chain_rows = [FluorescenceChainRow.from_entry(e) for e in entries]

    def _enter_free_mode(self):
        """Group selected, or nothing selected: restore the free-mode
        stash into the visible chain."""
        self.model.attached_step_id = ""
        self.model.selected_step_ids = []
        self.model.attached_group_id = ""
        self.model.attached_step_desc = ""
        self.model.attached_step_dotted = ""
        self.model.chain_selection = None
        self.model.chain_rows = list(self.model.free_chain)

    @staticmethod
    def _confirm_discard_free_chain(n):
        """Ask once before the attach dialog's Discard drops ``n`` unsaved
        free-mode captures; True only for an explicit Discard."""
        answer = confirm(
            None,
            f"Discard the {n} free-mode capture{'s' if n != 1 else ''}? "
            f"They are not saved anywhere.",
            title="Discard Capture Chain",
            yes_label="Discard",
            no_label="Keep",
        )

        return answer == YES

    def _clear_free_chain(self):
        """After a free-mode chain has been attached, handed off to a
        brand-new step, or discarded, it no longer needs stashing. If the
        pane is still showing free mode — the "New step" and "Discard"
        cases — the visible chain empties too (documented deviation for
        New step, where the new step's uuid is not yet known: the pane
        does not auto-follow it; the next click on it loads the chain)."""
        self.model.free_chain = []
        if self.model.attached_step_id == "":
            self.model.chain_rows = []

    def _on_tree_row_selected(self, event):
        """React to the tree's PROTOCOL_TREE_ROW_SELECTED broadcast
        (ferried from the worker-thread listener via
        `live_state.tree_row_selected`, dispatch="ui" hooked in init()).
        A free-mode chain with unsaved captures blocks a switch to a
        step/group until the operator resolves the attach dialog — safe
        to be modal here since this observer runs on the GUI thread,
        never inside a table commit.

        A step offers Append / Replace / New step / Discard, a group
        New step / Discard. Discard drops the free chain (after a confirm)
        and then follows the selection as if no chain were in play;
        Cancel, or Keep at that confirm, leaves the chain unattached."""
        # Mid-run, the free chain is treated as empty: no dialog fires and
        # nothing clears it. A run-time click / nav button still delivers
        # this message; Microdrop silently drops the mid-run set_cell/
        # add_step publish an Append/Replace/New-step would fire, which
        # would otherwise clear free_chain while the write never lands.
        # The pane simply mirrors the selection passively until the run
        # ends, and the stash survives (neither `_load_step_chain` nor
        # `_enter_free_mode` touch `free_chain`).
        free = (
            list(self.model.free_chain)
            if self.model.attached_step_id == "" and not self.model.protocol_running
            else []
        )
        msg = event.new
        if msg.step_id:
            if free:
                n = len(free)
                choice = choose(
                    None,
                    f"The free-mode chain holds {n} capture"
                    f"{'s' if n != 1 else ''}. Attach to the selected step?",
                    title="Attach Capture Chain",
                    choices=["Append", "Replace", "New step", "Discard"],
                )

                if choice is None:
                    return  # chain stays unattached

                if choice == "Discard":
                    # Keep returns like Cancel; a confirmed discard drops
                    # the stash and follows the tree like a plain selection.
                    if not self._confirm_discard_free_chain(n):
                        return

                    self._clear_free_chain()
                    self._load_step_chain(msg)

                    return

                if choice == "New step":
                    protocol_tree_add_step_publisher.publish(
                        after_step_id=msg.step_id,
                        cells={
                            FLUORESCENCE_CHAIN_COLUMN_ID: dump_chain(
                                [ChainEntry(**r.to_entry_dict()) for r in free]
                            )
                        },
                        name="Step (capture chain)",
                    )
                    self._clear_free_chain()
                    return  # pane returns to empty free mode
                existing = parse_chain(msg.cells.get(FLUORESCENCE_CHAIN_COLUMN_ID))
                if choice == "Append":
                    # No collision handling needed: the attach's push
                    # re-derives every label from its merged position.
                    merged = existing + [ChainEntry(**r.to_entry_dict()) for r in free]
                else:  # Replace
                    merged = [ChainEntry(**r.to_entry_dict()) for r in free]

                # With several steps selected both choices write the one
                # merged chain to all of them: Append extends the
                # primary's chain, Replace overwrites every step's.
                self._attach_to_step(msg, merged)
                self._clear_free_chain()
                return

            self._load_step_chain(msg)  # plain selection
        elif msg.group_id:
            if free:
                n = len(free)
                choice = choose(
                    None,
                    f"The free-mode chain holds {n} capture"
                    f"{'s' if n != 1 else ''}. Add it as a new step in "
                    f"this group?",
                    title="Attach Capture Chain",
                    choices=["New step", "Discard"],
                )  # group: no step to Append to / Replace

                # Cancel, or Keep at the discard confirm, enters free mode
                # with the stash intact; a confirmed discard empties it.
                if choice == "Discard" and self._confirm_discard_free_chain(n):
                    self._clear_free_chain()

                if choice == "New step":
                    protocol_tree_add_step_publisher.publish(
                        group_id=msg.group_id,
                        cells={
                            FLUORESCENCE_CHAIN_COLUMN_ID: dump_chain(
                                [ChainEntry(**r.to_entry_dict()) for r in free]
                            )
                        },
                        name="Step (capture chain)",
                    )
                    self._clear_free_chain()
                    return
            self._enter_free_mode()
        else:
            self._enter_free_mode()

    # ------------------------------------------------------------------ #
    # Live protocol-run mirror (pane is publish-suppressed during a run)   #
    # ------------------------------------------------------------------ #
    def _on_protocol_step_applied(self, event):
        """The running protocol is firing an entry: show the executing
        step's chain, highlight the firing entry, and reflect its params +
        the light on. Setting ``chain_selection`` drives `_load_selected_row`
        (params mirror + table highlight); every hardware publish it would
        trigger is suppressed by ``protocol_running``, so nothing reaches the
        board. Runs on the GUI thread (live_state observer, dispatch="ui")."""
        payload = event.new
        step_uuid = payload.get("step_uuid", "")
        rows = [
            FluorescenceChainRow.from_entry(entry)
            for entry in parse_chain(payload.get("chain") or [])
        ]
        # The mirror tracks the one executing step, never a selection.
        self.model.selected_step_ids = []

        # Replace the table only when the executing step's chain changed —
        # don't thrash the TableEditor on every entry of the same step.
        if step_uuid != self.model.attached_step_id or [
            r.to_entry_dict() for r in self.model.chain_rows
        ] != [r.to_entry_dict() for r in rows]:
            self.model.attached_step_id = step_uuid
            self.model.attached_group_id = ""
            self.model.chain_rows = rows
        firing_label = payload.get("firing_label", "")
        self.model.chain_selection = next(
            (r for r in self.model.chain_rows if r.label == firing_label), None
        )
        self.model.light_on = bool(payload.get("light_on"))

    def _on_protocol_session_active(self, event):
        """Session start: show the LED board as streaming, matching the
        camera the run just opened — the pane is publish-suppressed during a
        run (`protocol_running`), so this only updates the visual state, no
        board command — and turn the Device View Camera Feed on if it is
        off, noting in live_state that the run did. Session end: turn the
        feed back off only if the run turned it on (an operator's own
        choice is left alone), and drop the live mirror — stream off, light
        off, nothing highlighted, so the pane reflects the idle board."""
        self.model.stream_active = bool(event.new)

        if event.new:
            if not self.model.device_viewer_stream:
                self.model.device_viewer_stream = True
                fluorescence_live_state.device_viewer_stream_enabled_by_run = True

            return

        if fluorescence_live_state.device_viewer_stream_enabled_by_run:
            self.model.device_viewer_stream = False
            fluorescence_live_state.device_viewer_stream_enabled_by_run = False

        self.model.chain_selection = None
        self.model.light_on = False

    # ------------------------------------------------------------------ #
    # Run Capture                                                          #
    # ------------------------------------------------------------------ #
    def _start_burst(self, entries):
        """Fire ``entries`` as a burst off the GUI thread, folder-named
        for the attached step (description + dotted id, from the
        row_selected name/id cells) or free mode when unattached; "step"
        backstops an attached step whose broadcast lacked those cells.
        ``capture_service`` needs the camera stack, so the import stays
        lazily deferred inside this method — never at module load time
        (also what keeps it mockable via sys.modules in tests).

        Refused while another burst runs: both would drive the same LEDs."""
        if self.model.burst_running:
            return

        from fluorescence_controls_ui import capture_service

        step_desc = self.model.attached_step_desc or None
        dotted_id = self.model.attached_step_dotted or None
        if self.model.attached_step_id and not (step_desc or dotted_id):
            step_desc = "step"

        def _run():
            failure = ""

            try:
                capture_service.run_burst(
                    entries, step_desc=step_desc, dotted_id=dotted_id
                )
            except Exception as e:
                logger.error(f"Capture burst failed: {e}")
                failure = str(e) or type(e).__name__

            GUI.invoke_later(self._burst_finished, failure)

        light_was_on = self.model.light_on
        self.model.burst_running = True

        try:
            # The burst drives the LEDs from here and ends with all of them
            # off. No off request: unordered, it could put out the burst's
            # first LED. With the stream off the toggle is only staged and
            # keeps its state.
            if self.model.stream_active:
                self.model.light_on = False

            threading.Thread(target=_run, daemon=True).start()
        except Exception as e:
            logger.error(f"Capture burst could not start: {e}")
            # Nothing reached the board: the light is as it was.
            self.model.light_on = light_was_on
            self._burst_finished(str(e) or type(e).__name__)

    def _burst_finished(self, failure):
        """GUI thread, after a burst: it left every LED off, so a light the
        user turned on meanwhile is lit with the panel's current settings (a
        protocol started meanwhile drives the LEDs itself), and a
        ``failure`` reason is shown."""
        self.model.burst_running = False
        light_wanted = self.model.stream_active and self.model.light_on

        if light_wanted and not self.model.protocol_running:
            self._publish_lighting(exclusive=True)

        if failure:
            error(
                None,
                f"The capture stopped before it finished: {failure}\n\n"
                f"Images saved before that are kept.",
                title="Capture Failed",
            )

    def run_capture(self):
        """Burst the current chain's TICKED entries."""
        if self.model.protocol_running:
            return
        entries = ticked(
            [ChainEntry(**r.to_entry_dict()) for r in self.model.chain_rows]
        )
        if not entries:
            return
        self._start_burst(entries)

    def capture_selected(self):
        """Capture ONLY the selected row, now, ticked or not (`run` is
        forced on for this one-shot; the row's stored tick is untouched)."""
        row = self.model.chain_selection
        if self.model.protocol_running or row is None:
            return
        self._start_burst([ChainEntry(**{**row.to_entry_dict(), "run": True})])

    # ------------------------------------------------------------------ #
    # Reposition — drag-reorder is disabled (TableEditor drops fire        #
    # remove+insert as separate list events, racing the per-mutation       #
    # persistence into losing rows); a whole-list swap has no such         #
    # intermediate state.                                                  #
    # ------------------------------------------------------------------ #
    def move_capture(self, offset):
        """Swap the selected row ``offset`` positions (list-boundary
        no-op); labels re-derive from the new positions on push."""
        rows = list(self.model.chain_rows)
        row = self.model.chain_selection
        if row is None or row not in rows:
            return
        i = rows.index(row)
        j = i + offset
        if not 0 <= j < len(rows):
            return
        rows[i], rows[j] = rows[j], rows[i]
        self.model.chain_rows = rows  # reassignment: no items event
        # The table rebuilt from the reassignment and dropped its visual
        # highlight while the trait still holds `row` — a plain re-assign
        # would be a no-change event the editor never sees. Force a real
        # change cycle so the editor re-selects the moved row.
        self.model.chain_selection = None
        self.model.chain_selection = row
        self._push_chain_to_step()
