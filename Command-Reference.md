# Command Reference

Public commands in **v0.4.0**.

| Invocation | Input and effect |
| --- | --- |
| `klip 'GCODE'` | One quoted UTF-8 string, possibly multiline. Submit it as one script. |
| `klip < script.gcode` | Read redirected UTF-8 stdin through EOF and submit the whole script as one RPC. |
| `klip --interactive` | Read one nonblank UTF-8 line at a time from a terminal, pipe, or redirected file. Each line is a separate G-code RPC. |
| `klip --follow` | Watch new console broadcasts on one connection. No script submission. Stop with Ctrl-C. |
| `klip --observe` | Observe inferred history and live responses without submitting G-code. Add `--show-text` to disclose bounded message excerpts. |
| `klip --snapshot modes` | Read the Afterimage modes preset and output one JSON document. |
| `klip --compare BEFORE AFTER` | Read two local snapshot files and print a text comparison. |
| `phaseglass`, `klip -pg`, `klip --pg` | Launch the read-only terminal workbench. See [PHASEGLASS options](PHASEGLASS#start-the-workbench). |
| `klip --help`, `klip --version` | Print local help or version and exit. |

Select one session mode. A G-code argument works in one-shot mode only. Blank one-shot input and multiple positional arguments are usage errors. Use `--` before an argument that begins with a dash. A one-shot script is held in memory and must also fit server transport limits.

For Classic G-code, interactive and follow modes, add `--json` for JSON Lines. Observation also supports `--json` and uses its own schema. Afterimage modes have their own formats and reject `--json`. Put connection and output options before the script or mode operands. See [Configuration Reference](Configuration-Reference) for defaults and exact option names.

`--show-text` requires `--observe`. Use `--raw-console` only with plain Classic one-shot, interactive or follow output and a trusted source. It permits upstream terminal controls on stdout and is incompatible with `--json`.

[Scripts and Automation](Scripts-and-Automation) · [Output Formats and Exit Codes](Output-Formats-and-Exit-Codes)
