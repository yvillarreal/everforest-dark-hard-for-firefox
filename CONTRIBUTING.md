# Contributing

Thank you for helping improve Everforest Dark Hard for Firefox.

## Pull requests

1. Fork the repository and create a focused branch.
2. Keep changes limited to the Firefox theme and its documentation.
3. Explain the visual, usability, or accessibility rationale.
4. Include screenshots for interface changes when possible.
5. Run `python3 scripts/validate_theme.py` and `npx --yes web-ext@10.6.0 lint --source-dir . --ignore-files 'scripts/**' 'docs/**' 'dist/**'`, then report both results.
6. Open a pull request with a concise summary and testing notes.

The theme must remain static and self-contained. Do not add JavaScript to the
XPI, unnecessary permissions, remote resources, analytics, or unlicensed
artwork. Documentation screenshots belong in `docs/screenshots/` and are not
packaged.

For Spanish documentation, see [CONTRIBUTING.es.md](CONTRIBUTING.es.md).
