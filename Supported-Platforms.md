# Supported Platforms

The package requires Python 3.10 or newer on a Unix-like system. The published wheel is pure Python (`py3-none-any`). That tells you how it is packaged. Use the evidence below to decide how closely your platform matches a tested configuration.

| Client environment | Published evidence | Scope |
| --- | --- | --- |
| Linux x86-64, CPython 3.10–3.15 | v0.2.0 hosted matrix | Six Linux jobs. Separate local wheel and sdist checks used CPython 3.11.18 and 3.14.4. |
| macOS 15 ARM64, CPython 3.15.2 | v0.2.0 hosted matrix | One hosted macOS job. Other macOS releases and Intel Macs are outside this evidence. |
| Linux ARMv7 and ARM64 | Earlier userspace emulation in the v0.1.0 release history | Emulated evidence. Native Linux ARM64 evidence for later development builds applies only to those candidates. |
| iPhone with Blink over SSH | Operator-reported v0.1.1 terminal acceptance | Klipipe ran on a Unix SSH host. Blink supplied the terminal. These results do not establish native iOS installation or PHASEGLASS acceptance. |
| Windows, WSL, other Unix variants and unlisted terminal clients | No published qualification identified in the v0.2.0 record | Treat as unverified for this baseline. |

The Moonraker/Klipper software-MCU test used Moonraker `73e8d797660c157ba5740820bef4238c5537e731` with Klipper `f7e0207c4e82c1961476874aad070b1dfc76667e`. This identifies the tested upstream pair. There is no general minimum-upstream-version claim here. Printer firmware, OEM variants and physical machine safety have separate evidence requirements.

For interactive use, connect from a terminal with a usable `TERM` entry. JSON Lines and redirected input are suited to scripts. [PHASEGLASS terminal requirements](PHASEGLASS#start-the-workbench) are specific to its preview.

[v0.2.0 qualification](https://github.com/danielbrownjr/klipipe/blob/v0.2.0/docs/AFTERIMAGE-QUALIFICATION.md) · [Release and Capability Provenance](Release-and-Capability-Provenance)
