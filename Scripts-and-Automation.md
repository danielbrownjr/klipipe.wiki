# Scripts and Automation

These examples target a controlled development Moonraker on loopback. Add your [endpoint options](Configuration-Reference) before the G-code argument for another development target. Classic sends each script to the ordinary G-code queue. Review scripts and verify the destination before submission.

## Keep a diagnostic transcript

In Bash, `pipefail` preserves a failing pipeline when `tee` succeeds. The command submits one diagnostic, while `tee` writes stdout locally and keeps it visible.

```bash
(
  set -o pipefail
  klip --timeout 10 'GET_POSITION' | tee position.log
)
```

For multiple lines in one request, pipe the script through stdin.

```bash
printf '%s\n' 'STATUS' 'GET_POSITION' | klip --timeout 10
```

A file works the same way with `klip --timeout 10 < diagnostics.gcode`. Use a UTF-8 file. With `klip --interactive < diagnostics.gcode`, each nonblank line is its own request and redirected input stops on the first error. Earlier requests may already have run.

## Keep the result distinct from broadcasts

```bash
if klip --json --timeout 10 'STATUS' > status.jsonl; then
  printf '%s\n' 'Moonraker confirmed the RPC'
else
  rc=$?
  printf 'klip exited %s; inspect the result and diagnostics\n' "$rc" >&2
fi
```

Use a JSON Lines parser to select `type == "result"` and inspect `outcome`. Treat a missing or partial record as missing output. `completed` describes the matched reply. Even a failed script can have partially executed. An `unknown` outcome, including some interrupted requests, requires independent state checks before any decision to retry. Klipipe never automatically replays a submitted script.

[Output Formats and Exit Codes](Output-Formats-and-Exit-Codes) · [Interactive Console and Follow](Interactive-Console-and-Follow)
