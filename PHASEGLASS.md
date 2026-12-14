# PHASEGLASS

**Available in the [v0.4.0 beta](https://github.com/danielbrownjr/klipipe/releases/tag/v0.4.0).** Install the release once to get both Classic and PHASEGLASS.

PHASEGLASS is a read-only terminal workbench built around the Neon Deck. It puts thermal scopes, live responses and Klippy state in one terminal. It uses a dedicated observation connection with bounded reads and subscriptions. Use Classic for explicit G-code execution. See [Release and Capability Provenance](Release-and-Capability-Provenance) for the release and qualification evidence.

## Start the workbench

Use these forms after installing v0.4.0. Run on the host that has the candidate installed. The following help commands are local.

```bash
klip -pg --help
klip --pg --help
phaseglass --help
```

For a remote Moonraker, substitute its TLS WebSocket URL.

```bash
phaseglass --url wss://printer.example.net/moonraker/websocket --theme instrument
```

Put the exact ASCII selector `-pg` or `--pg` first after `klip`. The dedicated launcher accepts whole option names.

| Option | v0.4.0 behavior |
| --- | --- |
| `--url URL` | Full `ws://` or `wss://` endpoint with path, without credentials, query or fragment |
| `--host HOST`, `--port PORT` | Alternative to `--url`. Defaults to `ws://127.0.0.1:7125/websocket`. |
| `--theme neon\|instrument\|mono` | Start in Neon (default), Instrument or Monochrome |
| `--fps FPS` | Maximum screen update rate, integer 1–10, default 5. This controls presentation cadence. |
| `--ascii` | Use ASCII glyphs if the terminal renders the scope or borders poorly |
| `--afterimage BEFORE AFTER` | Select two local snapshots for the comparison view |
| `--help`, `--version` | Local help or distribution version |

The process requires foreground TTY input and output, Python curses, and usable full-screen terminfo. It waits for a viewport of at least **31 columns × 15 rows** before starting the observer. Resize to switch between the compact single-scope deck and the wider deck. At 68 columns × 20 rows or larger, the deck can show up to three scopes. If you shrink below the minimum after startup, the reduced screen covers the views until the pane is large enough again. `NO_COLOR` selects monochrome. In SSH, allocate a PTY and use the remote host's terminfo. A plain pipe or log sink is unsuitable for the full-screen display. Use verified TLS or a literal loopback IP for authenticated sessions. Set either `MOONRAKER_API_KEY` or `MOONRAKER_ACCESS_TOKEN` for a protected connection. See [Authentication and TLS](Authentication-and-TLS).

## Neon Deck, thermal scopes and job detail

Press `d` for the deck, `f` for a focused scope, or `j` for job and link details. The deck arranges admitted generic extruders, heaters and sensors as thermal scopes and can show admitted fans and other generic status. Read reported temperatures and targets in °C, with power and fan speed represented as fractions at the data boundary. Histories are bounded and held in memory. Missing or invalid readings appear with status labels or graph gaps. Last-known values can become stale after a link or generation change. Field age measures time since receipt of that field. Unchanged data can remain current on a healthy link.

Moonraker link state and Klippy lifecycle are separate. A live socket can coexist with disconnected or shut-down Klippy. After a retriable disconnect the observer backs off, then authorizes and builds a fresh baseline. It can retain earlier readings as stale while reconnecting. In job detail, file progress and display progress have separate sources. The commanded extruder is a reported identity. It gives no assurance about physical attachment, position, dock state or readiness.

## Observation, catalog and Afterimage

- **Timeline and live responses.** Press `o` for the timeline and `c` for live responses. The timeline keeps live responses, history-inferred commands and continuity gaps distinct. It starts in metadata-only mode. Press `v` to disclose bounded excerpts from future events. Turning disclosure off clears retained excerpts and releases a held view. Terminal scrollback is outside that control. The feed provides neither a complete audit trail nor command-to-client or command-to-response attribution.
- **Read-only catalog.** Press `p` for the reported command names, then `r` to refresh once ready or `/` to filter locally. Opening the catalog while ready requests the narrow `gcode.commands` projection. It shows at most 512 validated names, indicates limited results, and expires after 30 seconds or a generation change. Enter ends filter editing with no dispatch action. A name reports discovery and tells you nothing about safety, arguments or permission to execute it.
- **Offline comparison.** Start with `phaseglass --afterimage ./before.json ./after.json` and press `a` to compare the explicitly selected files locally. The comparison uses the Classic snapshot schema and limits. It submits no query and writes no snapshot. The observer can continue its normal network reads while this view is open.

## Keyboard controls

| Keys | Action |
| --- | --- |
| `d`, `f`, `j` | Deck, focused scope, job and link detail |
| `1`–`3`, arrows, `[`, `]` | Select scope, page or navigate according to view |
| `s`, Space | Change scale, hold or release the displayed snapshot |
| `o`, `c`, `v`, `x` | Timeline, live responses, excerpt disclosure, source filter |
| `p`, `r`, `/` | Catalog, refresh the catalog, local filter |
| `a`, `t`, `?`, `q` | Afterimage, cycle theme, context help, quit |
| Ctrl-Z, shell `fg` | Suspend to the shell and resume in the foreground |

Holding the view freezes what you inspect on screen. It has no effect on machine operation. Typing or pasting outside catalog filtering can invoke navigation keys. If a blocked terminal reader prevents the screen from resetting during termination, the keyboard mode and visible screen may recover separately. Once back at the shell, `reset` can restore a garbled display.

When scripting the launcher for a qualified test harness, ordinary quit exits 0. Argument and startup terminal errors exit 2. Observer or presentation errors, including shutdown overruns, exit 3. Caught SIGINT, SIGTERM, SIGHUP and SIGQUIT map to 130, 143, 129 and 131 respectively. Use a foreground TTY when opening the workbench.

## Compatibility and safety

See [Supported Platforms](Supported-Platforms) for the release evidence and [Known Beta Limitations](Known-Beta-Limitations#ghostty-unicode-rendering-on-apple-silicon) for the Ghostty terminfo and ASCII workarounds. Deck personalization remains future work.

PHASEGLASS provides observation only. It cannot act as an emergency-stop system, thermal safety controller or substitute for independent machine protection. Reported telemetry cannot establish calibration, wiring integrity or physical safety. Discovery projects some generic fields and up to 32 admitted entities. A displayed entity list is a partial view of the configuration. Missing, stale, or unsupported telemetry should stay visibly distinct from current reported values.

[Security and Safety](Security-and-Safety) · [Development and Roadmap](Development-and-Roadmap) · [Release view contract](https://github.com/danielbrownjr/klipipe/blob/v0.4.0/docs/WORKBENCH-VIEWS.md)
