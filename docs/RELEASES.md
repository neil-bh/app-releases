# Releases: the contract

This repo is **public**. It holds built apps and their release notes for private projects, never source. Everything
here (READMEs, changelogs, `latest.json`, the binaries on the Releases page) can be read and downloaded by anyone, so
a build must contain nothing secret: `tools/publish` refuses a file with secret-shaped strings in it.

## Layout

```
apps/<app-id>/
  app.json        who the app is: id, name, platform, ext, asset_name, summary, min_os?, links?, tag?, asset?
  logo.png        128 px logo, shown in the root README's table and on the app's page
  README.md       what it is, how to install and update it; its "Latest" line is written by tools/publish
  CHANGELOG.json  {app: <app-id>, entries: [{version, date, title, notes[], version_name?}]}, newest first
  CHANGELOG.md    the same as a page people can read ("What's new"), written by tools/publish
  latest.json     what an app reads to update itself (below); present once something is published
  sidestore.json  an iPhone app's source for SideStore and AltStore (below), written by tools/publish
  ...             any other release document (install guide, screenshots, known issues) may sit beside these
tools/            publish, check, test (Python standard library)
docs/RELEASES.md  this file
README.md         index of the apps; its table is written by tools/publish
```

Binaries are **GitHub Release assets**, never committed (`tools/check` fails if one is). Each release is tagged
`<app-id>-v<version>` and its one asset is named `<asset_name>-<version>.<ext>` (e.g. `tunnel-control-v1.7.1` /
`TunnelControl-1.7.1.exe`). An app may use another scheme through `tag`/`asset` templates in its `app.json`; none does now (Neil's Nonsense
moved to the uniform scheme with build numbers as versions, ADR-0020 in its project).

| App id | App | Platform |
|---|---|---|
| `claude-control-windows` | Claude Control for Windows | Windows |
| `claude-control-android` | Claude Control for Android (was CC Companion) | Android |
| `cc-companion` | old feed of the above, not listed (`superseded_by`) | Android |
| `tunnel-control` | Tunnel Control | Windows |
| `rbv-control` | RBV Control | Windows |
| `neils-nonsense` | Neil's Nonsense | Android |
| `neils-nonsense-ios` | Neil's Nonsense, in the same table row | iPhone and iPad |
| `family-game-night`, `family-game-night-ios` | old feeds of the two above, not listed (`superseded_by`) | Android; iPhone and iPad |

## What people see: `version_name`, `CHANGELOG.md`, `featured`

All three are optional and change nothing an installed app reads.

- **`version_name`** is for an app whose feed `version` is a build number. `latest.json` keeps the build number, because
  installed copies compare it. Give the newest entry of the changelog you pass to `tools/publish` one more field,
  `"version_name": "2.4.0"` (letters, digits, dots, `+` and `-`), and the home table, the app's "Latest" line, its
  "What's new" page and the GitHub release title show 2.4.0, with the build number beside it where it helps. Without
  it they show `version`, as before. For an `.ipa` with `sidestore`, `tools/publish` fills it in from the file itself.
- **`CHANGELOG.md`** is `CHANGELOG.json` as a page, written and committed by `tools/publish` on every release; the
  table's "What's new" links to it, or to `CHANGELOG.json` while there is none. Never edit it.
  `tools/check --fix-index` rewrites it, the "Latest" lines and the table from the files as they are.
- **`"featured": true`** in `app.json` lists that app first in the home table; the rest follow in order of id.

A download link reads "Download for Android (.apk)", "Download for Windows (.exe)" or "Download for iPhone and iPad
(.ipa)" unless `app.json` has its own `download_label`.

## One app on several systems

An app id has one kind of file, so an iPhone version is its own app id. Its `app.json` has `"listed_with": "<main id>"`: no
row of its own, its download shows in the main app's row. `"download_label"` is the text of a download link, and
`"download_links"` (`[{label, url, note?}]`) adds places that are not releases here, such as Google Play,
and `"play_links"` ways to use the app without installing it, listed last.

`"sidestore": {bundle_id, developer, subtitle, description, tint, website}` makes `tools/publish` write `sidestore.json`,
the source SideStore and AltStore Classic read, with the newest five versions. The version, build, oldest iOS and
permission texts come from the `.ipa` itself, because those apps refuse a file that differs. `version` here is the build
number (`CFBundleVersion`). Never add a `marketplaceID`: SideStore then refuses the source.

