# Interactive Console and Follow

## Interactive console

On an authorized development target, `klip --interactive` opens a prompt. Enter submits the current nonblank line as one G-code request. Ctrl-D on an empty prompt ends the session.

When stdin and stderr are terminals, the header and prompt appear on stderr. At widths of 40 columns or fewer, the prompt is `k> ` and the header is compact. A tilde can mark a shortened endpoint.

On a supported shared foreground terminal, Up and Down recall commands from this session or restore your unfinished draft. Left and Right move the cursor. Home, End, Backspace, Delete and Ctrl-U edit the line. Live responses and resizes redraw the draft. At the end of a command prefix, Tab requests reported command names, Ctrl-F inserts an offered unique suffix, and Ctrl-R refreshes the catalog for that prefix. Only Enter submits the line. [Editor and completion controls](https://github.com/danielbrownjr/klipipe/blob/v0.4.0/docs/INTERACTIVE-EDITOR.md#command-completion)

Redirected streams, JSON, `--raw-console` and terminals lacking editor capabilities use the fallback path. The terminal supplies its usual input editing when available, and a resize takes effect at the next prompt. Redirect interactive stdout to save console output locally, or open another pane with follow.

An ordinary RPC error can leave a terminal session open. If it ends normally afterward, it retains exit 5. Redirected interactive input stops on the first error. Ctrl-C closes the local session and a request in flight may have an unknown execution outcome.

## Follow live responses

`klip --follow` displays new shared console responses without submitting G-code. Use it to observe output emitted after a one-shot request's matched reply or while another client is using the printer. `klip --follow --json` emits console events without a result event for each message. Follow has no history replay. A live response carries neither submitter identity nor the local request ID.

## Observe inferred command history

```bash
klip --observe
klip --observe --json
```

Observation polls Moonraker for up to 128 retained command and response records, about once per second. It starts from a baseline without replaying retained startup scripts. The stream distinguishes history-inferred commands from independent live responses and reports detectable continuity gaps. `--show-text` opts into bounded excerpts that may contain other clients' private data. Restart the command to reconnect with a fresh baseline. Neither stream is a complete audit trail or proof of execution. [Observation schema and examples](https://github.com/danielbrownjr/klipipe/blob/v0.4.0/docs/OBSERVATION.md)

[Scripts and Automation](Scripts-and-Automation) · [Output Formats and Exit Codes](Output-Formats-and-Exit-Codes)
