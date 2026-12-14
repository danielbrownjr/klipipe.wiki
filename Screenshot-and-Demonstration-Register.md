# Screenshot and Demonstration Register

These assets are proposed. Each should come from the actual command or workbench rendering on the recorded build with synthetic data. Use the original Klipipe header and PHASEGLASS palettes. Prefer text transcripts when a screenshot adds no information.

| Proposed asset | Page and purpose | Build and fixture | Acceptance |
| --- | --- | --- | --- |
| `classic-follow-narrow-v0.4.0.png` | Interactive Console and Follow. Show compact header and plain console responses. | Verified v0.4.0 wheel, synthetic loopback peer, terminal ≤40 columns. | Include dimensions, theme/TERM, and alt text. Show genuine broadcasts with no private endpoint. |
| `afterimage-modes-v0.4.0.txt` | Afterimage. Show a known state leak and an unavailable field with the exit status. | Exact v0.4.0 fixtures and wheel. | Preserve real stdout and identify exit 11 outside the captured bytes. Link the exact example fixtures. |
| `phaseglass-neon-deck-COMMIT.png` | PHASEGLASS. Explain the wide multi-scope deck and separate link/Klippy state. | Published v0.4.0 wheel, controlled synthetic readings, Neon theme. | Record the release tag, terminal dimensions, fixture and capture command. Verify labels and no private text. |
| `phaseglass-compact-ascii-COMMIT.png` | PHASEGLASS. Demonstrate small panes and the ASCII fallback. | Same release wheel, real renderer in a narrow foreground terminal. | Record minimum and actual dimensions, `--ascii`, color mode and terminal client. |
| `phaseglass-observation-COMMIT.webm` | PHASEGLASS. Show a connection transition and excerpt disclosure boundaries. | Same release wheel with a synthetic lifecycle/history scenario. | Show metadata-only initial view, stale transition and explicit excerpt opt-in using synthetic text. Caption the transitions and deployment status. |
| `phaseglass-catalog-afterimage-COMMIT.png` | PHASEGLASS. Show the local filter and local comparison in separate frames. | Same release wheel, synthetic catalog and tagged snapshots. | Demonstrate filtering and comparison controls without command submission. |

Use the full release tag or short candidate SHA in each name and record the full SHA with the asset. Store fixture provenance, CLI options, OS/arch, Python, terminal client, dimensions, theme, and a file checksum with the capture. Use generic fixture hostnames and synthetic identifiers. Review the complete visible frame and metadata before publication. Text alternatives should convey the same relevant state as the image. Record the exact release or candidate identity and obtain permission to publish the captured assets.
