# dcc-mcp-openscreen

Standalone DCC-MCP adapter for [OpenScreen](https://github.com/getopenscreen/openscreen).

The adapter exposes only typed, bounded CLI operations. Set `DCC_MCP_OPENSCREEN_PATH` when the executable is not on `PATH`. It does not automate the desktop UI; DCC window selection and unsupported UI actions remain owned by `dcc-cua` / `ui-control`.

<!-- dcc-mcp-coverage-pointer:start -->
<!-- Generated from dcc-mcp-catalog.yml by scripts/generate_adapter_pointer.py in dcc-mcp/dcc-mcp-core. Do not edit by hand. -->
## Part of the DCC-MCP host matrix

**dcc-mcp-openscreen** — OpenScreen adapter for DCC-MCP — capture discovery, screen
recording and video export workflows through typed CLI operations.

It is one of **49 host adapters** in the DCC-MCP catalog. Every adapter speaks the same
MCP protocol and builds on the same core runtime contract; each one exposes the tools
its own host needs on top of that.

- [All host adapters and install metadata](https://dcc-mcp.github.io/ecosystem)
- [Host matrix on the core README](https://github.com/dcc-mcp/dcc-mcp-core#readme)
- [Showcase](https://dcc-mcp.github.io/showcase)

This block is generated from the catalog entry in
[`dcc-mcp-catalog.yml`](https://github.com/dcc-mcp/dcc-mcp-core/blob/main/dcc-mcp-catalog.yml).
Re-run the generator after changing the catalog.
<!-- dcc-mcp-coverage-pointer:end -->

## Install and enable

The DCC-MCP CLI is the standard installation and activation path. Install the
official `dccmcp` executable from the
[DCC-MCP CLI distribution](https://github.com/dcc-mcp/dcc-mcp-cli). Older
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

Install the adapter from the catalog, then load its skill into the running
adapter:

```sh
dccmcp marketplace search --query dcc-mcp-openscreen
dccmcp marketplace install dcc-mcp-openscreen --reload
dccmcp load-skill openscreen --dcc-type openscreen
```

Check that discovery exposes the typed OpenScreen tools:

```sh
dccmcp list --dcc-type openscreen
dccmcp search --query "openscreen recording" --dcc-type openscreen
```

### Host-side supplement

For a Python-only environment that does not use the shared CLI, the wheel
remains a supplement. It installs the standalone adapter but does not register
it in the CLI catalog. Set `DCC_MCP_OPENSCREEN_PATH` when the OpenScreen
executable is not on `PATH`:

```sh
python -m pip install -e .
dcc-mcp-openscreen
```

## Typed capabilities

Tools: `openscreen__sources`, `openscreen__record`, `openscreen__export`,
`openscreen__info`, `openscreen__pack`, and `openscreen__captions`.

## License

MIT
