"""Keep the public install contract aligned with the CLI baseline."""

from pathlib import Path


def test_readme_documents_standard_cli_path():
    repository = Path(__file__).resolve().parents[1]
    readme = (repository / "README.md").read_text(encoding="utf-8")

    for heading in ("## Install and enable", "### Host-side supplement", "## Typed capabilities"):
        assert heading in readme
    for command in (
        "dccmcp --version",
        "dccmcp install --dcc-type openscreen --python <python-interpreter>",
        "dccmcp install --dcc-type openscreen --python <python-interpreter> --execute --json",
        "dcc-mcp-openscreen\n",
        "dccmcp start-instance --dcc-type openscreen --project <project-root> --launch-plan <plan-file> --wait-ready --yes",
        "dccmcp wait-ready --dcc-type openscreen",
        "dccmcp load-skill openscreen --dcc-type openscreen",
        "dccmcp list\n",
        "dccmcp search --query \"openscreen recording\" --dcc-type openscreen",
    ):
        assert command in readme

    # A pip install needs an explicit interpreter; the bare --execute form
    # fails at install-pip with INSTALL_STEP_FAILED (exit 30) on CLI 0.23.3.
    assert "DCC_MCP_INSTALL_PYTHON" in readme
    assert "dccmcp install --dcc-type openscreen --execute --json" not in readme
    # The console script lives in the chosen environment's Scripts/bin dir.
    assert "Scripts" in readme and "bin" in readme

    # `list` discovers instances and has no --dcc-type option (exit 2 on 0.23.3).
    assert "dccmcp list --dcc-type" not in readme
    # The pip adapter is installed via `install`, not the Skill-only marketplace.
    assert "dccmcp marketplace install dcc-mcp-openscreen" not in readme
    # CLI-managed launch needs a validated plan and explicit authorization; the
    # bare form stops at authorization_required/launch_plan_missing on 0.23.3.
    assert "dccmcp start-instance --dcc-type openscreen --project <project-root> --wait-ready\n" not in readme
    for token in ("openscreen__pack", "openscreen__captions"):
        assert token in readme


def test_core_baseline_is_current():
    repository = Path(__file__).resolve().parents[1]
    pyproject = (repository / "pyproject.toml").read_text(encoding="utf-8")

    assert "dcc-mcp-core>=0.22.2,<1.0.0" in pyproject
    assert 'requires-python = ">=3.10"' in pyproject


def test_skill_manifest_is_packaged_and_points_to_tools():
    """Core discovers a skill only from SKILL.md; tools.yaml alone is invisible."""
    repository = Path(__file__).resolve().parents[1]
    skill_dir = repository / "src" / "dcc_mcp_openscreen" / "skills" / "openscreen"
    manifest = skill_dir / "SKILL.md"

    assert manifest.is_file()
    text = manifest.read_text(encoding="utf-8")
    assert text.startswith("---\n")
    assert "name: openscreen" in text
    assert "tools: tools.yaml" in text
    assert "dcc: openscreen" in text
    # The referenced tool catalog ships alongside the manifest.
    assert (skill_dir / "tools.yaml").is_file()


def test_readme_documents_catalog_interim_route():
    """The catalog-pinned wheel predates the Core 0.22.2 source baseline."""
    repository = Path(__file__).resolve().parents[1]
    readme = (repository / "README.md").read_text(encoding="utf-8")

    # While the catalog pins wheel 0.1.1 (Core <0.21), a clean install only
    # verifies inside a venv pinned to a Core version the wheel accepts.
    assert "0.20.14" in readme
    assert "ADAPTER_CORE_INCOMPATIBLE" in readme


def test_readme_does_not_claim_catalog_wheel_ships_skill_manifest():
    """The released wheels lack SKILL.md, so a catalog install cannot load the skill."""
    repository = Path(__file__).resolve().parents[1]
    readme = (repository / "README.md").read_text(encoding="utf-8")

    # The old, now-false claim tied the skill manifest to the catalog install.
    assert "are installed into the same environment" not in readme
    assert "The catalog wheel has no Skill manifest" in readme
    assert "cannot find the skill" in readme
    # A working route that ships the manifest must be documented instead.
    assert "### Install from a source checkout (ships the Skill manifest)" in readme
    assert "pip install -e ." in readme


def test_skill_manifest_sets_executable_path_before_adapter_start():
    """The running sidecar reads its own environment at tool execution time."""
    repository = Path(__file__).resolve().parents[1]
    skill = (repository / "src" / "dcc_mcp_openscreen" / "skills" / "openscreen" / "SKILL.md").read_text(encoding="utf-8")

    assert "DCC_MCP_OPENSCREEN_PATH" in skill
    assert "before" in skill
    # Setting the variable in a separate shell after startup is ineffective.
    assert "before" in skill and "starting the adapter" in skill
