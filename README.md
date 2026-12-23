<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-dark.svg">
  <img src="docs/images/banner-light.svg" alt="App Releases: a green download arrow on a tray beside the name, and a card listing the latest releases, each verified" width="880">
</picture>

**Downloads and the update feed for our self-updating apps: where each app looks for a new version, and where you pick
up a first install.**

**[Get an app](#the-apps)**

[Install and update](#install-and-update) &nbsp;|&nbsp;
[How it works](#how-it-works) &nbsp;|&nbsp;
[Honest limits](#honest-limits) &nbsp;|&nbsp;
[Publishing](#publishing) &nbsp;|&nbsp;
[Contribute](#contributing-and-community)

</div>

## What it is, and why it exists

Apps that update themselves need one stable place to ask "is there a newer build?" and one place to download it from.
This repository is both, for every app listed below. It holds **built apps only**: the builds are
[GitHub Release](https://github.com/neil-bh/app-releases/releases) assets, nothing binary is committed, and each app's
`latest.json` says which release an installed copy should offer. Two of the apps have a public source project (see [Our public projects](#our-public-projects)); the others keep their source private.

## The apps

<!-- index:start (tools/publish writes this table) -->
| App | Latest |
|:-:|---|
| <a href="apps/claude-control-android/README.md"><img src="apps/claude-control-android/logo.png" width="112" alt=""></a><br>**[Claude Control for Android](apps/claude-control-android/README.md)**<br>Android 10+ | Claude Control on your Android phone: your sessions, usage, widgets and approvals, and Claude Control in Android Auto.<br><br>**1.14.2** · 2026-12-09<br>[Download .apk](https://github.com/neil-bh/app-releases/releases/download/claude-control-android-v1.14.2/ClaudeControlAndroid-1.14.2.apk) (25.5 MB) · [What's new](apps/claude-control-android/CHANGELOG.json) |
| <a href="apps/claude-control-windows/README.md"><img src="apps/claude-control-windows/logo.png" width="112" alt=""></a><br>**[Claude Control for Windows](apps/claude-control-windows/README.md)**<br>Windows 10/11 (64-bit) | Claude Control in a window of its own, with your Claude usage in the Windows notification area.<br><br>**1.7.10** · 2026-11-27<br>[Download .exe](https://github.com/neil-bh/app-releases/releases/download/claude-control-windows-v1.7.10/ClaudeControl-1.7.10.exe) (13.5 MB) · [What's new](apps/claude-control-windows/CHANGELOG.json) |
| <a href="apps/family-game-night/README.md"><img src="apps/family-game-night/logo.png" width="112" alt=""></a><br>**[Neil's Nonsense](apps/family-game-night/README.md)**<br>Android (arm64) | A party phrase game for the family: test builds for Android.<br><br>**512114** · 2026-12-22<br>[Download .apk](https://github.com/neil-bh/app-releases/releases/download/family-game-night-v512114/FamilyGameNight-512114.apk) (35.6 MB) · [What's new](apps/family-game-night/CHANGELOG.json) |
| <a href="apps/rbv-control/README.md"><img src="apps/rbv-control/logo.png" width="112" alt=""></a><br>**[RBV Control](apps/rbv-control/README.md)**<br>Windows 10/11 (64-bit) | Remote Browser View: lets Claude on the Dell see and drive a browser on the laptop, with the owner's permission.<br><br>**1.6.0** · 2026-12-23<br>[Download .exe](https://github.com/neil-bh/app-releases/releases/download/rbv-control-v1.6.0/RBVControl-1.6.0.exe) (12.9 MB) · [What's new](apps/rbv-control/CHANGELOG.json) |
| <a href="apps/tunnel-control/README.md"><img src="apps/tunnel-control/logo.png" width="112" alt=""></a><br>**[Tunnel Control](apps/tunnel-control/README.md)**<br>Windows 10/11 (64-bit) | Keeps the SSH forwards from a Windows PC to the Dell up (Rojo, Studio MCP and friends), from the notification area.<br><br>**1.9.1** · 2026-12-23<br>[Download .exe](https://github.com/neil-bh/app-releases/releases/download/tunnel-control-v1.9.1/TunnelControl-1.9.1.exe) (12.0 MB) · [What's new](apps/tunnel-control/CHANGELOG.json) |
<!-- index:end -->

*Click an app's name for what it does, how to install it and its full release notes. Each download is checked by the app
itself (size and SHA-256) before it installs; the fingerprint is on the app's page if you want to check it by hand.*

## Our public projects

The apps above are builds. These are the projects whose source is public, each with its own repository (and website where it has one).

| | Project | Links |
|:-:|---|---|
| <img src="docs/images/projects/ssh-tunnel-control.png" width="64" alt=""> | **Tunnel Control**<br>A Windows tray app that keeps your SSH port forwards running, checks each one really works, and shows their traffic. MIT. | [GitHub](https://github.com/neil-bh/ssh-tunnel-control) · its build is in the table above |
| <img src="docs/images/projects/remote-browser-view.png" width="64" alt=""> | **Remote Browser View**<br>Let a coding agent on a remote server see the web: headless screenshots and readable text, plus your own browser behind a permission gate. MIT. | [GitHub](https://github.com/neil-bh/remote-browser-view) · its Windows app, RBV Control, is in the table above |
| <img src="docs/images/projects/guardiantube.png" width="64" alt=""> | **GuardianTube**<br>Parental controls for YouTube: block the channels, videos and words you choose, with a profile for each child. GPL-3.0. | [GitHub](https://github.com/neil-bh/guardiantube) · [Website](https://guardiantube.onedev-uk.workers.dev/) |
| <img src="docs/images/projects/guardiansupportblock.png" width="64" alt=""> | **GuardianSupportBlock**<br>A free, community-reviewed block list that YouTube apps can share, so a parent's careful "no" helps every family. AGPL-3.0. | [GitHub](https://github.com/neil-bh/guardiansupportblock) · [Website](https://guardiansupportblock.onedev-uk.workers.dev/) |
| <img src="docs/images/projects/jamf-smart-group-renamer.png" width="64" alt=""> | **Jamf Smart Group Renamer**<br>Renames a Jamf Pro smart computer group and repairs everything that referenced it, without leaving any group without its criteria. MIT. | [GitHub](https://github.com/neil-bh/jamf-smart-group-renamer) |
| <img src="docs/images/projects/apple-bingo.png" width="64" alt=""> | **Apple Event Bingo**<br>An interactive bingo game for the Apple keynote: 24 predictions, live marking and shareable results. An independent fan project. | [GitHub](https://github.com/neil-bh/apple-bingo) · [Play](https://neil-bh.github.io/apple-bingo/) |

## Install and update

| Platform | First install | After that |
|---|---|---|
| **Windows** | Download the `.exe` from the table, run it. | The app checks here itself and offers the update. |
| **Android** | Download the `.apk` on the phone, open it, allow your browser to install apps when asked. | The app checks here itself and hands the new APK to Android's installer (Android asks you to confirm). |

## How it works

- Each app reads `https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/<app-id>/latest.json`: the version, the
  release asset's URL, its size and its SHA-256.
- The app downloads that asset over https and checks the size and SHA-256 **before** it installs anything; a mismatch
  installs nothing.
- Some apps fall back to an older source (a private server, over Tailscale) only when GitHub cannot be reached.
- The format of `latest.json`, the tag and asset naming, and the rules for publishing are the contract:
  [docs/RELEASES.md](docs/RELEASES.md).

## Honest limits

- **Builds are unsigned.** Windows SmartScreen and Android's installer may warn you. The size and SHA-256 check protects
  against a damaged or swapped download, but it is only as trustworthy as this repository.
- **The apps are not part of the MIT licence.** The licence covers this repository's own files (`tools/`, `docs/`, the page
  text). Each app's page says what it is and under what terms it is offered.
- **A small project, looked after in spare time.** Answers may take a few days.
- Windows apps are 64-bit Windows 10/11 only; the Android apps need Android 10 or newer (see each app's page).

## What is in here

```
apps/<app-id>/   app.json · logo.png · README.md · CHANGELOG.json · latest.json   (one folder per app)
docs/RELEASES.md the contract: layout, latest.json, how an app checks, how to publish
docs/images/     the banner and social preview
tools/           publish · check · test   (Python, standard library only)
```

## Publishing

For the owner, from the Dell. Nothing here is edited by hand: `tools/publish` writes the release, `latest.json`, the app's
"Latest" line and the table above.

```
tools/publish <app-id> <version> <file> --changelog <the app's CHANGELOG.json> --notes-from-changelog   # --dry-run first
tools/check     # validates every app folder and the table above
tools/test      # tests the tools
```

It secret-scans the file first and refuses on a hit. **Adding an app:** a folder `apps/<app-id>/` with `app.json`,
`CHANGELOG.json`, a `README.md` and a 128 px `logo.png`, then publish its first release.

## Contributing and community

Fixes to the docs and the tools are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Questions and ideas go to
[Discussions](https://github.com/neil-bh/app-releases/discussions), bugs to
[Issues](https://github.com/neil-bh/app-releases/issues/new/choose), and security problems to
[SECURITY.md](SECURITY.md). Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md); [SUPPORT.md](SUPPORT.md)
says where to get help.

## Licence

[MIT](LICENSE), for this repository's own files; the apps are separate (see [Honest limits](#honest-limits)).