`apps/neils-nonsense-ios/announcements.json` (`{"id", "title", "body", "until"?, "image"?}`) is what the app shows its players, as a
notification on iPhone and a card on the home screen: a message whose `id` is higher than the last one seen.
`tools/announce neils-nonsense-ios "Title" "Message"` writes it, the same words as `"news"` in `sidestore.json`, and the
copies for older apps in `apps/family-game-night-ios/`. It commits nothing. Use it only when the owner asks for that message,
then commit the files it names. `tools/check` fails when the old and new files differ.

## Renamed apps: `mirror` and `superseded_by`

When an app changes id (CC Companion became Claude Control for Android) copies already installed keep reading their
old feed. The new app's `app.json` lists the old id under `"mirror"`; each `tools/publish` of the new app then also
writes `apps/<old-id>/latest.json` and `CHANGELOG.json` (`app` = the old id, the same release and file; `sidestore.json` too when the old app.json has `sidestore`), so the old
copy can update straight to the new app. The old app's `app.json` carries `"superseded_by"` and the tag/asset
templates of the new one: it is not listed in the home table and `tools/publish` refuses to publish it directly.

`"earlier": [{tag, asset}]` in both app.json files lets the feeds go on naming the last release made under the old tag until
the next one is published. It can go after that.

## latest.json

```json
{"app": "tunnel-control", "version": "1.7.1", "tag": "tunnel-control-v1.7.1", "asset": "TunnelControl-1.7.1.exe",
 "url": "https://github.com/neil-bh/app-releases/releases/download/tunnel-control-v1.7.1/TunnelControl-1.7.1.exe",
 "sha256": "<64 hex>", "size": 13095424, "date": "2026-11-18", "notes_title": "Tidies up after older versions",
 "min_os": "Windows 10"}
```

`version` is numbers and dots and is always the newest `CHANGELOG.json` entry; `notes_title` is that entry's title;
`url` is exactly `https://github.com/neil-bh/app-releases/releases/download/<tag>/<asset>`; `min_os` is optional.

## How an app checks for an update

1. `GET https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/<app-id>/latest.json`
   (a few seconds' timeout; raw.githubusercontent.com is a CDN with no API rate limit, unlike api.github.com's 60
   unauthenticated calls an hour, so checking every few hours from every device is fine. It may serve a copy up to
   about 5 minutes old.)
2. Check the JSON: `app` is this app's id, `version` is numbers and dots, `sha256` is 64 hex digits, `size` is
   believable, and `url` starts with `https://github.com/neil-bh/app-releases/releases/download/`. Anything else:
   treat as "cannot check", never as "up to date".
3. Compare `version` with the running version numerically, part by part (`1.10.0` is newer than `1.9.0`).
4. When newer: download `url` (GitHub redirects to its storage host; follow redirects, HTTPS only), up to `size`
   bytes and no more.
5. **Verify the size and the SHA-256 of the downloaded bytes before running, installing or swapping anything.** A
   mismatch is a failed update, said plainly; the download is deleted.
6. Install as the app already does (swap and restart on Windows, the package installer on Android).

Never put a token in an app: the repo is public and needs none. If GitHub cannot be reached, an app may fall back
to its old source (the maintainer's private server) and say where the update came from.

## Publishing a release

Only by the maintainer (or with his go-ahead): it is an outward publication.

```
tools/publish <app-id> <version> <file> --changelog <the app's own CHANGELOG.json> --notes-from-changelog --dry-run
tools/publish <app-id> <version> <file> --changelog <the app's own CHANGELOG.json> --notes-from-changelog
```

It refuses unless the changelog's newest entry is `<version>`, the file is the app's kind, and a scan of its strings
(ASCII and UTF-16, and every member of an APK/zip) finds no private key, GitHub/Tailscale/Anthropic/OpenAI/AWS/Slack/
Google token, JWT, bearer token or `password=`-style assignment (it prints only the pattern's name and offset). Then
it creates the release (not marked as the repo's Latest: the repo serves several apps), reads it back to check the
asset, writes `latest.json`, `CHANGELOG.json`, `CHANGELOG.md` and both READMEs, commits those paths and pushes. Apps see the release
once the push lands. A version is never re-published: publish a new version instead.

`tools/check` validates every app folder offline; `tools/test` tests both tools with a fake `gh` (never GitHub).

Neil's Nonsense publishes with its own `scripts/release_apk.sh` and `scripts/release_ipa.sh`, which build the changelog entry and call
`tools/publish`.
