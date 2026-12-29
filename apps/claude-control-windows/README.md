# Claude Control for Windows

<img src="logo.png" width="96" align="right" alt="">

Claude Control in a window of its own, with your Claude usage in the Windows notification area.

| | |
|---|---|
| Platform | Windows 10/11 (64-bit) |
| Releases | tag `claude-control-windows-v<version>`, file `ClaudeControl-<version>.exe` |
| What's new | [CHANGELOG.json](CHANGELOG.json) |
| For the app's updater | [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/claude-control-windows/latest.json`) |

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Claude Control for Windows 1.7.15](https://github.com/neil-bh/app-releases/releases/download/claude-control-windows-v1.7.15/ClaudeControl-1.7.15.exe) (2026-12-29, 13.7 MB, SHA-256 `48d487db59ccf4ba55b9a60a3957e8f09488a5f67e2521fc192d7b15f258360a`) · [all releases](https://github.com/neil-bh/app-releases/releases?q=claude-control-windows&expanded=true)
<!-- latest:end -->

**Install:** download the `.exe` from the latest release and run it once: it installs itself for your Windows user
(no administrator needed), adds a Start menu entry and can start with Windows. It is not code-signed, so Windows may
warn that it is unrecognised: **More info › Run anyway**. It needs Tailscale signed in as the owner of Claude Control to reach it.

**Updates:** the app checks on start, every few hours and from the tray's *Check for updates*. It reads
`latest.json` here, downloads the release asset, and installs it only when its size and SHA-256 match; when GitHub
cannot be reached it asks Claude Control on the Dell instead.

Built apps here; the source is the public [Claude Control](https://github.com/neil-bh/claude-control-core) project (MIT), which has the server, this app and the Android app. These builds are the maintainer's own. Check a download against the SHA-256 above (PowerShell:
`Get-FileHash <file>`; Linux: `sha256sum <file>`).
