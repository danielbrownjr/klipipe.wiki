# Documentation Maintenance

Keep the default examples runnable against the newest published beta. Keep development pages labelled and pinned to the inspected source. Review the wiki when a release ships, public help changes, platform evidence changes, or the supported status of an experimental capability changes.

## Update a release

1. From the source checkout, inspect remote tags and the publication's draft/prerelease flags, asset names and checksums. Record the peeled tag SHA and the associated tested source tree in [Release and Capability Provenance](Release-and-Capability-Provenance). Record dates and user-visible changes in [Release History](Release-History). Cross-check the README, wiki, packaged instructions and release notes against the actual asset filenames. Keep versioned examples and archived qualification records tied to their original evidence.
2. Check the exact distributable's `klip --version` and `klip --help` in a disposable environment. Compare the old and new tagged CLI/configuration code, test assertions, and public documentation. Review argument exclusivity, timeout and configuration defaults, environment variables, exit statuses, and output fields even when the help text is unchanged.
3. Run the offline examples against the checked artifacts and compare expected output and statuses. Run connected examples only with a deliberately selected isolated simulator or synthetic peer. Mark commands that were inspected without execution.
4. Update [Supported Platforms](Supported-Platforms) using versioned evidence for each row. Capture OS, architecture, Python, terminal client if relevant, exact release or candidate, method, and scope. Read the actual selected CI run and job evidence before calling it clean. Distinguish an accepted matching tree from an identical commit or distribution.
5. Check navigation and Markdown, review the whole wiki diff and link it to the exact reviewed commit. After approved publication, inspect Home, one page from each sidebar section, and every renamed route on GitHub.

## Check links and drift

Use flat, stable Title-Case filenames with hyphens. Use extensionless relative page targets. Add new pages to `_Sidebar.md` and provide a next-step or related-page link. Keep small cross-links in `_Footer.md`. Preserve an old inbound route with a short pointer when renaming an established page. Historical claims belong under the version that earned them, with tagged citations.

From the wiki root, use Python 3 for a local check of page links, anchors, sidebar coverage, fenced code and shell syntax. Run the regression fixtures when changing the checker.

```bash
python3 tools/check-wiki.py
python3 tests/test_check_wiki.py
git diff --check
```

Use inline Markdown links or simple wiki links such as `[[Page-Name]]`, and use unique plain ATX headings such as `## Install the beta` for section anchors. Keep inline code on one line. The checker reports unsupported forms such as reference links, raw HTML anchors and headings with formatting. Use backtick or tilde fences indented by zero to three spaces. Label shell fences `bash`, `shell` (Bash), `sh` or `zsh`. Label display-only code `text` or `json`. Bash and sh are required for their blocks. Installations that check zsh blocks also need zsh.

The checker validates local routes and lists the number of external URLs. Fetch external targets and inspect GitHub rendering separately. For drift, compare changes since the register's source SHA in `README.md`, `CHANGELOG.md`, `pyproject.toml`, `docs/`, and the CLI/configuration and workbench launch paths. Check source anchors at the referenced version. Re-run the example most closely tied to each changed contract.

## Keep previews and assets scoped

Move features into the published guides after release evidence and approval support the change. Keep experiments and deferred work described by disposition. A source branch, promising test, or screenshot is insufficient to establish availability.

Follow the [proposed asset register](Screenshot-and-Demonstration-Register) for versioning. Replace outdated images when the documented interaction changes. Preserve historical versions by tag or candidate reference where useful, and remove stale images from current instructions.
