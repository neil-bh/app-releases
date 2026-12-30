# Tunnel Control

<img src="logo.png" width="96" align="right" alt="">

A Windows tray app that keeps SSH port forwards to a server running and checks that each one really works. For
64-bit Windows 10 and 11.

This is the maintainer's own build of the open-source [Tunnel Control](https://github.com/neil-bh/tunnel-control-core) project (MIT), whose source and own releases live in that repository. To run it yourself, start from that project's page: it has the source and the set-up guide.

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Download Tunnel Control 1.9.2 (.exe)](https://github.com/neil-bh/app-releases/releases/download/tunnel-control-v1.9.2/TunnelControl-1.9.2.exe) · 29 Dec 2026 · 12.0 MB · [What's new](CHANGELOG.md) · [all releases](https://github.com/neil-bh/app-releases/releases?q=tunnel-control&expanded=true)

To check the download, its SHA-256 is `4638e0525750197846de225a67642f3e9f109c44657cff92259943c5d7c9aaa3`
<!-- latest:end -->

## Install

Download the `.exe` above and run it: it installs itself like a normal Windows app. It is not code-signed, so Windows
may warn that it is unrecognised.

## Updates

Help › *Check for updates* (and a check every few hours). [docs/RELEASES.md](../../docs/RELEASES.md) says how an app
checks this repo.

## Details

- **Check a download by hand:** compare its SHA-256 with the one above (PowerShell: `Get-FileHash <file>`; Linux: `sha256sum <file>`).
- **Releases:** tag `tunnel-control-v<version>`, file `TunnelControl-<version>.exe`.
- **For the app's updater:** [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/tunnel-control/latest.json`). Release notes as data: [CHANGELOG.json](CHANGELOG.json).
