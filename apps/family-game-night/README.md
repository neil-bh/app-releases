# Neil's Nonsense

<img src="logo.png" width="96" align="right" alt="">

A party phrase game for the family: test builds for Android.

| | |
|---|---|
| Platform | Android (arm64) |
| Releases | tag `family-game-night-v<build>`, file `FamilyGameNight-<build>.apk` |
| What's new | [CHANGELOG.json](CHANGELOG.json) |
| For the app's updater | [latest.json](latest.json) (`https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/family-game-night/latest.json`) |

<!-- latest:start (tools/publish writes this line) -->
**Latest:** [Neil's Nonsense 518349](https://github.com/neil-bh/app-releases/releases/download/family-game-night-v518349/FamilyGameNight-518349.apk) (2026-12-26, 35.7 MB, SHA-256 `88117b86aa2d3365ab59da174c96eb0871716ca63d78b47f9913dc14b712602c`) · [all releases](https://github.com/neil-bh/app-releases/releases?q=family-game-night&expanded=true)
<!-- latest:end -->

**Install:** on an Android phone, download the `.apk` from the latest release and open it.

**Updates:** the game reads `latest.json` here on start and offers *Update now*, after checking the download's size and
SHA-256. Its build number is minutes since 2026-01-01 UTC, so it always increases. Releases are published by its own
`scripts/release_apk.sh`, which uses `tools/publish`.

Built apps only: the source is private. Check a download against the SHA-256 above (PowerShell:
`Get-FileHash <file>`; Linux: `sha256sum <file>`).
