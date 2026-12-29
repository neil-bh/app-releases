<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-dark.svg">
  <img src="docs/images/banner-light.svg" alt="One Development: App Releases. A green download arrow on a tray beside the name, and a card listing the latest releases, each verified" width="880">
</picture>

**Downloads and the update feed for our self-updating apps: where each app looks for a new version, and where you pick
up a first install.**

**[Get an app](#the-apps-and-projects)**

[Install and update](#install-and-update) &nbsp;|&nbsp;
[How it works](#how-it-works) &nbsp;|&nbsp;
[Honest limits](#honest-limits) &nbsp;|&nbsp;
[Publishing](#publishing) &nbsp;|&nbsp;
[Contribute](#contributing-and-community) &nbsp;|&nbsp;
[Sponsor](https://buymeacoffee.com/one.development)

</div>

## What it is, and why it exists

Apps that update themselves need one stable place to ask "is there a newer build?" and one place to download it from.
This repository is both, for every app listed below, all of them made and maintained by One Development. It holds **built apps only**: the builds are
[GitHub Release](https://github.com/neil-bh/app-releases/releases) assets, nothing binary is committed, and each app's
`latest.json` says which release an installed copy should offer. The table below also lists our other public projects, which have no releases here, with their links. Most of the apps have a public source project (their row links to it).

## The apps and projects

<!-- index:start (tools/publish writes this table) -->
<table>
<thead><tr><th></th><th align="left">Name</th><th align="left">What it is, and where to get it</th></tr></thead>
<tbody>
<tr>
<td width="112" align="center" valign="middle"><a href="apps/claude-control-android/README.md"><img src="apps/claude-control-android/logo.png" width="96" alt=""></a></td>
<td width="220" valign="middle"><b><a href="apps/claude-control-android/README.md">Claude Control for Android</a></b><br>Android 10+</td>
<td valign="middle">Claude Control on your Android phone: your sessions, usage, widgets and approvals, and Claude Control in Android Auto.<br><br><b>1.14.6</b> · 2026-12-29 · 25.8 MB<br><a href="https://github.com/neil-bh/app-releases/releases/download/claude-control-android-v1.14.6/ClaudeControlAndroid-1.14.6.apk"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download .apk</a> · <a href="apps/claude-control-android/CHANGELOG.json"><img src="docs/images/icons/whats-new.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;What's new</a> · <a href="https://github.com/neil-bh/claude-control-core"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><a href="apps/claude-control-windows/README.md"><img src="apps/claude-control-windows/logo.png" width="96" alt=""></a></td>
<td width="220" valign="middle"><b><a href="apps/claude-control-windows/README.md">Claude Control for Windows</a></b><br>Windows 10/11 (64-bit)</td>
<td valign="middle">Claude Control in a window of its own, with your Claude usage in the Windows notification area.<br><br><b>1.7.15</b> · 2026-12-29 · 13.7 MB<br><a href="https://github.com/neil-bh/app-releases/releases/download/claude-control-windows-v1.7.15/ClaudeControl-1.7.15.exe"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download .exe</a> · <a href="apps/claude-control-windows/CHANGELOG.json"><img src="docs/images/icons/whats-new.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;What's new</a> · <a href="https://github.com/neil-bh/claude-control-core"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><a href="apps/family-game-night/README.md"><img src="apps/family-game-night/logo.png" width="96" alt=""></a></td>
<td width="220" valign="middle"><b><a href="apps/family-game-night/README.md">Neil's Nonsense</a></b><br>Android, iPhone and iPad</td>
<td valign="middle">A party phrase game for family and friends.<br><br><b>522232</b> · 2026-12-29 · 36.2 MB<br><a href="https://github.com/neil-bh/app-releases/releases/download/family-game-night-v522232/FamilyGameNight-522232.apk"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download for Android (.apk)</a><br><a href="https://play.google.com/apps/testing/app.onedevelopment.neilsnonsense"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download via Google Play</a> (testers only for now)<br><a href="https://github.com/neil-bh/app-releases/releases/download/family-game-night-ios-v521487/NeilsNonsense-521487.ipa"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download for iOS/iPadOS (.ipa)</a><br><a href="https://fgn-party-game.web.app/"><img src="docs/images/icons/play.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Play in a browser</a><br><br><a href="apps/family-game-night/CHANGELOG.json"><img src="docs/images/icons/whats-new.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;What's new</a> · <a href="https://github.com/neil-bh/app-releases/blob/main/apps/family-game-night/INSTALL.md">How to install</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><a href="apps/rbv-control/README.md"><img src="apps/rbv-control/logo.png" width="96" alt=""></a></td>
<td width="220" valign="middle"><b><a href="apps/rbv-control/README.md">RBV Control</a></b><br>Windows 10/11 (64-bit)</td>
<td valign="middle">Remote Browser View: lets Claude on the Dell see and drive a browser on the laptop, with the owner's permission.<br><br><b>1.6.2</b> · 2026-12-27 · 12.8 MB<br><a href="https://github.com/neil-bh/app-releases/releases/download/rbv-control-v1.6.2/RBVControl-1.6.2.exe"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download .exe</a> · <a href="apps/rbv-control/CHANGELOG.json"><img src="docs/images/icons/whats-new.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;What's new</a> · <a href="https://github.com/neil-bh/remote-browser-core"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><a href="apps/tunnel-control/README.md"><img src="apps/tunnel-control/logo.png" width="96" alt=""></a></td>
<td width="220" valign="middle"><b><a href="apps/tunnel-control/README.md">Tunnel Control</a></b><br>Windows 10/11 (64-bit)</td>
<td valign="middle">Keeps the SSH forwards from a Windows PC to the Dell up (Rojo, Studio MCP and friends), from the notification area.<br><br><b>1.9.2</b> · 2026-12-29 · 12.0 MB<br><a href="https://github.com/neil-bh/app-releases/releases/download/tunnel-control-v1.9.2/TunnelControl-1.9.2.exe"><img src="docs/images/icons/download.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Download .exe</a> · <a href="apps/tunnel-control/CHANGELOG.json"><img src="docs/images/icons/whats-new.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;What's new</a> · <a href="https://github.com/neil-bh/tunnel-control-core"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><img src="docs/images/projects/guardiantube.png" width="96" alt=""></td>
<td width="220" valign="middle"><b>GuardianTube</b><br>Smart TV apps and website</td>
<td valign="middle">Parental controls for YouTube: block the channels, videos and words you choose, with a profile for each child. For Samsung TVs from 2021. Two more versions are Untested, and testers are welcome: one for Samsung TVs from 2017 to 2020, and one for Android TV and Google TV (Android 7 or later; TVs, sticks and boxes with a remote, not phones or tablets). GPL-3.0.<br><br><a href="https://github.com/neil-bh/guardiantube"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a> · <a href="https://guardiantube.onedev-uk.workers.dev/"><img src="docs/images/icons/website.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Website</a> · <a href="https://github.com/neil-bh/guardiantube/issues/new?template=device_support.yml">Report a test</a> · <a href="https://guardiantube.onedev-uk.workers.dev/set-up#android">Android TV steps (Untested)</a> · <a href="https://github.com/neil-bh/guardiantube/discussions">Questions</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><img src="docs/images/projects/guardiansupportblock.png" width="96" alt=""></td>
<td width="220" valign="middle"><b>GuardianSupportBlock</b><br>Web service and open data</td>
<td valign="middle">A free, community-reviewed block list that YouTube apps can share, so a parent's careful "no" helps every family. AGPL-3.0.<br><br><a href="https://github.com/neil-bh/guardiansupportblock"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a> · <a href="https://guardiansupportblock.onedev-uk.workers.dev/"><img src="docs/images/icons/website.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Website</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><img src="docs/images/projects/server-autosleep-core.png" width="96" alt=""></td>
<td width="220" valign="middle"><b>Server Auto Sleep</b><br>Linux service</td>
<td valign="middle">Suspends an idle Linux server, powers it off if it stays idle, and wakes it on LAN. Installs log-only, with add-ons for Jellyfin, Home Assistant, Uptime Kuma and Claude Code. MIT.<br><br><a href="https://github.com/neil-bh/server-autosleep-core"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><img src="docs/images/projects/jamf-smart-group-renamer.png" width="96" alt=""></td>
<td width="220" valign="middle"><b>Jamf Smart Group Renamer</b><br>Python 3 script for Jamf Pro</td>
<td valign="middle">Renames a Jamf Pro smart computer group and repairs everything that referenced it, without leaving any group without its criteria. MIT.<br><br><a href="https://github.com/neil-bh/jamf-smart-group-renamer"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a></td>
</tr>
<tr>
<td width="112" align="center" valign="middle"><img src="docs/images/projects/apple-bingo.png" width="96" alt=""></td>
<td width="220" valign="middle"><b>Apple Event Bingo</b><br>Web game</td>
<td valign="middle">An interactive bingo game for the Apple keynote: 24 predictions, live marking and shareable results. An independent fan project.<br><br><a href="https://github.com/neil-bh/apple-bingo"><img src="docs/images/icons/github.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;GitHub</a> · <a href="https://neil-bh.github.io/apple-bingo/"><img src="docs/images/icons/play.svg" width="16" height="16" align="absmiddle" alt="">&nbsp;Play</a></td>
</tr>
</tbody>
</table>
<!-- index:end -->

*Click an app's name for what it does, how to install it and its full release notes. Each download is checked by the app
itself (size and SHA-256) before it installs; the fingerprint is on the app's page if you want to check it by hand.*

## Install and update

| Platform | First install | After that |
|---|---|---|
| **Windows** | Download the `.exe` from the table, run it. | The app checks here itself and offers the update. |
| **Android** | Download the `.apk` on the phone, open it, allow your browser to install apps when asked. | The app checks here itself and hands the new APK to Android's installer (Android asks you to confirm). |
| **iPhone, iPad** | Neil's Nonsense only: [the install guide](apps/family-game-night/INSTALL.md#iphone-and-ipad). | SideStore offers updates, or install the new `.ipa` over the top. |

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
