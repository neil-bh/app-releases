# Status: app-releases

_Updated 2026-12-27._

## Where it is
- All 5 self-updating apps are published and match their sources (E1, 23 Dec: each `latest.json` version equals the source project's newest version): Claude Control for Android 1.14.2 (id `claude-control-android`; `cc-companion` is its mirrored legacy feed), Claude Control for Windows 1.7.10, RBV Control 1.6.1, Tunnel Control 1.9.1, Neil's Nonsense (id `family-game-night`, renamed 17 Dec, id/tag/asset unchanged) build 512114.
- `README.md` is the home page, in the same style as the other public repos (banner, nav, honest limits, community links); the table between its `index` markers is written by `tools/publish`, and `tools/check` fails if it is stale.
- Table links carry small icons (24 Dec): `docs/images/icons/<name>.svg`, picked by `index_table` from the link label in lower case (`github`, `website`, `play`), plus `download` and `whats-new`; a label with no icon file shows plain text. The two apps with a public repo label it "GitHub", like the projects.
- Public-repo parity (23 Dec): MIT `LICENSE` (repo files only, not the apps), `SECURITY.md`, `SUPPORT.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.editorconfig`, `.github/` (issue forms, PR template, CODEOWNERS, FUNDING, dependabot, `check` workflow), `docs/images/` banner and social preview. Repo settings matched to ssh-tunnel-control (description, topics, Discussions on, wiki off, vulnerability reporting and alerts).
- `tools/publish` secret-scans every build; one exact public Firebase key is allowed for Neil's Nonsense only (`tools/scan-allow.json`).

## Next
1. Template is at 0.66.6 (pushed 26 Dec).
1a. Server Auto Sleep added to `docs/projects.json` with its logo (26 Dec, asked by the server-autosleep-overlay session as a relay of Neil's house-style order; gate passes, E3). Pushed 26 Dec on Neil's yes; row seen on the live page (E4).
1b. `public-repo check ~/projects/app-releases --quiet` (27 Dec, before the pin): 0 FAIL, 8 WARN, 56 ok. Done 27 Dec: actions pinned to a SHA. Recorded as exceptions in `docs/DECISIONS.md`: no Quick start, no VERSION, no root CHANGELOG.md. Still open, all Neil's call: a Sponsor link at the end of the README nav row; session files tracked in this public repo (`CLAUDE.md`, `.baseline`, `.claude/`, `docs/STATUS.md`, `docs/DECISIONS.md`, `docs/learnings.md`; house style keeps them local-only, removing them is a public commit); README is 151 lines against about 130; no real screenshot.
2. Upload `docs/images/social-preview.png` as the repo's social preview (GitHub has no API for it): Settings > General > Social preview.
3. Branch protection is on for `main` (required check `check`, admins not enforced), so `tools/publish` still pushes straight to `main`; see `docs/DECISIONS.md` 27 Dec.
4. When an app's icon changes, refresh its logo with `tools/logo` in the same push as its release, (the banner and social preview in `docs/images/` are generic and need no change).

## Waiting on others
- (done 23 Dec) RBV Control 1.6.1 shipped with the orange-eye icon; page logo and project row refreshed.
- Claude Control for Windows and Android: new separate icons (masters in `~/projects/_handoff/files/cc-icon-variants-2026-12-23/`) are for the claude-control session to build in and release; the page already shows them.

## Known issues
- Neil still has to confirm in Google Cloud that the Firebase key is restricted to the app's package name and signing SHA-1 (the allowlist assumes it).
