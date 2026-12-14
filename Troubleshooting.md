# Troubleshooting

| Symptom | What to check |
| --- | --- |
| `klip` or `phaseglass` is missing | Activate the virtual environment in the shell where you installed it. If using pipx, check that its command directory is on that shell's path. Verify the installed version with `klip --version` or `phaseglass --version`. |
| A documented option is unrecognized | Check `klip --help` or `phaseglass --help` and confirm the version. With `klip -pg` or `klip --pg`, put the selector first. |
| Open timeout, invalid upgrade or connection refused | Confirm the shell host, hostname, port, scheme and WebSocket path. The default addresses that shell host's loopback. Check the server or reverse proxy with its administrator. |
| Authentication rejected or TLS fails | Use one current API key or bearer token. Check Moonraker's trust policy, proxy headers, certificate hostname and local CA bundle. |
| Connected, but Klippy is unavailable | Investigate Klippy's lifecycle separately from Moonraker. |
| Follow connects but stays quiet | Wait for actual new upstream output. Follow has no backlog. |
| Result says `unknown` or the request was interrupted | Independently establish what occurred before deciding whether to send the command again. |
| JSON Lines are incomplete | Inspect the exit code, both streams and whether the consumer kept reading. RPC completion can coexist with incomplete console output. |
| Afterimage comparison exits 11 | Check which values are unavailable. Review upstream object availability and the capture exit status. Known differences still appear. |
| PHASEGLASS stays on its reduced screen | Check that the session owns a foreground TTY and has usable curses and terminfo. Resize to at least 31 columns × 15 rows. |

## Broken borders or glyphs in Ghostty

In one Apple Silicon macOS setup, Ghostty's `xterm-ghostty` profile showed corrupted borders, titles, progress bars and thermal glyphs. Try one of these launches. The `TERM` assignment affects only that command. See [Known Beta Limitations](Known-Beta-Limitations#ghostty-unicode-rendering-on-apple-silicon) for the observed environment, comparisons and caveats.

```bash
TERM=xterm-256color phaseglass --host printer.example.local
phaseglass --ascii --host printer.example.local
```

For a protected remote service, substitute your existing `--url wss://…` endpoint and use your normal Moonraker credentials.

## Frequently asked questions

**Which file do I install?** Download `klipipe-0.4.0-py3-none-any.whl` and the checksum manifest from the [v0.4.0 release](https://github.com/danielbrownjr/klipipe/releases/tag/v0.4.0). Follow the [Installation](Installation) steps even if the bundled README references an earlier beta.

**Why use a virtual environment?** It keeps the Klipipe commands and dependencies local to that environment. Activate it in each new shell or run the commands from its `bin` directory. If you are working over SSH, the install and environment live on the host running the command.

**Why is Moonraker unreachable from my workstation?** The default address reaches the shell host's loopback only. Use Moonraker's actual hostname or its full WebSocket URL. A browser dashboard URL may have a different path. [Connecting to Moonraker](Connecting-to-Moonraker)

**How do I authenticate over TLS?** Supply one existing API key or JWT in the appropriate environment variable and use a verified `wss://` endpoint. [Authentication and TLS](Authentication-and-TLS)

**What does ASCII mode change?** `--ascii` uses simpler presentation characters for borders, scopes and other glyphs. It leaves connection, telemetry and read-only behavior the same. Use it if Unicode rendering is unreliable. `NO_COLOR` controls the palette independently.

**What is the difference between Classic and PHASEGLASS?** Classic sends scripts when explicitly asked and also provides read-only follow and observation modes. PHASEGLASS is a read-only full-screen workbench. The workbench catalog displays names without a dispatch action. [Security and Safety](Security-and-Safety)

**Can I compare snapshots when Moonraker is down?** Yes. `klip --compare BEFORE AFTER` reads local files. Capturing those files requires Moonraker and the requested Klippy status.

For a reproducible issue, include the Klipipe version and tag, Python version, OS and architecture, the sanitized command and endpoint form, exit status, and relevant stdout or stderr. For a terminal issue, add the terminal client, `TERM`, locale and pane dimensions.

[Configuration Reference](Configuration-Reference) · [Output Formats and Exit Codes](Output-Formats-and-Exit-Codes)
