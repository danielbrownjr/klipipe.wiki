# Known Beta Limitations

## Ghostty Unicode rendering on Apple Silicon

A post-release observation on native Apple Silicon macOS used CPython 3.15.3, ncurses 6.0 patch 20150808, a UTF-8 locale and Ghostty with `TERM=xterm-ghostty`. The PHASEGLASS display showed malformed glyphs, corrupted progress indicators, misaligned panel headings and broken borders. Thermal scopes showed similar glyph corruption.

| Terminal and mode | Observed rendering |
| --- | --- |
| Ghostty with `TERM=xterm-ghostty`, Unicode | Corruption observed |
| Ghostty with `--ascii` | Correct rendering |
| macOS Terminal, Unicode | Correct at 120 columns × 30 rows |
| Ghostty with `TERM=xterm-256color`, Unicode | Correct at the tested geometry |

The leading hypothesis is an interaction between the `xterm-ghostty` terminfo profile and curses rendering. The root cause is unconfirmed, and geometry has not been fully controlled across the comparisons. The observation does not establish an upstream Ghostty defect.

Try the per-command terminfo override, or launch with ASCII glyphs. Run these from the shell where PHASEGLASS is installed and replace the example hostname with your Moonraker host.

```bash
TERM=xterm-256color phaseglass --host printer.example.local
phaseglass --ascii --host printer.example.local
```

The `TERM` assignment applies only to the launched command. There is no need to change the terminal's global configuration. For a protected remote Moonraker, use your normal `--url wss://…` endpoint and credential environment with the same workaround. If you use the override frequently, you can define this alias in your shell.

```bash
alias neon='TERM=xterm-256color phaseglass'
```

If you report a rendering problem, record the Klipipe, Python, curses and terminal versions, locale, `TERM`, pane dimensions, and whether resizing, the override or ASCII mode changed the result. [Troubleshooting](Troubleshooting) · [Authentication and TLS](Authentication-and-TLS)

## Coverage and authority

- Qualification applies to the specific OS, Python, terminal and upstream combinations in [Supported Platforms](Supported-Platforms). The earlier Ghostty acceptance covered its recorded session. The post-release rendering observation describes a separate test.
- PHASEGLASS discovers a bounded set of generic entities and fields. It cannot establish the printer's complete configuration, physical tool attachment, calibration, wiring integrity or safe operation.
- Follow and history observation provide partial console evidence. Afterimage samples four runtime fields at two instants. Neither establishes causation, complete history or physical safety.
- Deck personalization, configurable grids, pinned panes and persistent layouts are future work.

[PHASEGLASS](PHASEGLASS) · [Security and Safety](Security-and-Safety)
