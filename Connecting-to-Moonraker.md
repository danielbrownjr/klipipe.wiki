# Connecting to Moonraker

Talk to Moonraker's primary JSON-RPC WebSocket. The default is `ws://127.0.0.1:7125/websocket`. Loopback refers to the host running `klip`. In an SSH shell on the Moonraker host it refers to that host. In a workstation terminal it refers to the workstation.

| Connection | Example, run where `klip` is installed |
| --- | --- |
| Same-host trusted development service | `klip --follow` |
| Direct connection on a trusted network, with Moonraker allowing this client | `klip --host printer.example.net --port 7125 --follow` |
| TLS through a reverse proxy with a path prefix | `klip --url wss://printer.example.net/moonraker/websocket --follow` |

Use host and port for a direct `ws://` connection to `/websocket`. Use `--url` for TLS or a different path. A browser front-end address may serve HTML, while its WebSocket upgrade uses another path. Ask the Moonraker administrator for the WebSocket endpoint and authorization requirements.

Klipipe connects directly to the configured endpoint. It declines WebSocket redirects and bypasses automatic forward-proxy discovery. A reverse proxy can still serve as the endpoint when its URL is configured directly.

A successful WebSocket session and a ready Klippy instance are separate conditions. Moonraker can accept a connection while Klippy is starting, disconnected, or shut down. Follow can show future console responses while you investigate. G-code and snapshot queries have their own response requirements.

[Configuration Reference](Configuration-Reference) · [Troubleshooting](Troubleshooting) · [Moonraker transport documentation](https://moonraker.readthedocs.io/en/latest/external_api/introduction/)
