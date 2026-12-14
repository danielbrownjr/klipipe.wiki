# Architecture and Glossary

Classic runs as a local process. It opens Moonraker's primary WebSocket, sends JSON-RPC requests, matches response IDs and handles shared notifications separately. Moonraker forwards script execution to Klippy. Output buffering is bounded to keep local delays from obscuring connection, deadline and signal handling.

Afterimage shares endpoint and credential handling for its projected status query. Capture validates and stores only the preset's fields. Its local comparison path can operate independently of the WebSocket. The PHASEGLASS preview adds a separate observer worker. Its dedicated connection owns discovery, status subscription and lifecycle. The foreground renderer reads immutable snapshots from that worker without awaiting network I/O.

| Term | Meaning |
| --- | --- |
| Klipper | The printer firmware stack and its host-side service. |
| Klippy | Klipper's host-side process that interprets commands and exposes status. |
| Moonraker | API service that connects clients to Klippy and presents its own service state. |
| JSON-RPC | Request/reply protocol. A matching response ID identifies which call received a reply. |
| JSON Lines | One JSON object per line, used for Classic console events and results. Afterimage capture instead writes a single JSON document. |
| Broadcast | Shared console notification that may be unrelated to the local script. |
| Projection | Explicit selection of objects and fields in a status query or subscription. |
| Generation | PHASEGLASS context for a particular connection and Klippy lifecycle. Changes invalidate the old live baseline. |
| PTY | Pseudo-terminal, such as the terminal allocated by SSH, tmux, or an automated terminal test. |
| Software MCU | Klipper simulation target used for isolated protocol and workflow tests. |
| Snapshot | Afterimage's portable local record of the selected fields, availability and capture time. |

[Tagged Classic architecture](https://github.com/danielbrownjr/klipipe/blob/v0.2.0/docs/ARCHITECTURE.md) · [Security and Safety](Security-and-Safety)
