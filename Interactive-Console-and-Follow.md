# Interactive Console and Follow

## Interactive console

On an authorized development target, `klip --interactive` opens a prompt. Each nonblank line you enter is dispatched by Enter. In v0.2.0, the terminal supplies input echo and its usual line editing, such as Backspace and configured line clear (often Ctrl-U). Ctrl-D on an empty prompt ends the session.

When stdin and stderr are terminals, the header and prompt appear on stderr. At widths of 40 columns or fewer, the prompt is `k> ` and the header is compact. A tilde can mark a shortened endpoint. A resize takes effect at the next prompt. Broadcasts can arrive while you type. Redirect interactive stdout to record the console locally, or open a separate follow session to watch future broadcasts.

An ordinary RPC error can leave the terminal session open. If it ends normally afterward, it retains exit 5. Redirected interactive input stops on the first error. Ctrl-C closes the local session and may leave an in-flight execution outcome unknown.

## Follow live responses

`klip --follow` displays new shared console responses without submitting G-code. Use it to observe output emitted after a one-shot request's matched reply, or while another client is using the printer. `klip --follow --json` emits console events without a result event for each message.

Console responses can originate from any client, firmware activity, or a macro. A live response carries neither submitter identity nor the local request ID. Follow has no history replay. The metadata-first history mode `--observe` is described separately under [unreleased development](Development-and-Roadmap).

[Scripts and Automation](Scripts-and-Automation) · [Output Formats and Exit Codes](Output-Formats-and-Exit-Codes)
