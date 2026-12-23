# Status: app-releases

_Updated 2026-12-23._

## Where it is
- All 5 self-updating apps are published and match their sources (E1, 23 Dec: each `latest.json` version equals the source project's newest version): Claude Control for Android 1.14.2 (id `claude-control-android`; `cc-companion` is its mirrored legacy feed), Claude Control for Windows 1.7.10, RBV Control 1.6.0, Tunnel Control 1.9.1, Neil's Nonsense (id `family-game-night`, renamed 17 Dec, id/tag/asset unchanged) build 512114.
- `README.md` is the home page, in the same style as the other public repos (banner, nav, honest limits, community links); the table between its `index` markers is written by `tools/publish`, and `tools/check` fails if it is stale.
- Public-repo parity (23 Dec): MIT `LICENSE` (repo files only, not the apps), `SECURITY.md`, `SUPPORT.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.editorconfig`, `.github/` (issue forms, PR template, CODEOWNERS, FUNDING, dependabot, `check` workflow), `docs/images/` banner and social preview. Repo settings matched to ssh-tunnel-control (description, topics, Discussions on, wiki off, vulnerability reporting and alerts).
- `tools/publish` secret-scans every build; one exact public Firebase key is allowed for Neil's Nonsense only (`tools/scan-allow.json`).

## Next
1. Template is at 0.65.0 (committed 3 Dec).
2. Upload `docs/images/social-preview.png` as the repo's social preview (GitHub has no API for it): Settings > General > Social preview.
3. Branch protection was left off on purpose: `tools/publish` pushes straight to `main`.
4. When an app's icon changes, refresh its logo with `tools/logo` in the same push as its release, (the banner and social preview in `docs/images/` are generic and need no change).

## Waiting on others
- RBV Control 1.6.1 (orange-eye icon, remote-browser session, waits for Neil's go): when it tells us it is released, refresh `apps/rbv-control/logo.png` and `docs/images/projects/remote-browser-view.png` with `tools/logo` from the new `appicon.svg`. Not before.
- Claude Control for Windows and Android: new separate icons (masters in `~/projects/_handoff/files/cc-icon-variants-2026-12-23/`) are for the claude-control session to build in and release; the page already shows them.

## Known issues
- Neil still has to confirm in Google Cloud that the Firebase key is restricted to the app's package name and signing SHA-1 (the allowlist assumes it).
