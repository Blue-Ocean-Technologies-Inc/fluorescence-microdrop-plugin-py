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
from traitsui.api import (
    EnumEditor,
    HGroup,
    Item,
    Label,
    Readonly,
    TableEditor,
    TextEditor,
    UItem,
    VGroup,
    View,
)
from traitsui.key_bindings import KeyBinding, KeyBindings
from traitsui.menu import Action, Menu

# Microdrop utils imports.
from microdrop_utils.traitsui_qt_helpers import (
    CustomCheckboxColumn,
    IconButtonEditor,
    IconToggleEditor,
    InPlaceToggleEditor,
    ObjectColumn,
)

# Local imports.
from .consts import LED_PROPORTION_LABEL_TRAITS, LED_PROPORTION_TRAITS


# Every section is collapsible: an arrow glyph acts as the section header and
# the bordered group below it is shown only while its `show_*` trait is
# ticked (same structure as the heater controls pane).
def _collapse_header(trait, label):
    """A section header row: a Material arrow glyph that expands / collapses
    the section by toggling ``trait``, followed by the section's label."""
    return HGroup(
        UItem(trait, editor=IconToggleEditor()),
        Label(label),
    )


# Connection / board identity / last board ack.
status_group = VGroup(
    Readonly("connection_status_text", label="Connection"),
    Readonly("board_id_text", label="Board"),
    Readonly("last_reading", label="Log"),
    visible_when="show_status",
    show_border=True,
)

# Master light toggle + device-viewer stream checkbox. The mode selector
# (br/fl/dual) is gone (issue #6): a single LED/camera param set now drives
# whichever chain row is being edited.
control_group = VGroup(
    HGroup(
        UItem(
            "light_on",
            editor=InPlaceToggleEditor(on_label="Light On", off_label="Light Off"),
            enabled_when="connected",
        ),
        # Master gate for the pane's LED board commands (heater stream
        # toggle parity): while off, lighting edits are staged.
        UItem(
            "stream_active",
            editor=InPlaceToggleEditor(on_label="Stream On", off_label="Stream Off"),
            enabled_when="connected",
        ),
    ),
    # Live ASI preview in the device viewer — independent of the LED
    # board connection (it only needs the camera), hence no
    # enabled_when.
    Item("device_viewer_stream", label="Device View Camera Feed"),
    visible_when="show_control",
    show_border=True,
)

# Multi-Channel mix: one share per LED channel, shown only while the
# wavelength choice is Multi-Channel. Same Range widgets as the intensity
# knob, which stays the single brightness control for the whole mix.
MULTI_CHANNEL_TOOLTIP = (
    "Share of the Intensity this LED runs at: duty = Intensity x share / 100, "
    "rounded; 0 keeps it off. The board has no total-output limit, so the "
    "mix is applied as set."
)

# Presets under the sliders: save the shares under a typed name (add), and
# pick a saved mix to load it onto the sliders (remove deletes the pick).
led_mix_preset_save_row = HGroup(
    Item(
        "led_mix_preset_name",
        label="Save As",
        editor=TextEditor(placeholder="Preset name"),
        tooltip="Name to save the current shares under; an existing preset "
        "of that name is overwritten",
    ),
    UItem(
        "save_led_mix_preset_button",
        editor=IconButtonEditor(glyph="add", tooltip="Save the shares as a preset"),
        enabled_when="led_mix_preset_name.strip()",
    ),
)

led_mix_preset_pick_row = HGroup(
    Item(
        "led_mix_preset",
        label="Preset",
        editor=EnumEditor(name="led_mix_preset_choices"),
        tooltip="Load a saved mix onto the sliders",
    ),
    UItem(
        "delete_led_mix_preset_button",
        editor=IconButtonEditor(glyph="remove", tooltip="Delete the picked preset"),
        enabled_when="led_mix_preset",
    ),
)

# One share row per channel of the connected board: rows past its channel
# count hide, and each row's label is the board's name for that channel.
multi_channel_group = VGroup(
    _collapse_header("show_multi_channel", "Multi-Channel Mix"),
    VGroup(
        *[
            HGroup(
                UItem(label, style="readonly"),
                UItem(name, tooltip=MULTI_CHANNEL_TOOLTIP),
                visible_when=f"led_channel_count > {index}",
            )
            for index, (name, label) in enumerate(
                zip(LED_PROPORTION_TRAITS, LED_PROPORTION_LABEL_TRAITS)
            )
        ],
        led_mix_preset_save_row,
        led_mix_preset_pick_row,
        visible_when="show_multi_channel",
        show_border=True,
    ),
    visible_when="multi_channel",
)

