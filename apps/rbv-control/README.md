# RBV Control

<img src="logo.png" width="96" align="right" alt="">

Remote Browser View: lets an AI coding agent on a remote server see and drive a browser on this PC, with you in
charge. For 64-bit Windows 10 and 11.

This is the maintainer's own build of the open-source [Remote Browser View](https://github.com/neil-bh/remote-browser-core) project (MIT), whose source and own releases live in that repository. To run it yourself, start from that project's page: it has the source and the set-up guide.

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Download RBV Control 1.6.2 (.exe)](https://github.com/neil-bh/app-releases/releases/download/rbv-control-v1.6.2/RBVControl-1.6.2.exe) · 27 Dec 2026 · 12.8 MB · [What's new](CHANGELOG.md) · [all releases](https://github.com/neil-bh/app-releases/releases?q=rbv-control&expanded=true)

To check the download, its SHA-256 is `9a68d30e830928ca8f531c828661bae888907cbc1b204b2529c7bca2a81bdb0a`
<!-- latest:end -->

## Install

Download the `.exe` above and run it: it installs itself and starts in the notification area. It is not code-signed,
so Windows may warn that it is unrecognised.

## Updates

Settings › *Updates*. [docs/RELEASES.md](../../docs/RELEASES.md) says how an app checks this repo.

## Details

- **Check a download by hand:** compare its SHA-256 with the one above (PowerShell: `Get-FileHash <file>`; Linux: `sha256sum <file>`).
- **Releases:** tag `rbv-control-v<version>`, file `RBVControl-<version>.exe`.
- **For the app's updater:** [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/rbv-control/latest.json`). Release notes as data: [CHANGELOG.json](CHANGELOG.json).
