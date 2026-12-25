# (C) Copyright 2024-2026 Blue Ocean Technologies, Inc., Toronto, ON
# All rights reserved.
#
# This software is provided without warranty under the terms of the AGPL-3.0
# license included in LICENSE and may be redistributed only under the
# conditions described in the aforementioned license. The license is also
# available online at https://www.gnu.org/licenses/agpl-3.0.txt
#
# Thanks for using Microdrop open source!

# Enthought library imports.
from traits.api import (
    Bool,
    Button,
    Dict,
    Event,
    Instance,
    Int,
    List,
    Property,
    Range,
    Str,
    observe,
)
from traits.observation.api import parse

# Microdrop package imports.
from fluorescence_controller.datamodels import scaled_duty
from fluorescence_controller.led_channels import live_led_names
from template_status_and_controls.base_model import BaseStatusModel

# Microdrop utils imports.
from microdrop_utils.traitsui_qt_helpers import RangeWithViewHints

# Local imports.
from .cameras.consts import ASI_GAIN_MAX, ASI_GAIN_MIN
from .chain_model import CapturePhases, FluorescenceChainRow
from .consts import (
    CAMERA_LEAD_TIME_MS_DEFAULT,
    CAMERA_LEAD_TIME_MS_MAX,
    CAMERA_LEAD_TIME_MS_MIN,
    EXPOSURE_DEFAULT,
    EXPOSURE_MS_MAX,
    EXPOSURE_MS_MIN,
    FREQUENCY_DEFAULT,
    GAIN_DEFAULT,
    INTENSITY_DEFAULT,
    LED_DUTY_MAX,
    LED_DUTY_MIN,
    LED_FREQUENCY_MAX,
    LED_FREQUENCY_MIN,
    LED_PROPORTION_DEFAULT,
    LED_PROPORTION_LABEL_TRAITS,
    LED_PROPORTION_MAX,
    LED_PROPORTION_MIN,
    LED_PROPORTION_TRAITS,
    LED_WAVELENGTHS,
    MULTI_CHANNEL,
    PERSISTED_CONTROL_TRAITS,
    connected_color,
    disconnected_color,
    halted_color,
)
from .preferences import FluorescencePreferences

# Logger import.
from logger.logger_service import get_logger

logger = get_logger(__name__)


