# Decisions: app-releases

One dated line per decision a later session would otherwise re-open: what was decided, and why.
Newest at the bottom. Only the owner session writes here.

- 2026-11-18: One public repo for every self-updating app; apps read `raw.githubusercontent.com/.../apps/<id>/latest.json` (CDN, no API rate limit), verify size and SHA-256, and fall back to the Dell only when GitHub is unreachable (contract: `docs/RELEASES.md`).
- 2026-11-18: Only `tools/publish` creates releases and writes `latest.json`, the app README's Latest line and the home-page table.
- 2026-11-20: Uniform tags and assets for every app (`<id>-v<version>`, `<AssetName>-<version>.<ext>`); Family Game Night moved to it, old `-b` tags deleted with Neil's consent.
- 2026-11-20: Secret-scan allowlist, hash only, per app and pattern, for Family Game Night's public Firebase client key (Neil approved). Everything else still blocks.
- 2026-11-20: The home page is the README table (logo, one-liner, platform, latest, date, download); each app has a 128 px `logo.png`.
- 2026-11-21: `tools/check` is the project gate: it validates, then runs `tools/test` (skipped when `APP_RELEASES_IN_TEST` is set).
- 2026-11-21: Migrated to project baseline 0.64.0.
- 2026-11-28: Logos are refreshed from each app's source icon when it changes (`tools/logo`); wording says Claude Control, not "the board".
- 2026-11-28: CC Companion was merged into the main Android app (Neil): one app, id `claude-control-android`, "Claude Control for Android". `cc-companion` stays as a mirrored legacy feed (`mirror`/`superseded_by`) so installed copies can still update; it is not listed. Home table cut to three columns (logo 112 px, app, latest).
- 2026-12-02: Updated to project baseline 0.65.0.
- 2026-12-17: Family Game Night renamed Neil's Nonsense (display name only; id, tag prefix, asset_name unchanged). Existing release titles retitled with gh release edit --title; tags and assets untouched.
- 2026-12-23: Repo brought in line with the other public repos (MIT for repo files only, community files, .github, banner, settings). Branch protection not enabled: tools/publish pushes to main.
- 2026-12-24: one table for apps and public projects. Apps come from apps/<id>/, other public projects from docs/projects.json (checked by tools/check); both may carry `links`. Replaces the separate "Our public projects" section.
- 2026-12-26: Updated to project baseline 0.66.6.
- 2026-12-27: Workflow actions pinned to a full commit SHA with the version in a comment (house style, `public-repo` skill); Dependabot keeps them current.
- 2026-12-27: Branch protection IS on for `main` (seen 27 Dec: required check `check`, no pull request needed, admins not enforced), which replaces the 23 Dec "not enabled" line. `tools/publish` still pushes straight to `main` because the owner pushes as admin; do not turn on "enforce for admins" or required pull requests without changing how publishing works.
- 2026-12-27: House-style exceptions for this repo (`public-repo check` warns on them; Neil agreed to record them): no `## Quick start` section (it is a download page; "Install and update" is the shortest path), no `VERSION` file (the repo ships nothing of its own; each app's version is in its `latest.json`), no root `CHANGELOG.md` (each app keeps `apps/<id>/CHANGELOG.json`).
- 2026-12-27: Sponsor link added to the README nav row (Neil's ask). Neil then said "README looks fine": read by Claude as leaving the README as it is, so the `public-repo check` warnings on its length (151 lines against about 130) and the missing real screenshot are not acted on. Reopen only if he asks.
