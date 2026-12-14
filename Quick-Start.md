# Quick Start

Run these commands in the shell where you [installed Klipipe](Installation). `--help` and `--version` work without Moonraker.

```bash
klip --version
klip --help
```

## Watch the console

For a trusted development Moonraker on the same host as `klip`, run `klip --follow`. From a workstation, substitute your actual Moonraker WebSocket URL for the illustrative address below. See [Authentication and TLS](Authentication-and-TLS) if it requires credentials.

```bash
klip --url wss://printer.example.net/moonraker/websocket --follow
```

Follow shows new shared console responses, so a quiet terminal can be normal. Leave it open while an existing client produces application output, then use Ctrl-C to exit the local watcher. Follow submits no G-code and shows no backlog.

## Open the PHASEGLASS workbench

From a foreground terminal with curses and usable terminfo, run `phaseglass` for a same-host Moonraker. For a remote service, substitute its actual TLS WebSocket URL.

```bash
phaseglass --url wss://printer.example.net/moonraker/websocket
```

Press `?` for controls, `t` to cycle themes, and `q` to quit. The workbench is read-only. See [PHASEGLASS](PHASEGLASS) for the viewport and keyboard requirements.

## Request a diagnostic on a test instance

Use a controlled development instance with Klippy ready. The next command submits `STATUS` through the ordinary G-code interface. Check the target and its command behavior before entering commands. The loopback default is appropriate when the test instance is listening there.

```bash
klip --json --timeout 10 'STATUS'
```

Read the matching result event for the RPC outcome. Neighboring console messages can come from other clients. To try a workflow without any server, run the [offline Afterimage comparison](Afterimage#try-it-offline).

[Connecting to Moonraker](Connecting-to-Moonraker) · [Output Formats and Exit Codes](Output-Formats-and-Exit-Codes)
