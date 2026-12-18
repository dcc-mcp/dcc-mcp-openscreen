# DCC Buddy for OpenScreen

<picture>
  <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/openscreen/icon-dark.svg" width="32" height="32">
  <source media="(max-width: 540px)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/openscreen/icon-light.svg" width="32" height="32">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/openscreen/lockup-dark.svg">
  <img src="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/openscreen/lockup-light.svg" alt="DCC Buddy for OpenScreen" width="600">
</picture>

Standalone DCC-MCP adapter for [OpenScreen](https://github.com/getopenscreen/openscreen).

The adapter exposes only typed, bounded CLI operations. Set `DCC_MCP_OPENSCREEN_PATH` when the executable is not on `PATH`. It does not automate the desktop UI; DCC window selection and unsupported UI actions remain owned by `dcc-cua` / `ui-control`.

<!-- dcc-mcp-coverage-pointer:start -->
<!-- Generated from dcc-mcp-catalog.yml by scripts/generate_adapter_pointer.py in dcc-mcp/dcc-mcp-core. Do not edit by hand. -->
## Part of the DCC Buddy host matrix

**dcc-mcp-openscreen** — OpenScreen adapter for DCC Buddy — capture discovery, screen
recording and video export workflows through typed CLI operations.

It is one of **49 host adapters** in the DCC Buddy catalog. Every adapter speaks the
same MCP protocol and builds on the same core runtime contract; each one exposes the
tools its own host needs on top of that.

- [All host adapters and install metadata](https://dcc-mcp.github.io/ecosystem)
- [Host matrix on the core README](https://github.com/dcc-mcp/dcc-mcp-core#readme)
- [Showcase](https://dcc-mcp.github.io/showcase)

This block is generated from the catalog entry in
[`dcc-mcp-catalog.yml`](https://github.com/dcc-mcp/dcc-mcp-core/blob/main/dcc-mcp-catalog.yml).
Re-run the generator after changing the catalog.
<!-- dcc-mcp-coverage-pointer:end -->

## Install and enable

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/openscreen/icon-dark.svg">
    <img src="https://raw.githubusercontent.com/dcc-mcp/artwork/93d5f7b55ddb6877c1e3857d3e64252e6b17d667/studio/adapters/openscreen/icon-light.svg" width="32" height="32" alt="" align="middle">
  </picture>
  The standalone service calls the OpenScreen executable. Install the host CLI separately and make it available to the service.
</p>

The standalone adapter requires Python 3.10 or later. OpenScreen runs as a separate executable.

The DCC Buddy CLI is the standard installation and activation path. Install the
official `dccmcp` executable from the
[DCC Buddy CLI distribution](https://github.com/dcc-mcp/dcc-mcp-cli). Older
installations may provide `dcc-mcp-cli` as a compatibility alias; use the same
arguments with whichever name is available. Review the installer before
running it, then confirm the executable:

```sh
curl -fL https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.sh -o install-cli.sh
cat install-cli.sh
sh ./install-cli.sh
dccmcp --version
```

```powershell
Invoke-WebRequest https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.ps1 -OutFile .\install-cli.ps1
Get-Content -Raw .\install-cli.ps1
& .\install-cli.ps1
dccmcp --version
```

Windows users can also use `winget install --id DccMcp.DccMcpCli --exact`;
macOS users can use `brew tap dcc-mcp/tap && brew install dccmcp`. See the CLI
repository for release assets and platform details.

Install the adapter with `install --dcc-type`. The `marketplace` commands only
discover and install Skill packages; `dcc-mcp-openscreen` is a pip adapter in
the catalog, not a marketplace package. The default `install` call is read-only
and prints an auditable plan; add `--execute --json` to apply it.

A pip-based install needs an explicit Python interpreter. Pass `--python` with
the absolute path to a real Python 3.10+ executable, or set
`DCC_MCP_INSTALL_PYTHON` to the same path. The CLI never picks up a generic
`python` from `PATH` implicitly; without one the `install-pip` step fails with
`INSTALL_STEP_FAILED` (exit 30) before pip is started. The plan stays read-only
until you add `--execute`:

```sh
dccmcp install --dcc-type openscreen --python <python-interpreter>
dccmcp install --dcc-type openscreen --python <python-interpreter> --execute --json
```

`<python-interpreter>` is the interpreter the package will be installed into,
for example the `python` of an active virtual environment. Use that same
environment for the launch step below.

**Catalog wheel compatibility.** This source tree requires `dcc-mcp-core>=0.22.2`,
but the CLI catalog currently pins wheel `0.1.1`, whose metadata requires Core
`>=0.20.14,<1.0.0`. Core's bound policy narrows that to a single minor line
(`>=0.20.14,<0.21.0`), so installing into an environment with a newer Core
(for example 0.22.5) fails at `verify` with `ADAPTER_CORE_INCOMPATIBLE`
(exit 40) and rolls back. Until the catalog tracks a wheel built from this
baseline, use a dedicated virtual environment pinned to a Core release the
catalog wheel accepts:

```sh
python -m venv .venv-openscreen
.venv-openscreen/bin/python -m pip install "dcc-mcp-core==0.20.14"
dccmcp install --dcc-type openscreen --python .venv-openscreen/bin/python --execute --json
```

On Windows use `.venv-openscreen\Scripts\python.exe`. With that interpreter the
`install-pip` and `verify` steps pass; the remaining live-instance check needs
the OpenScreen host running and is reported as `LIVE_DCC_VERIFICATION_REQUIRED`.

**The catalog wheel has no Skill manifest.** The pinned `0.1.1` wheel (and the
`0.1.2` release on PyPI) contains `tools.yaml` and scripts but no `SKILL.md`.
Core discovers a skill only from its `SKILL.md`, so after a catalog install
`dccmcp load-skill openscreen` cannot find the skill. This source tree does
include the manifest. Until a wheel built from this source is published and the
catalog pin is updated, install from a source checkout (see below) to load the
skill; the catalog install alone is not enough for `load-skill`.

Installing the package does not create a live instance: the standalone
adapter must be started and self-register with the CLI before tools or skills
can be loaded. The `dcc-mcp-openscreen` console script is installed into the
`Scripts` directory (Windows) or `bin` directory (macOS/Linux) of the chosen
interpreter's environment. Activate that environment, or add its `Scripts`/`bin`
directory to `PATH`, then start the script; it launches the sidecar and
registers the instance for you:

```sh
dcc-mcp-openscreen
```

Open a second terminal to run the readiness and skill-loading commands below.
If an OpenScreen instance is already running and registered, skip the start
step.

Alternatively, CLI-managed startup is available when a validated launch plan
exists (for example `<project-root>/.dcc-mcp/launch-plan.json`, or one passed
with `--launch-plan`). This package does not ship a launch plan, so provide one
before using this path. `--yes` explicitly authorizes the GUI launch; this CLI
path does not prompt and otherwise stops with `authorization_required`:

```sh
dccmcp start-instance --dcc-type openscreen --project <project-root> --launch-plan <plan-file> --wait-ready --yes
```

Once an instance is running and registered, wait for readiness before loading
its skill:

```sh
dccmcp wait-ready --dcc-type openscreen
```

Load the adapter's skill, then check that discovery exposes the typed
OpenScreen tools:

```sh
dccmcp load-skill openscreen --dcc-type openscreen
dccmcp list
dccmcp search --query "openscreen recording" --dcc-type openscreen
```

`dccmcp list` discovers live instances and accepts only `--gateway <profile>`;
it has no `--dcc-type` option. Use `dccmcp search --dcc-type openscreen` to
filter the tool inventory by adapter type.

### Install from a source checkout (ships the Skill manifest)

Until the catalog pins a wheel built with `SKILL.md`, use a source checkout to
get the manifest that Core needs to discover the skill. This route works from a
clean environment and keeps the standard CLI commands above (`wait-ready`,
`load-skill`, `list`, `search`) unchanged. The checkout must contain
`src/dcc_mcp_openscreen/skills/openscreen/SKILL.md`:

```sh
git clone https://github.com/dcc-mcp/dcc-mcp-openscreen.git
cd dcc-mcp-openscreen
python -m venv .venv-openscreen
.venv-openscreen/bin/python -m pip install -e .
```

On Windows use `.venv-openscreen\Scripts\python.exe`. An editable install keeps
the Skill manifest on disk where the adapter scans it. Confirm the adapter
registers the instance (the console script lives in the environment's `bin` or
`Scripts` directory, or use the activated environment):

```sh
.venv-openscreen/bin/dcc-mcp-openscreen
```

The adapter reads `DCC_MCP_OPENSCREEN_PATH` only when a tool runs, but it reads
it from its own process environment. If the OpenScreen executable is outside
`PATH`, set that variable in the adapter's environment **before** starting it;
setting it in a second terminal afterwards has no effect on the running sidecar.

### Host-side supplement

The published wheel remains a supplement for a Python-only environment that
does not use the shared CLI. It installs the standalone adapter but does not
register it in the CLI catalog, and the released wheels do not contain the
Skill manifest:

```sh
python -m pip install -e .
dcc-mcp-openscreen
```

## Typed capabilities

Tools: `openscreen__sources`, `openscreen__record`, `openscreen__export`,
`openscreen__info`, `openscreen__pack`, and `openscreen__captions`.

## License

MIT — see [LICENSE](LICENSE), [NOTICE](NOTICE), and [TRADEMARKS.md](TRADEMARKS.md)
