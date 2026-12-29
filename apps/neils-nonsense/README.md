# Neil's Nonsense

<img src="logo.png" width="96" align="right" alt="">

A party phrase game for family and friends, on Android, iPhone, iPad and [in the browser](https://neils-nonsense.web.app/).

**[How to install it](INSTALL.md)**: short steps for every device.

| | |
|---|---|
| Android | the `.apk` below, or [Google Play](https://play.google.com/apps/testing/app.onedevelopment.neilsnonsense) (testers only for now) |
| iPhone and iPad | [its own page](../neils-nonsense-ios/README.md) |
| Any device | [play in a browser](https://neils-nonsense.web.app/), nothing to install |
| Releases | tag `neils-nonsense-v<build>`, file `NeilsNonsense-<build>.apk` |
| What's new | [CHANGELOG.json](CHANGELOG.json) |
| For the app's updater | [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/neils-nonsense/latest.json`) |

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Neil's Nonsense 522707](https://github.com/neil-bh/app-releases/releases/download/neils-nonsense-v522707/NeilsNonsense-522707.apk) (2026-12-29, 36.5 MB, SHA-256 `d96857929422e03721beadf54e66fb9dc39bcc1903e9357257916fae673e37aa`) · [all releases](https://github.com/neil-bh/app-releases/releases?q=neils-nonsense&expanded=true)
<!-- latest:end -->

**Watch the trailer:**

[![Neil's Nonsense: play the trailer on YouTube](trailer.jpg)](https://youtu.be/XjBASTuMDKQ)

**Install:** on an Android phone, download the `.apk` from the latest release and open it. [INSTALL.md](INSTALL.md) has the
steps, and the ways to install on iPhone and iPad.

**Updates (Android):** the game reads `latest.json` here on start and offers *Update now*, after checking the download's size and
SHA-256. Its build number is minutes since 2026-01-01 UTC, so it always increases. Releases are published by its own
`scripts/release_apk.sh`, which uses `tools/publish`.

Built apps only: the source is private. Check a download against the SHA-256 above (PowerShell:
`Get-FileHash <file>`; Linux: `sha256sum <file>`).
