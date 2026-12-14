# Configuration Reference

This reference applies to **v0.4.0**. Configure the current process using CLI options and environment variables. Klipipe reads no application config file or named profile. The shell determines inherited environment values.

| Setting | Resolution |
| --- | --- |
| Endpoint | Supply a full `--url URL` or construct a `ws://` endpoint using `--host HOST` and/or `--port PORT`. Combining the forms is an error. |
| Host and port | With the constructed form, omitted values are `127.0.0.1` and `7125` independently. Port is 1–65535. An IPv6 literal is bracketed in the constructed URL. |
| Explicit URL | Use `ws://` or `wss://`. Include the server's WebSocket path. User information, queries and fragments are rejected. Omitted ports follow the scheme (80 or 443). |
| Credentials | Empty or unset counts as absent. Two nonempty credential variables are rejected. A nonempty credential must contain only visible ASCII characters. |
| Certificate trust | Python's TLS defaults apply, with `SSL_CERT_FILE` available for a CA bundle. |
| `--connect-timeout SECONDS` | Finite positive number, default 5 seconds for WebSocket open. |
| `--timeout SECONDS` | Finite positive number. Bounds each G-code RPC including its send, or each snapshot or observation RPC. Default is unlimited for G-code and 5 seconds for snapshot and observation. |
| Session authorization | Interactive and follow use a separate 5-second authorization probe. Follow has no G-code deadline. |
| Output | Plain text by default. `--json` selects JSON Lines in Classic console and observation modes. On terminal stderr, `NO_COLOR` or insufficient terminal capabilities select plain styling. |
| Text disclosure | `--show-text` opts into observation excerpts. `--raw-console` allows terminal controls in trusted Classic text sessions. |
| Offline comparison | Two local file operands. Network settings and credentials are unused. |

Example with separate deadlines and TLS, from the workstation shell. Substitute your TLS endpoint and use a controlled development instance for the diagnostic.

```bash
klip --url wss://printer.example.net/moonraker/websocket \
  --connect-timeout 5 --timeout 10 --json 'STATUS'
```

[Command Reference](Command-Reference) · [PHASEGLASS options](PHASEGLASS#start-the-workbench) · [Authentication and TLS](Authentication-and-TLS)
