# Supported Platforms

Klipipe needs Python 3.10 or newer on a Unix-like host. The release wheel is pure Python (`py3-none-any`). The table describes the environments exercised for v0.4.0. Wheel compatibility alone does not establish terminal or printer support.

| Client environment | v0.4.0 evidence and scope |
| --- | --- |
| Linux x86-64 | Six hosted CPython 3.10–3.15 jobs. Native installed wheel and sdist runs passed 433 tests each with zero skips. |
| Linux ARM64 | Native installed wheel and sdist runs passed 433 tests each with zero skips on CPython 3.12.16. |
| Apple Silicon macOS | Hosted macOS 15 with CPython 3.15.2 and native installed CPython 3.15.3 evidence. Each native artifact passed 425 applicable tests and supplemental PTY checks. Eight Linux-specific cases were skipped with accepted coverage limits. The strict native recorder result remained false. |
| Blink over SSH | Recorded terminal and shell-restoration acceptance over SSH to a Unix host. Klipipe ran on the remote Unix host. |
| Ghostty on Apple Silicon | Earlier scoped operator and shell-restoration acceptance. The later Unicode display issue is documented under [Known Beta Limitations](Known-Beta-Limitations#ghostty-unicode-rendering-on-apple-silicon). |
| Other configurations | Earlier native or emulated smoke results for other architectures apply to their own release and configuration. Windows, WSL, Intel macOS, and unlisted clients are outside the cited v0.4.0 coverage. |

The hosted tests and native installed checks cover terminal and software behavior on specific configurations. Earlier upstream simulation exercised a pinned Moonraker/Klipper pair. The earlier physical Moonraker check was scoped to an idle read-only observation with a predecessor candidate. These results give neither a general minimum upstream version nor blanket printer, OEM firmware or controller-native support. [Published qualification and limits](https://github.com/danielbrownjr/klipipe/releases/tag/v0.4.0)

For PHASEGLASS, use foreground TTY input and output with curses and usable full-screen terminfo. With SSH, the client provides the terminal and the remote host must have a matching usable terminfo entry. [PHASEGLASS terminal setup](PHASEGLASS#start-the-workbench) · [Release and Capability Provenance](Release-and-Capability-Provenance)