# Single LED/camera param set (issue #6): replaces the old brightfield_group
# / fluorescence_group per-mode split. Doubles as the editor for whichever
# capture-chain row is selected (see the controller's panel<->row binding).
# The Auto checkboxes hand exposure/gain to the capture thread's brightness
# loop; the manual sliders disable while their auto is on.
params_group = VGroup(
    # The chain-row label is derived (image_tag_wavelength_index) and
    # read-only in the table; the panel edits only this optional tag.
    Item(
        "image_tag",
        label="Image Tag",
        tooltip="Optional tag prefixed to the derived capture label "
        "(tag_wavelength_index); leave empty for none",
    ),
    Item(
        "wavelength",
        label="Wavelength",
        editor=EnumEditor(name="wavelength_choices"),
        tooltip="One light channel of the connected board, or Multi-Channel to "
        "light several at once with the mix below",
    ),
    Item("intensity", label="Intensity (%)"),
    multi_channel_group,
    Item("frequency", label="Frequency (Hz)"),
    HGroup(
        Item("exposure", label="Exposure (ms)", enabled_when="not auto_exposure"),
        Item("auto_exposure", label="Auto"),
    ),
    HGroup(
        Item("gain", label="Gain", enabled_when="not auto_gain"),
        Item("auto_gain", label="Auto"),
    ),
    Item(
        "camera_lead_time_ms",
        label="Camera Lead Time (ms)",
        tooltip="Wait after the camera settings and LED settle, before the "
        "frame is grabbed, so exposure and gain have settled",
    ),
    # Protocol phase(s) the selected/added chain row captures in. Both may
    # be on (capture twice per step). Both toggles stay clickable: the
    # model keeps at least one on, so switching off the sole phase swaps
    # to the other. Timing only governs protocol runs — the manual Run
    # Capture buttons ignore it.
    HGroup(
        Label("Protocol Step Time of Capture:"),
        UItem(
            "capture_start",
            editor=InPlaceToggleEditor(on_label="Start", off_label="Start"),
        ),
        UItem(
            "capture_end",
            editor=InPlaceToggleEditor(on_label="End", off_label="End"),
        ),
    ),
    visible_when="show_params",
    show_border=True,
)


# Capture-chain table (issue #6), copied from the device viewer's route
# table (route_selection_view.py): the Run column is a glyph, not a Qt
# checkbox — CustomCheckboxColumn renders Material Symbols text and
# toggles the bool on click.
class RunColumn(CustomCheckboxColumn):
    def formatter(self, value):
        return "play_arrow" if value else "play_disabled"


# Right-click menu on a chain row (route-table Menu parity): the Action
# name dispatches to the View's handler — the pane's controller.
ChainRowMenu = Menu(
    Action(name="&Delete", action="delete_chain_row"),
)

chain_table_editor = TableEditor(
    columns=[
        # Derived (image_tag_wavelength_index) — read-only, route-table
        # name-column parity; authored only via the panel's Image Tag.
        ObjectColumn(
            name="label", label="Label", resize_mode="stretch", editable=False
        ),
        RunColumn(
            name="run",
            label="Run",
            editable=False,
            horizontal_alignment="center",
            width=16,
        ),
    ],
    menu=ChainRowMenu,
    show_lines=False,
    selected="chain_selection",
    sortable=False,
    # Drag-reorder is deliberately OFF: TableEditor drops fire
    # remove+insert as separate list events, which raced the
    # per-mutation persistence into losing rows — the up/down buttons
    # reposition via a single whole-list swap instead.
    reorderable=False,
    show_column_labels=True,
    show_row_labels=True,
)

#: The capture buttons grey out while anything else drives the LEDs.
CAPTURE_ENABLED_WHEN = "connected and not protocol_running and not burst_running"

# Glyph buttons above the table (route run_controls parity; IconButtonEditor
# because — unlike the DV sidebar — this pane gets no ancestor QSS that
# maps QPushButton text into the icon font). Add seeds a new row from the
# panel's params (controller.add_capture — no inline row factory, Add owns
# creation); Run Capture bursts the ticked rows; Delete removes the
# selected row, or the last one when nothing is selected.
_spacing = 16
chain_group = VGroup(
    # Which step(s) the chain is written to; blank in free mode.
    Readonly("attached_status_text", show_label=False),
    HGroup(
        HGroup(
            UItem(
                "add_capture_button",
                editor=IconButtonEditor(
                    glyph="add", tooltip="Add a capture from the panel's params"
                ),
            ),
            UItem(
                "delete_capture_button",
                editor=IconButtonEditor(
                    glyph="remove",
                    tooltip="Delete the selected capture (the last one when "
                    "nothing is selected)",
                ),
            ),
        ),
        Item(str(_spacing)),
        HGroup(
            UItem(
                "move_up_button",
                editor=IconButtonEditor(
                    glyph="arrow_upward", tooltip="Move the selected capture up"
                ),
            ),
            UItem(
                "move_down_button",
                editor=IconButtonEditor(
                    glyph="arrow_downward", tooltip="Move the selected capture down"
                ),
            ),
        ),
        Item(str(_spacing)),
        HGroup(
            UItem(
                "capture_selected_button",
                editor=IconButtonEditor(
                    glyph="photo_camera",
                    tooltip="Capture the selected row now (ticked or not)",
                ),
                enabled_when=CAPTURE_ENABLED_WHEN,
            ),
            UItem(
                "run_capture_button",
                editor=IconButtonEditor(
                    glyph="play_circle", tooltip="Run the ticked captures now"
                ),
                enabled_when=CAPTURE_ENABLED_WHEN,
            ),
        ),
    ),
    # Springy: the table takes the pane's leftover height; the controller's
    # init floors it at CHAIN_TABLE_MIN_VISIBLE_ROWS rows.
    UItem("chain_rows", editor=chain_table_editor, springy=True),
    show_border=True,
)


UnifiedView = View(
    VGroup(
        _collapse_header("show_status", "Status"),
        status_group,
        _collapse_header("show_control", "Control"),
        control_group,
        _collapse_header("show_params", "LED / Camera Params"),
        params_group,
        chain_group,
    ),
    # Resizable so the pane can be dragged larger/smaller; scrollable so the
    # contents stay reachable when the dock is shorter than the sections
    # plus the chain table's minimum rows.
    resizable=True,
    scrollable=True,
    # Route-view parity: Delete over the pane removes the selected chain
    # row (handler method lives on the controller — the View's handler).
    key_bindings=KeyBindings(
        KeyBinding(binding1="Delete", method_name="handle_delete_key"),
    ),
)
