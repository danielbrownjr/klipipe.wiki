# Development and Roadmap

Check [Release History](Release-History) before trying commands from this page. These development features are absent from the v0.2.0 release.

## Classic on main

The provisional v0.4.0 source at [main snapshot 6c522c0](https://github.com/danielbrownjr/klipipe/tree/6c522c0cb7280016055220a676ac2cdd3473fe06) includes a shared-terminal editor and command completion. In a supported shared terminal, Up and Down recall session history and restore a draft. Tab discovers matching command names through a read-only lookup. Ctrl-F inserts an offered unique suffix, Ctrl-R refreshes the catalog for the prefix, and Enter is the explicit submit step. Redirected streams and JSON use the fallback input path. [Editor contract](https://github.com/danielbrownjr/klipipe/blob/6c522c0cb7280016055220a676ac2cdd3473fe06/docs/INTERACTIVE-EDITOR.md)

This source also includes metadata-first console observation.

```bash
klip --observe --json
```

In a development build, observation polls for up to 128 retained command and response records about once per second, starts with a baseline and marks detectable gaps. It shows inferred history submissions separately from live responses. `--show-text` opts into bounded excerpts that may expose other clients' data. `--show-text` requires `--observe`. The versioned JSON Lines schema is distinct from Classic results. Restart the session to reconnect with a fresh baseline. [Observation guide](https://github.com/danielbrownjr/klipipe/blob/6c522c0cb7280016055220a676ac2cdd3473fe06/docs/OBSERVATION.md)

Main also escapes peer-supplied terminal controls in supported text paths. The development-only `--raw-console` intentionally allows these controls on Classic text stdout. Treat it as a trusted-peer option. [Terminal output behavior](https://github.com/danielbrownjr/klipipe/blob/6c522c0cb7280016055220a676ac2cdd3473fe06/docs/TERMINAL-DIAGNOSTICS.md)

## Workbench and exploratory work

| Item | Status |
| --- | --- |
| [PHASEGLASS](PHASEGLASS) | Unreleased workbench under final qualification |
| Constellation, Stargate, Planetary | Exploratory projects outside the published capability set |
| WP6-U1 Deck Personalization | Deferred future work |

These entries indicate disposition. Release dates and platform commitments come from published release evidence.
