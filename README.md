# Everforest Dark Hard for Firefox

English | [Español](README.es.md)

A polished, static Firefox theme inspired by the Everforest Dark Hard palette.
It brings deep green-gray surfaces, warm text, and restrained natural accents
to the browser interface without modifying web pages or running code.

## Visual preview

![Everforest Dark Hard overview](docs/screenshots/firefox-theme-overview.png)

The theme uses a light Everforest green for the active tab so dark external
favicons remain easy to identify while the rest of the browser stays calm and
dark.

![Active tab and dark favicon](docs/screenshots/firefox-theme-dark-favicon.png)

The screenshots are real Firefox captures created with a clean test profile.
They contain no personal browsing data and are documentation assets only; they
are not included in the distributable XPI.

## Features

- Active and inactive tabs with a high-contrast selected state.
- Navigation toolbar, address field, focus, and text-selection states.
- Buttons, icons, separators, loading, and attention states.
- Pop-up menus and highlighted menu items.
- Sidebar and new-tab surfaces.
- Dark color scheme for the Firefox interface and compatible internal pages.
- No JavaScript, permissions, external connections, or data collection.

## Palette

| Role | Color |
| --- | --- |
| Deep background | `#1E2326` |
| Inactive window | `#272E33` |
| Main background | `#272E33` |
| Surface | `#2E383C` |
| Elevated surface | `#374145` |
| Hover control | `#56635B` |
| Pressed control | `#3C4841` |
| Active tab | `#A7C080` |
| Active-tab text and indicator | `#1E2326` |
| Primary text | `#D3C6AA` |
| Muted text | `#859289` |
| Aqua accent/loading | `#83C092` |
| Yellow/attention | `#DBBC7F` |
| Red/error accent | `#E67E80` |

## Local testing

1. Open `about:debugging` in Firefox.
2. Select **This Firefox**.
3. Click **Load Temporary Add-on**.
4. Select `manifest.json` from this repository.
5. Open `about:addons`, choose **Themes**, and activate the theme.

The temporary installation is removed when Firefox closes.

## Validation and development

The theme contains no executable code. Run the complete local validation with:

```bash
python3 scripts/validate_theme.py
npx --yes web-ext@10.6.0 lint --source-dir . --ignore-files 'scripts/**' 'docs/**' 'dist/**'
bash scripts/package_theme.sh /tmp/everforest-dark-hard-for-firefox.xpi
```

The validator checks the manifest, color contrast, icon dimensions, PNG
metadata, documentation screenshots, and the absence of external URLs or
executable permissions. The packaging script creates a minimal XPI with
`manifest.json` at its root.

## Releases

Releases are prepared after a version update has been merged into `main`:

1. Update the `version` field in `manifest.json` using `MAJOR.MINOR.PATCH`.
2. Open **Actions → Release Firefox theme → Run workflow**.
3. Enter the same version without the `v` prefix, for example `1.0.2`.
4. Mark **pre-release** only when the version is not ready for general use.

The workflow validates the source, runs the same checks as CI, builds a clean
XPI, creates the matching `v<version>` tag, uploads the package and checksum,
and generates release notes from merged pull requests. It is intentionally
manual so ordinary commits do not create unnecessary releases.

## Contributing

Issues and pull requests are welcome. For a focused change, please include:

- a short explanation of the visual, usability, or accessibility rationale;
- screenshots when the change affects the browser interface;
- confirmation that the theme remains static and self-contained;
- the results of `python3 scripts/validate_theme.py` and the complete `web-ext lint` command above.

Please do not add scripts to the XPI, broad permissions, remote resources,
analytics, or third-party artwork without documenting the reason and its
license.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow.

## License and attribution

The theme files are distributed under the MIT License. The palette attribution
is documented in [NOTICE.md](NOTICE.md), and the complete license is available
in [LICENSE](LICENSE).

The theme controls Firefox UI colors only. External favicons, such as a GitHub
favicon, keep their original artwork; the selected-tab surface is designed to
preserve contrast with dark icons.
