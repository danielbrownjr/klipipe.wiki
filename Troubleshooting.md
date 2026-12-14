# Troubleshooting

| Symptom | What to check |
| --- | --- |
| `klip: command not found` | Activate the environment in the shell where you installed it. If using pipx, verify its command directory is on that shell's path. |
| A documented option is unrecognized | Run `klip --version` and `klip --help`. Look up the feature in [Release History](Release-History). Source builds can share a provisional version string, so retain the build commit. |
| Open timeout, invalid upgrade or connection refused | Confirm the shell's location, host, port, scheme, and WebSocket path. The default points to that shell host's loopback. Check the server or proxy configuration with its administrator. |
| Authentication rejected | Use either one current API key or one valid bearer token. Check Moonraker's client trust and whether a proxy preserves the authorization headers. |
| TLS verification error | Compare the URL hostname with the certificate and confirm the local trust bundle. For a private CA, set `SSL_CERT_FILE` to the correct trusted bundle. |
| Connection opens but command reports Klippy unavailable | Investigate the Klippy lifecycle separately from the Moonraker connection. A read-only console watcher may still connect. |
| Follow connects but stays quiet | Wait for actual new upstream output. Follow has no backlog, and a quiet session is normal. |
| Result says `unknown` or a run was interrupted | Use independent checks to establish what occurred before deciding whether to send anything again. |
| JSON Lines are incomplete | Inspect the exit code, both streams and the consumer's ability to keep reading. A complete RPC result can still have incomplete console delivery. |
| Afterimage comparison exits 11 | Identify the unavailable field and sample. Check upstream object availability and the snapshot capture status. Known differences still count. |
| PHASEGLASS preview stays on its reduced cover | Check foreground TTY ownership, curses/terminfo and the 31 × 15 minimum. Try `--ascii` if glyphs render poorly, or monochrome if the palette is unusable. |

## Frequently asked questions

**Why did a console line from another client appear in my output?** Moonraker broadcasts console responses to connected clients. The result event is the locally matched reply. Broadcast order is insufficient to assign an origin.

**Can I compare snapshots while Moonraker is down?** Yes. Use `klip --compare BEFORE AFTER` with local snapshot files. Capture still needs Moonraker and the requested Klippy status.

**Does Klipipe run on my printer or workstation?** It runs on whichever supported Unix host executes `klip`. SSH moves that execution to the remote host. The Moonraker address is resolved there.

**Can I use the PHASEGLASS launcher with the published beta?** v0.2.0 contains Classic and Afterimage. The PHASEGLASS launcher belongs to an unreleased candidate.

For a reproducible issue, record the Klipipe version and tag or build SHA, Python, OS/architecture, endpoint form with identifying details removed, the smallest command that reproduces the behavior, exit status, and sanitized stdout/stderr. Include terminal client and size for interactive issues.

[Configuration Reference](Configuration-Reference) · [Output Formats and Exit Codes](Output-Formats-and-Exit-Codes)
