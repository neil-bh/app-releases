# Tunnel Control

<img src="logo.png" width="96" align="right" alt="">

Keeps the SSH forwards from a Windows PC to the Dell up (Rojo, Studio MCP and friends), from the notification area.

| | |
|---|---|
| Platform | Windows 10/11 (64-bit) |
| Releases | tag `tunnel-control-v<version>`, file `TunnelControl-<version>.exe` |
| What's new | [CHANGELOG.json](CHANGELOG.json) |
| For the app's updater | [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/tunnel-control/latest.json`) |

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Tunnel Control 1.9.2](https://github.com/neil-bh/app-releases/releases/download/tunnel-control-v1.9.2/TunnelControl-1.9.2.exe) (2026-12-29, 12.0 MB, SHA-256 `4638e0525750197846de225a67642f3e9f109c44657cff92259943c5d7c9aaa3`) · [all releases](https://github.com/neil-bh/app-releases/releases?q=tunnel-control&expanded=true)
<!-- latest:end -->

**Install:** download the `.exe` from the latest release and run it: it installs itself like a normal Windows app.

**Updates:** Help › *Check for updates* (and a check every few hours). See [docs/RELEASES.md](../../docs/RELEASES.md) for how
an app checks this repo.

Built apps only here: this is a personal build of the public [Tunnel Control](https://github.com/neil-bh/tunnel-control-core) project (MIT), whose source and
own releases live in that repository. Project page: https://github.com/neil-bh/tunnel-control-core Check a download against the SHA-256 above (PowerShell:
`Get-FileHash <file>`; Linux: `sha256sum <file>`).
