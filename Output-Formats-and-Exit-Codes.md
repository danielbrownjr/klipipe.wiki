# Output Formats and Exit Codes

In v0.4.0, plain Classic console output goes to stdout. Prompts, session headers and diagnostics go to stderr. JSON Lines keeps stdout machine-readable and suppresses Classic prompts and styling. In plain output to a TTY, peer control characters other than LF appear as visible escapes by default. Files and pipes receive credential-masked console text. Use `--raw-console` only for trusted peers. Observation's versioned JSON Lines format uses separate event types with no script outcome. [Observation guide](https://github.com/danielbrownjr/klipipe/blob/v0.4.0/docs/OBSERVATION.md) Console broadcasts are independent of the local RPC, even when they arrive during that RPC.

```json
{"type":"console","scope":"broadcast","text":"// Klipper state: Ready"}
{"type":"result","request_id":1,"outcome":"completed"}
```

The JSON Lines example uses synthetic data. Console records have no request ID, and `redacted: true` marks a masked credential. Result records use the locally assigned RPC ID and one of `completed`, `failed`, or `unknown`. Result diagnostics can include `message` and `rpc_code`. `dispatch: "rejected"` marks recognized pre-dispatch rejection. A pre-submission connection failure can have only a diagnostic and exit status. One-shot output includes broadcasts up to the matched reply.

| Classic status | Meaning |
| ---: | --- |
| 0 | Matching successful script reply, or clean interactive EOF without a retained RPC error |
| 1 | Local I/O failure, including invalid UTF-8 input or incomplete output after confirmed completion |
| 2 | Usage or configuration error, including empty one-shot input |
| 3 | Connection or session/protocol failure outside uncertain script execution |
| 4 | Authentication or authorization rejected |
| 5 | Definitive G-code RPC failure. Earlier lines may have had effects. |
| 6 | Script execution outcome unknown |
| 130 / 143 | Caught SIGINT / SIGTERM. An in-flight command can have an unknown outcome. |
| 129 / 131 | Caught SIGHUP / SIGQUIT when the Classic interactive editor is active. An in-flight command can have an unknown outcome. |

Classic keeps bounded stdout and stderr backlogs. Once stdout reaches its 4 MiB backlog limit, the queued prefix is preserved and output is marked incomplete. Normal output draining allows three seconds without progress and up to twelve seconds total. With JSON Lines, look for `output: "incomplete"` on the result where it can be delivered. If stdout cannot deliver the result, Klipipe attempts a fallback JSON result on stderr among other diagnostics. A closed or stalled stream can end mid-record. Use the process status and handle both streams.

A matched `"ok"` can accompany an error-formatted console message, an unknown G-code command, or a printer state change. Verify the actual effects independently. Afterimage has separate [comparison statuses](Afterimage#read-the-comparison).

[Scripts and Automation](Scripts-and-Automation) · [Troubleshooting](Troubleshooting)
