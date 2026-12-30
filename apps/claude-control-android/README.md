# Claude Control for Android

<img src="logo.png" width="96" align="right" alt="">

Claude Control on an Android phone: your Claude Code sessions, usage notification and widgets, approvals, and Claude
Control in Android Auto. Needs Android 10 or newer.

This is the maintainer's own build of the open-source [Claude Control](https://github.com/neil-bh/claude-control-core) project (MIT), which has the server, the Windows app and this app. To run it yourself, start from that project's page: it has the source and the set-up guide.

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Download Claude Control for Android 1.15.0 (.apk)](https://github.com/neil-bh/app-releases/releases/download/claude-control-android-v1.15.0/ClaudeControlAndroid-1.15.0.apk) · 29 Dec 2026 · 25.8 MB · [What's new](CHANGELOG.md) · [all releases](https://github.com/neil-bh/app-releases/releases?q=claude-control-android&expanded=true)

To check the download, its SHA-256 is `44cbe2f7f657bf0ccc0f6c7dfd488166610f895b70c0a97e475d0357fc6937c9`
<!-- latest:end -->

## Install

On the phone, download the `.apk` above and open it (allow your browser to install apps when Android asks). Then open
Claude Control on the phone and use *Set up the app* to link it to your Claude Control server.

It was "CC Companion" until 1.0.0, and installs over it, keeping its link and settings.

## Updates

Settings › *Get the update* in the app reads `latest.json` here, downloads the APK, checks its SHA-256 and hands it to
Android's installer (Android asks you to confirm). When GitHub cannot be reached it falls back to the Claude Control
server it is linked to. Older copies of the app read the `cc-companion` feed, which every release here also updates.

## Details

- **Check a download by hand:** compare its SHA-256 with the one above (PowerShell: `Get-FileHash <file>`; Linux: `sha256sum <file>`).
- **Releases:** tag `claude-control-android-v<version>`, file `ClaudeControlAndroid-<version>.apk`.
- **For the app's updater:** [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/claude-control-android/latest.json`). Release notes as data: [CHANGELOG.json](CHANGELOG.json).
