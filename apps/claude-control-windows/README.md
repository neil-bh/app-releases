# Claude Control for Windows

<img src="logo.png" width="96" align="right" alt="">

Claude Control in a window of its own, with your Claude usage in the Windows notification area. For 64-bit
Windows 10 and 11.

This is the maintainer's own build of the open-source [Claude Control](https://github.com/neil-bh/claude-control-core) project (MIT), which has the server, this app and the Android app. To run it yourself, start from that project's page: it has the source and the set-up guide.

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Download Claude Control for Windows 1.7.16 (.exe)](https://github.com/neil-bh/app-releases/releases/download/claude-control-windows-v1.7.16/ClaudeControl-1.7.16.exe) · 30 Dec 2026 · 13.6 MB · [What's new](CHANGELOG.md) · [all releases](https://github.com/neil-bh/app-releases/releases?q=claude-control-windows&expanded=true)

To check the download, its SHA-256 is `fef3b4f7cb6c066154f936a0007c996cb7abb842d9cd99990c91110dd62f3abc`
<!-- latest:end -->

## Install

Download the `.exe` above and run it once: it installs itself for your Windows user (no administrator needed), adds a
Start menu entry and can start with Windows. It is not code-signed, so Windows may warn that it is unrecognised:
**More info › Run anyway**. It needs Tailscale signed in as the owner of Claude Control to reach it.

## Updates

The app checks on start, every few hours and from the tray's *Check for updates*. It reads `latest.json` here,
downloads the release asset, and installs it only when its size and SHA-256 match; when GitHub cannot be reached it
asks its Claude Control server instead.

## Details

- **Check a download by hand:** compare its SHA-256 with the one above (PowerShell: `Get-FileHash <file>`; Linux: `sha256sum <file>`).
- **Releases:** tag `claude-control-windows-v<version>`, file `ClaudeControl-<version>.exe`.
- **For the app's updater:** [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/claude-control-windows/latest.json`). Release notes as data: [CHANGELOG.json](CHANGELOG.json).
