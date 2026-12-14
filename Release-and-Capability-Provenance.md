# Release and Capability Provenance

This register records the basis for documentation claims, reconciled for the v0.4.0 publication on 2026-12-14. Commit IDs in published rows are peeled tag commits. Qualification applies to the cited release or candidate and its exercised configuration.

| Source identity | Disposition | Documentation scope and evidence |
| --- | --- | --- |
| `v0.1.0` · `ee59e097a7bf848c8ec5236c638a2bff19de8010` | Published beta | Classic scripts, interactive, follow, JSON Lines and authentication. [Release](https://github.com/danielbrownjr/klipipe/releases/tag/v0.1.0), [qualification run](https://github.com/danielbrownjr/klipipe/actions/runs/47614003342) |
| `v0.1.1` · `ccbdb241fc9be5050c67df459300bf5397867928` | Published beta | Compact terminal and revised Ctrl-C diagnostics. [Release](https://github.com/danielbrownjr/klipipe/releases/tag/v0.1.1), [qualification run](https://github.com/danielbrownjr/klipipe/actions/runs/47682627214) |
| `v0.2.0` · `75aa51afe4e140df8cb73b9b92bb16635abaf67f` | Published beta | Afterimage plus Classic. The release notes identify the promoted tree with its hosted candidate's tree. See [Supported Platforms](Supported-Platforms) for evidence limits. [Release](https://github.com/danielbrownjr/klipipe/releases/tag/v0.2.0), [qualification run](https://github.com/danielbrownjr/klipipe/actions/runs/47694525739), [CLI and fixtures at the tag](https://github.com/danielbrownjr/klipipe/tree/v0.2.0) |
| `v0.4.0` · `ea58a9f2604d083c90e67a61393f372424c9e3fe` | Latest published beta | PHASEGLASS, Afterimage and expanded Classic. Qualified source `18065f3824309a98df81054389af2db41100336a` has the same Git tree `efb5f848f2c0a4e10016dc8c9f015b99f03aa69f`. [Release and assets](https://github.com/danielbrownjr/klipipe/releases/tag/v0.4.0), [qualification PR](https://github.com/danielbrownjr/klipipe/pull/27), [hosted run](https://github.com/danielbrownjr/klipipe/actions/runs/49215802644) |
| Constellation, Stargate, Planetary | Experimental | Listed only as exploratory work. |
| WP6-U1 Deck Personalization | Deferred | Listed only as future work. |

For released behavior, use the tag's CLI and configuration parser, wheels, tests and example files. When a source README still says a tagged feature is provisional, check the actual published release metadata and artifacts. For a compatibility statement, record the version or SHA, target OS and architecture, Python version, terminal client if relevant, and whether the evidence came from hosted tests, emulation, a native run, simulation or a physical test.

[Release History](Release-History) · [Documentation Maintenance](Documentation-Maintenance)
