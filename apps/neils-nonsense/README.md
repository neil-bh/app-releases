# Neil's Nonsense

<img src="logo.png" width="96" align="right" alt="">

A party phrase game for family and friends: read the nonsense out loud until somebody hears the real phrase. Pass one
phone round, play online, or play on your own.

## Get the game

- **Android:** the download just below, then [four short steps](INSTALL.md#android).
- **Google Play:** [join the test](https://play.google.com/apps/testing/app.onedevelopment.neilsnonsense) (invited testers only for now).
- **iPhone and iPad:** [the file and the steps](INSTALL.md#iphone-and-ipad). It takes a computer.
- **Any device:** [play in a browser](https://neils-nonsense.web.app/), nothing to install.

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Download Neil's Nonsense 2.4.0 (.apk)](https://github.com/neil-bh/app-releases/releases/download/neils-nonsense-v522707/NeilsNonsense-522707.apk) · 29 Dec 2026 · 36.5 MB · [What's new](CHANGELOG.md) · [all releases](https://github.com/neil-bh/app-releases/releases?q=neils-nonsense&expanded=true)

Build 522707. To check the download, its SHA-256 is `d96857929422e03721beadf54e66fb9dc39bcc1903e9357257916fae673e37aa`
<!-- latest:end -->

The game tells you when there is an update and offers *Update now*. It checks the download's size and SHA-256 before
installing it.

## Trailer

[![Neil's Nonsense: play the trailer on YouTube](trailer.jpg)](https://youtu.be/XjBASTuMDKQ)

## Details

- **Check a download by hand:** compare its SHA-256 with the one above (PowerShell: `Get-FileHash <file>`; Linux: `sha256sum <file>`).
- **Releases:** tag `neils-nonsense-v<build>`, file `NeilsNonsense-<build>.apk`.
- **Version and build:** players see a version such as 2.4.0. The update feed uses the build number, which is minutes since 2026-01-01 UTC, so it always increases.
- **For the app's updater:** [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/neils-nonsense/latest.json`). Release notes as data: [CHANGELOG.json](CHANGELOG.json).
- **iPhone and iPad:** [their own page](../neils-nonsense-ios/README.md).
- Built apps only: the source is private. Releases are published by the game's own `scripts/release_apk.sh`, which uses `tools/publish`.
