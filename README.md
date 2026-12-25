# fluorescence-microdrop-plugin

[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-orange.json)](https://github.com/copier-org/copier)
[![Template](https://img.shields.io/badge/template-microdrop--plugin--template%40v0.1.1-blue)](https://github.com/Blue-Ocean-Technologies-Inc/microdrop-plugin-template)

MicroDrop fluorescence peripheral plugin: a USB light board, a ZWO ASI camera,
and the captures that use both, by hand or from a protocol. It mirrors the
heater/magnet plugin layout.

## Using fluorescence in MicroDrop

- Read **Help ▸ Tutorials ▸ Fluorescence Tutorial...** in the app. It covers
  the first capture, every setting, the capture chain, protocol runs, saved
  files and troubleshooting.
- Load or unload the plugin from **Tools ▸ Manage Plugins…**. Its two groups,
  the UI and the backend, are declared in `microdrop_plugin.toml`.
- Search for the light board, or upload its firmware, from
  **Tools ▸ Peripherals ▸ Fluorescence**.
- On Windows the camera needs the ZWO driver:
  **Help ▸ Install Fluorescence Camera Driver (Windows)...**.

## Packages

- `fluorescence_controller` (backend): serial driver for the light board.
- `fluorescence_controls_ui` (frontend): the controls pane with its capture
  chain, the Advanced Fluorescence Camera Controls pane, the status bar icon,
  the ASI camera source, the firmware upload dialog and the tutorial.
- `fluorescence_protocol_controls` (frontend): the Fluorescence protocol
  column, which runs a step's capture chain.

The tutorial's source is
`fluorescence_controls_ui/resources/fluorescence.src.html`. Build it with
`examples/tutorials/build_tutorial.py` from the MicroDrop source, and never
edit the built `fluorescence.html` by hand.

## Development

One-time setup per clone:

    pre-commit install --hook-type commit-msg --hook-type pre-commit

Releases are commitizen-driven from conventional commits; pushes to `main`
with release-worthy commits publish the conda package to
prefix.dev/microdrop-plugins (see `.github/workflows/publish.yml`).
