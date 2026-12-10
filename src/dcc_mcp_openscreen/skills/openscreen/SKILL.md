---
name: openscreen
description: >-
  Domain skill — record a bounded display or window capture and export, inspect,
  caption or pack OpenScreen projects through its typed headless CLI. Use for
  screen-capture discovery, recording, MP4/GIF export, project inspection and
  portable packing. Not for desktop UI automation — use dcc-cua / ui-control
  for on-screen interaction.
license: MIT
compatibility: "OpenScreen CLI with JSON output; dcc-mcp-core 0.20.14+"
allowed-tools: "python"
metadata:
  dcc-mcp:
    dcc: openscreen
    layer: domain
    version: "0.1.0"
    search-hint: "openscreen record screen capture display window export mp4 gif inspect project caption whisper pack sources demo"
    tags: "openscreen,screen-recording,capture,export,video,demo"
    tools: tools.yaml
---

# OpenScreen

Record and export OpenScreen projects through typed, bounded CLI operations.
Set `DCC_MCP_OPENSCREEN_PATH` when the `openscreen` executable is not on `PATH`.

This skill does not automate the desktop UI. Window selection and unsupported
UI actions remain owned by `dcc-cua` / `ui-control`.

## Workflow

1. Call `openscreen__sources` to list available displays, windows and microphones.
2. Call `openscreen__record` for a bounded capture, optionally into a project.
3. Use `openscreen__info` to inspect a project before export or packing.
4. Use `openscreen__export`, `openscreen__captions` or `openscreen__pack` to produce deliverables.

If the OpenScreen executable is outside `PATH`, define `DCC_MCP_OPENSCREEN_PATH`
in the adapter's own environment **before** starting the adapter process, not
in a separate shell afterwards: the running sidecar reads its environment at
tool execution time. All tools require a headless-capable CLI build that emits
JSON events.