class FluorescenceStatusModel(BaseStatusModel, CapturePhases):
    """Model for fluorescence LED controls (port of the standalone app's
    per-mode brightfield/fluorescence LED state).

    A single LED/camera param set now drives whichever chain row is being
    edited (the mode/br_/fl_ split is gone — see the capture-chain design);
    the master light toggle applies it directly, with no mode gating.
    The protocol phase(s) a capture fires in (`capture_start` /
    `capture_end`, edited per row like every other param) come from
    `CapturePhases`, which keeps at least one of them on.
    """

    DISCONNECTED_COLOR = Str(disconnected_color)
    # No "connected but no chip" sub-state on the LED board — the base model
    # parks connected devices on CONNECTED_NO_DEVICE_COLOR until a DropBot
    # chip_inserted signal that never comes, so connected maps straight to green.
    CONNECTED_NO_DEVICE_COLOR = Str(connected_color)
    CONNECTED_COLOR = Str(connected_color)
    HALTED_COLOR = Str(halted_color)

    # Board identity (from the led_help probe on connect).
    board_id_text = Str("-")

    # Latest ack/telemetry line from the board.
    last_reading = Str("-")

    # Master light toggle (the standalone light button).
    light_on = Bool(False)

    # Master gate paralleling the heater pane's stream toggle: while off,
    # the pane sends the LED board no commands — lighting edits are staged
    # and applied when the stream starts. Deliberately not persisted (the
    # board always starts silent), like light_on.
    stream_active = Bool(False, desc="LED board control active")

    #: True while a pane capture burst drives the LEDs: lighting edits are
    #: staged until it ends, and no second burst starts. Written on the GUI
    #: thread only.
    burst_running = Bool(False)

    # Fired by the controller when a lighting edit is staged because the
    # stream is off; the dock pane shows a one-time warning in response.
    stream_off_edit_warning = Event()

    # Render the live ASI feed in the device viewer's video layer. On by
    # default; uncheck for a smoother GUI — full-resolution sensor frames
    # under the electrodes cost rendering time, and the image viewer pane
    # previews captures regardless. A run with a fluorescence chain turns it
    # on for the run and back off at the end if it was off.
    device_viewer_stream = Bool(True)

    # Software auto-exposure / auto-gain: the capture thread converges the
    # frame brightness on the Auto-tab target (advanced camera pane) within
    # its limits; the manual sliders are ignored (and disabled) while on.
    auto_exposure = Bool(True)
    auto_gain = Bool(True)

    # Single LED/camera param set (defaults match the old brightfield row).
    # Chain-row labels are DERIVED (image_tag_wavelength_index, read-only
    # in the table); the panel edits only this optional tag.
    image_tag = Str("")

    #: The connected board's light-channel names in led-index order: its
    #: BOARD_ID "leds", else LED_WAVELENGTHS. Starts from the stored names
    #: so a persisted choice survives until the board announces itself.
    led_names = List(Str)

    #: The wavelength combo's choices: every channel, then MULTI_CHANNEL.
    wavelength_choices = Property(List(Str), observe="led_names.items")

    #: How many Multi-Channel share rows the board has.
    led_channel_count = Property(Int, observe="led_names.items")

    #: One of `wavelength_choices` — a channel name, or MULTI_CHANNEL to
    #: drive the per-channel proportion mix. A name the board lacks is
    #: shown as the saved preference, else the board's first channel
    #: (`_show_board_channels`).
    wavelength = Str(LED_WAVELENGTHS[0])

    #: True while `wavelength` follows the channel list rather than the
    #: operator: a display-only change, never saved as the preference and
    #: kept out of chain rows and the light by the controller.
    following_board_channels = Bool(False)

    #: True while the panel drives (and edits rows as) the Multi-Channel mix.
    multi_channel = Property(Bool, observe="wavelength")
    intensity = Range(
        LED_DUTY_MIN,
        LED_DUTY_MAX,
        value=INTENSITY_DEFAULT,
        mode="slider",
        desc="LED duty to apply (%)",
    )
    frequency = Range(
        LED_FREQUENCY_MIN,
        LED_FREQUENCY_MAX,
        value=FREQUENCY_DEFAULT,
        mode="xslider",
        desc="LED PWM frequency (Hz)",
    )
    exposure = RangeWithViewHints(
        float(EXPOSURE_MS_MIN),
        float(EXPOSURE_MS_MAX),
        value=float(EXPOSURE_DEFAULT),
        desc="camera exposure (milliseconds)",
    )
    gain = Range(
        ASI_GAIN_MIN,
        ASI_GAIN_MAX,
        value=GAIN_DEFAULT,
        mode="slider",
        desc="camera gain",
    )
    # Same arrowed range-shifting slider as `frequency` (xslider): the
    # arrows step the visible window by decades across 0-60000 ms.
    camera_lead_time_ms = Range(
        CAMERA_LEAD_TIME_MS_MIN,
        CAMERA_LEAD_TIME_MS_MAX,
        value=CAMERA_LEAD_TIME_MS_DEFAULT,
        mode="xslider",
        desc="wait before the frame grab, for exposure/gain to settle (ms)",
    )

    preferences = Instance(FluorescencePreferences, FluorescencePreferences())

    #: Guards the two-way preferences sync against echoing its own writes
    #: (declared trait, so the pull observer can read it in any ordering).
    _self_preference_change = Bool(False)

    def traits_init(self):
        logger.debug(
            "Fluorescence Status Model: Initial fluorescence preferences to model sync"
        )

        self._self_preference_change = True
        self.trait_set(
            **{
                key: self.preferences.trait_get(key)[key]
                for key in PERSISTED_CONTROL_TRAITS
            }
        )
        # private trait to stop pull preference observer acting on self updates
        self._self_preference_change = False

        self._show_board_channels()

    # ------------------------------------------------------------------ #
    # Collapsible-section switches (view headers toggle these)             #
    # ------------------------------------------------------------------ #
    show_status = Bool(True, desc="Expand the Status section")
    show_control = Bool(True, desc="Expand the Control section")
    show_params = Bool(True, desc="Expand the LED/camera params section")
    #: Session-only like the other sections: expanded the first time the
    #: mode is entered, then left as the operator last set it.
    show_multi_channel = Bool(True, desc="Expand the Multi-Channel mix section")

    def _get_multi_channel(self):
        return self.wavelength == MULTI_CHANNEL

    def _led_names_default(self):
        return list(live_led_names())

    def _get_wavelength_choices(self):
        return [*self.led_names, MULTI_CHANNEL]

    def _get_led_channel_count(self):
        return len(self.led_names)

    @observe("led_names.items")
    def _follow_board_channels(self, event):
        self._show_board_channels()

    def _show_board_channels(self):
        """Relabel the share rows for the board, and show a choice it has
        no channel for as the saved preference (the operator's choice when
        its board returns), else as the board's first channel. Display
        only: the saved preference is left as it is."""
        self._label_proportion_rows()

        if self.wavelength in self.wavelength_choices:
            return

        saved = self.preferences.wavelength
        shown = saved if saved in self.wavelength_choices else self.led_names[0]

        self.following_board_channels = True

        try:
            self.wavelength = shown
        finally:
            self.following_board_channels = False

    def _label_proportion_rows(self):
        """Name each share row after its channel; rows past the board's
        channels are hidden by the view and left blank."""
        names = [*self.led_names, *[""] * len(LED_PROPORTION_LABEL_TRAITS)]

        self.trait_set(
            **{
                label: f"{name} (%)" if name else ""
                for label, name in zip(LED_PROPORTION_LABEL_TRAITS, names)
            }
        )

    @property
    def led_index(self) -> int:
        return self.led_names.index(self.wavelength)

    def led_intensities(self):
        """Return the Multi-Channel mix: led index -> duty at the current
        intensity, every channel listed (0 = off) so a mix applied after a
        single-channel set leaves nothing else glowing."""
        return {
            index: scaled_duty(self.intensity, proportion)
            for index, proportion in self.led_proportions().items()
        }

    def led_proportions(self):
        """Return the Multi-Channel shares of the board's channels: led
        index -> proportion (%)."""
        names = LED_PROPORTION_TRAITS[: self.led_channel_count]

        return {index: getattr(self, name) for index, name in enumerate(names)}

    # ------------------------------------------------------------------ #
    # Multi-Channel mix presets                                            #
    # ------------------------------------------------------------------ #
    #: Saved mixes: name -> shares in the `led_proportions()` shape.
    #: Persisted whole through PERSISTED_CONTROL_TRAITS; the controller
    #: always reassigns it, so every save/delete reaches the preferences.
    led_mix_presets = Dict(Str, Dict(Int, Int))
    #: Name the next save files the panel's shares under (an existing
    #: preset of that name is overwritten).
    led_mix_preset_name = Str("")
    #: The picked preset ("" = none); the controller applies a pick to the
    #: share sliders. Session-only, like the section switches.
    led_mix_preset = Str("")
    #: Picker choices: "" (no preset), then the saved names in order.
    led_mix_preset_choices = Property(List(Str), observe="led_mix_presets.items")
    save_led_mix_preset_button = Button("add")
    delete_led_mix_preset_button = Button("remove")

    def _get_led_mix_preset_choices(self):
        return ["", *sorted(self.led_mix_presets)]

    # ------------------------------------------------------------------ #
    # Capture-chain state                                                  #
    # ------------------------------------------------------------------ #
    #: The chain currently shown in the table: either a step/group's
    #: attached chain, or `free_chain` while `attached_step_id == ""`.
    chain_rows = List(Instance(FluorescenceChainRow))
    #: The selected row (the TableEditor's `selected=` binds an object,
    #: not an index).
    chain_selection = Instance(FluorescenceChainRow)
    #: uuid of the PRIMARY protocol step `chain_rows` is attached to — the
    #: tree's current row (row_selected's `step_id`); "" = free mode. The
    #: chain loads from it and Run Capture names bursts after it. It is the
    #: current row rather than the first selected because the tree echoes
    #: a set_cell back (row_selected rebroadcast) only for its current
    #: row, and the pane's echo guard matches that echo to this id.
    attached_step_id = Str("")
    #: Every step the tree has selected, in tree order (row_selected's
    #: `selected_step_ids`; [] from a core that predates it). Chain edits
    #: are written to all of them — see `target_step_ids`.
    selected_step_ids = List(Str)
    #: The steps each chain persist writes to: the selection when it
    #: holds the primary, else the primary alone (an older core, or a
    #: Ctrl-click that deselected the current row); [] in free mode.
    target_step_ids = Property(
        List(Str), observe="[attached_step_id,selected_step_ids]"
    )
    #: Pane status line naming the attached step(s), e.g.
    #: "Attached: Step 1.2 (+2 steps)"; blank in free mode.
    attached_status_text = Property(
        Str, observe="[attached_step_id,attached_step_dotted,selected_step_ids]"
    )
    #: uuid of the protocol step-group `chain_rows` is attached to.
    attached_group_id = Str("")
    #: Display context of the attached step, read from the row_selected
    #: broadcast's `name`/`id` cells — names a pane-initiated burst folder
    #: exactly like a protocol-run burst (`<desc>_<dotted>_<utc>`).
    attached_step_desc = Str("")
    attached_step_dotted = Str("")
    #: The unattached stash, shown whenever `attached_step_id == ""`.
    free_chain = List(Instance(FluorescenceChainRow))

    # Chain-table buttons (Qt-free `Button` traits, same convention as the
    # advanced-camera pane's "Defaults" buttons): the view fires these on
    # click, the controller observes them and runs the actual add/run
    # logic (`FluorescenceControlsController.add_capture`/`run_capture`) —
    # that logic needs controller-level access (chain write-back,
    # threading), so it stays out of the model.
    # Button labels are Material Symbols glyph names: the app-wide
    # BASE_BUTTON_STYLE puts the icon font on every QPushButton, so a
    # Button("play_circle") renders as a glyph — same scheme as the route
    # view's run_controls (device_viewer/models/route.py:203-208).
    add_capture_button = Button("add")
    run_capture_button = Button("play_circle")
    delete_capture_button = Button("delete")
    #: Capture ONLY the selected row now (Run Capture bursts all ticked).
    capture_selected_button = Button("photo_camera")
    #: Reposition the selected row (drag-reorder is disabled: TableEditor
    #: drops fire remove+insert as separate list events, which raced the
    #: per-mutation persistence into losing rows).
    move_up_button = Button("arrow_upward")
    move_down_button = Button("arrow_downward")

    def _get_target_step_ids(self):
        if not self.attached_step_id:
            return []

        if self.attached_step_id in self.selected_step_ids:
            return list(self.selected_step_ids)

        return [self.attached_step_id]

    def _get_attached_status_text(self):
        if not self.attached_step_id:
            return ""

        step = (
            f"Step {self.attached_step_dotted}" if self.attached_step_dotted else "step"
        )
        others = len(self.target_step_ids) - 1

        if others:
            return f"Attached: {step} (+{others} step{'s' if others != 1 else ''})"

        return f"Attached: {step}"

    @observe(f"[{','.join(PERSISTED_CONTROL_TRAITS)}]", post_init=True)
    def _push_preferences(self, event):
        if self.following_board_channels:
            return

        logger.debug(f"Fluorescence Status Model: Saving preferences event: {event}")
        self._self_preference_change = True
        self.preferences.trait_set(**{event.name: event.new})
        self._self_preference_change = False

    @observe(
        parse("preferences").match(lambda name, trait: name in PERSISTED_CONTROL_TRAITS)
    )
    def _pull_preferences(self, event):
        if not self._self_preference_change:
            logger.debug(
                "Fluorescence Status Model: Syncing changed preferences "
                f"values into model: {event}"
            )
            self.trait_set(**{event.name: event.new})


# Multi-Channel proportions, one Range trait per LED channel (generated from
# LED_PROPORTION_TRAITS so they follow the channel list); persisted through
# PERSISTED_CONTROL_TRAITS like the other control values.
for _index, _name in enumerate(LED_PROPORTION_TRAITS):
    FluorescenceStatusModel.add_class_trait(
        _name,
        Range(
            LED_PROPORTION_MIN,
            LED_PROPORTION_MAX,
            value=LED_PROPORTION_DEFAULT,
            mode="slider",
            desc=f"share of the intensity driving light channel {_index} (%)",
        ),
    )

# Each share row's label: its channel's name on the connected board.
for _label in LED_PROPORTION_LABEL_TRAITS:
    FluorescenceStatusModel.add_class_trait(_label, Str())
