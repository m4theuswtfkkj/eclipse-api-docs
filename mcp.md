# Eclipse Docs MCP

Connect an AI coding assistant to the same public Eclipse API 3
documentation used by this website. The server is read-only: it exposes
the public guides, method signatures, return values, restrictions and
examples for MCPE 0.14.3 and 0.15.10. It does not need the launcher,
Minecraft binaries, a GitHub token or a Discord account.

## Install locally

Install Python 3.10 or later and [uv](https://docs.astral.sh/uv/), then
clone the public repository:

```sh
git clone https://github.com/m4theuswtfkkj/eclipse-api-docs.git
cd eclipse-api-docs
```

The server uses the [official MCP Python SDK](https://py.sdk.modelcontextprotocol.io/) via an inline script
dependency. It runs over standard input/output and does not listen on
a network port. Use the absolute path to the cloned directory in your
client configuration.

## Connect your coding assistant

For a client that accepts an MCP server configuration:

```json
{
  "mcpServers": {
    "eclipse-docs": {
      "command": "uv",
      "args": ["run", "--script", "/absolute/path/eclipse-api-docs/mcp_server.py"]
    }
  }
}
```

For Codex CLI, run from the cloned repository:

```sh
codex mcp add eclipse-docs -- uv run --script "$(pwd)/mcp_server.py"
```

If you already have the supported SDK installed, you can also launch
the server with `python3 /absolute/path/eclipse-api-docs/mcp_server.py`.
For clients such as Claude Desktop or other editors, use the equivalent
stdio configuration supported by that client.

## Available tools

| Tool | Purpose |
|---|---|
| `list_docs` | List public documentation pages and their sections. |
| `search_docs` | Search method names and guide contents; results include source links. |
| `get_api` | Look up an exact public API member with signature, return type and behavior. |
| `read_doc` | Read a public guide, selected section or paginated reference text. |

Markdown pages are also exposed as read-only MCP resources. The
documentation does not allow the assistant to execute mods, modify the
launcher, or inspect arbitrary local files.

## Example requests

- "Find the correct Lua API for a HUD that disappears in chat."
- "Look up Eclipse.commands.register and create a JavaScript example."
- "Read the worked Python example and explain the lifecycle callbacks."
- "Check which effects are available in API 3 and whether they require a local world."

Ask your assistant to consult the MCP before writing a mod, and to cite
the returned documentation URLs instead of guessing method names.

## Update

Run `git pull` in the cloned documentation repository and restart the
MCP connection. The server reads the Markdown in that checkout, rather
than maintaining a separate copy of the API.

This setup is a **local MCP server**, not a hosted public HTTP endpoint.
The documentation website can host static files, but a remote MCP
endpoint would require a separate running service.
