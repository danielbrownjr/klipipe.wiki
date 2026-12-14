# Installation

Klipipe runs where you type `klip`. On a workstation, install it in your workstation shell. If you work in an SSH session, install it on that remote Unix host and run the commands inside the session. Moonraker must already be running on the Klipper host. Klipipe is a client and needs no firmware changes.

## Install the published beta

Use CPython 3.10 or newer on a Unix-like host with `venv` and pip. Download the v0.4.0 wheel and `SHA256SUMS` from the [v0.4.0 release](https://github.com/danielbrownjr/klipipe/releases/tag/v0.4.0). Run these commands in Bash from the download directory.

```bash
# Linux
sha256sum klipipe-0.4.0-py3-none-any.whl

# macOS
shasum -a 256 klipipe-0.4.0-py3-none-any.whl
```

Compare the result with the wheel entry in `SHA256SUMS` before proceeding. The manifest also lists the source archive.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install ./klipipe-0.4.0-py3-none-any.whl
klip --version
klip --help
phaseglass --help
```

Expect `klip 0.4.0`. The published wheel and source archive retain an older README. Use the installation commands on this page or the v0.4.0 release page. For the full checksum manifest check, download both distributions.

For PHASEGLASS sessions, use a foreground terminal with Python curses and usable terminfo. If pipx is already available, use `pipx install ./klipipe-0.4.0-py3-none-any.whl` for a separate environment. The wheel requires `websockets>=16,<17`. Pip normally resolves it using the configured package index. For an offline install, bring a compatible dependency wheel and supply the directory with pip's `--no-index --find-links`.

## Install the same version from source

SSH cloning requires Git and a configured GitHub SSH identity. Run this in a directory where you want a new checkout.

```bash
git clone --branch v0.4.0 --single-branch git@github.com:danielbrownjr/klipipe.git
cd klipipe
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
klip --version
```

Building from source also requires the build backend (`setuptools>=77`), which pip can obtain from its index. Explicitly select a release tag for reproducible behavior. A source checkout is also useful for the [Afterimage fixtures](Afterimage#try-it-offline).

[Quick Start](Quick-Start) · [Supported Platforms](Supported-Platforms)
