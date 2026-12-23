# Contributing

Thank you for helping. This is a small project, and small, well-tested changes are welcome most. You do not need to ask
before fixing a typo or improving the docs; for something larger, or anything that changes the `latest.json` format, a
tag or an asset name that installed apps read, open an idea issue or a thread in [Discussions](https://github.com/neil-bh/app-releases/discussions) first.
Please read the [Code of Conduct](CODE_OF_CONDUCT.md). Questions go to [SUPPORT.md](SUPPORT.md).

## What can and cannot come in

- **Welcome:** fixes and clearer wording in `docs/` and the page text, and fixes or tests for `tools/`.
- **Not by pull request:** builds, `latest.json`, tags and the table in the README. `tools/publish` writes those, and only
  the owner publishes (see [docs/RELEASES.md](docs/RELEASES.md)). Never hand-edit them, and never commit a binary.

## Before a pull request

```bash
tools/check      # validates every apps/<id>/ and the README table, then runs tools/test (about 8 s)
```

`tools/check` needs only Python 3 (standard library) and works offline. `tools/check --fix-index` rewrites the README table
when it is stale.

## Pull requests

- One logical change per pull request, with a test in `tools/test` for a change in behaviour. The pull request template has
  the checklist.
- Tests must not depend on what is published today: `tools/test` builds its own fixture from the changelogs.
- Commit messages say what and why, in the present tense. LF line endings (`.editorconfig` sets these).

## Licence of contributions

By contributing you agree that your contribution is licensed under the [MIT licence](LICENSE) of this repository. You keep
your copyright. The apps themselves are not part of this repository's licence.

## Guidelines

- Never commit keys, tokens or other secrets, personal data, or a real host name or address in a test.
- A secret-scan refusal is never bypassed; the only exception is `tools/scan-allow.json`, added only by the owner.
