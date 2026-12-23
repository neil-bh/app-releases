# Security

## What this repository is

The download page and update feed for a few apps. It holds **no source code and no binaries**: the builds are
[GitHub Release](https://github.com/neil-bh/app-releases/releases) assets, and each app's `latest.json` names the one release an installed app should
offer. The MIT licence covers this repository's own files (`tools/`, `docs/`, the page text), **not** the apps; each
app's page says what it is and where its source lives.

## How an update is trusted

- An installed app reads `https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/<app-id>/latest.json`,
  then downloads the build named there from this repository's release downloads over https, and checks the **exact size
  and SHA-256** before anything is installed. The fingerprint is also on each app's page, so you can check a download by
  hand (PowerShell `Get-FileHash <file>`; Linux `sha256sum <file>`).
- **Builds are unsigned.** The check is only as trustworthy as this repository and its owner's GitHub account: anyone who
  can push to `main` or edit a release can offer you a build. That is why only the owner publishes, through
  `tools/publish`, and why every publish reads the release back.
- `tools/publish` scans each build for secrets before it uploads anything, and refuses on a hit. The one exception is
  `tools/scan-allow.json`: the SHA-256 of one exact, public value per app and pattern, never the value itself.
- A published tag or asset an installed app may still read is never deleted or renamed. A bad build is withdrawn by
  putting the previous `latest.json` back and publishing the fix as a higher version.

## Reporting a vulnerability

Please report privately, through a [GitHub security advisory](https://github.com/neil-bh/app-releases/security/advisories/new) on this repository (Security
tab, "Report a vulnerability"). Do not open a public issue for it. Say which app and version and how to reproduce it.

This is a small project looked after in spare time: expect a first answer within about a week. Anything that lets an
installed app be offered a build that did not come from this repository's releases, or that gets a secret past the scan,
is treated as the most serious kind. For everything else, see [SUPPORT.md](SUPPORT.md).
