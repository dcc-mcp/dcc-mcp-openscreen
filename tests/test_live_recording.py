"""Live Windows recording acceptance for the OpenScreen adapter.

Gated by ``DCC_MCP_OPENSCREEN_LIVE_TEST=1``. The dedicated Windows CI job
installs a pinned official OpenScreen build and drives the adapter's real
``record`` -> ``export`` path with a bounded display recording. Source tests
cannot establish live recording acceptance; this test is the machine-readable
evidence behind the adapter's ``partial`` capability grade.
"""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path

import pytest

CLIENT_PATH = (
    Path(__file__).resolve().parents[1]
    / "src/dcc_mcp_openscreen/skills/openscreen/scripts/_client.py"
)
spec = importlib.util.spec_from_file_location("openscreen_live_client", CLIENT_PATH)
client = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(client)


pytestmark = pytest.mark.skipif(
    os.name != "nt" or os.environ.get("DCC_MCP_OPENSCREEN_LIVE_TEST") != "1",
    reason="live recording requires the dedicated Windows CI job",
)


def test_live_record_and_export(tmp_path: Path) -> None:
    project = tmp_path / "live.openscreen"
    output = tmp_path / "live.mp4"

    # A short bounded display recording: the host CLI stops itself via
    # --duration, so no window title or user interaction is needed.
    recorded = client.run(
        ["record", "--duration", "3", "--project", str(project)], timeout=120
    )
    assert recorded.get("success") is not False
    assert recorded.get("screenVideoPath"), "recording did not report a screen video"
    assert project.is_file(), "recording did not write a project file"

    # The project references a real media file written by the live recorder.
    project_data = json.loads(project.read_text(encoding="utf-8"))
    media_path = Path(project_data["media"]["screenVideoPath"])
    assert media_path.is_file(), "project references a missing recording"

    # Export renders that live recording through the official pipeline.
    exported = client.run(
        ["export", str(project), "--out", str(output), "--quality", "medium"],
        timeout=300,
    )
    assert exported.get("success") is not False
    assert output.is_file() and output.stat().st_size > 0, "export produced no MP4"
