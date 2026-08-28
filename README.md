# Everforest Dark Hard for Firefox

English | [Español](README.es.md)

A clean, static Firefox theme inspired by the Everforest Dark Hard palette.
It brings deep green-gray surfaces, warm text, and natural accents to the
browser interface.

## Features

- Active and inactive tabs with a clear selection line.
- Navigation toolbar, address field, focus, and selection states.
- Buttons, icons, separators, loading, and attention states.
- Pop-up menus and highlighted menu items.
- Sidebar and new-tab surfaces.
- Dark color scheme for the Firefox interface and compatible internal pages.
- No JavaScript, permissions, external connections, or data collection.

## Palette

| Role | Color |
| --- | --- |
| Deep background | `#1E2326` |
| Main background | `#272E33` |
| Surface | `#2E383C` |
| Elevated surface | `#374145` |
| Selected control surface | `#5D6A61` |
| Primary text | `#D3C6AA` |
| Muted text | `#859289` |
| Green accent | `#A7C080` |
| Aqua accent/icons | `#83C092` |
| Yellow/attention | `#DBBC7F` |
| Red/error accent | `#E67E80` |

## Local testing

1. Open `about:debugging` in Firefox.
2. Select **This Firefox**.
3. Click **Load Temporary Add-on**.
4. Select `manifest.json` from this repository.
5. Open `about:addons`, choose **Themes**, and activate the theme.

The temporary installation is removed when Firefox closes.

## Releases

Releases are prepared after a version update has been merged into `main`:

1. Update the `version` field in `manifest.json` using `MAJOR.MINOR.PATCH`.
2. Open **Actions → Release Firefox theme → Run workflow**.
3. Enter the same version without the `v` prefix, for example `1.1.0`.
4. Mark **pre-release** only when the version is not ready for general use.

The workflow validates the source, runs `web-ext lint`, builds a clean `.xpi`,
creates the matching `v<version>` tag, uploads the package and checksum, and
generates release notes from merged pull requests. It is intentionally manual
so ordinary commits do not create unnecessary releases.

## Contributing

Issues and pull requests are welcome. For a focused change, please include:

- a short explanation of the visual or accessibility improvement;
- screenshots when the change affects the browser interface;
- confirmation that the theme remains static and self-contained;
- the result of `npx web-ext lint --source-dir .`.

Please do not add scripts, broad permissions, remote resources, analytics, or
third-party artwork without documenting the reason and its license.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow.

## Development

The theme contains no executable code. Validate the source with:

```bash
npx web-ext lint --source-dir .
```

The distributable package is available in `dist/`.

## License and attribution

The theme files are distributed under the MIT License. The palette attribution
is documented in [NOTICE.md](NOTICE.md), and the complete license is available
in [LICENSE](LICENSE).

The theme controls Firefox UI colors only. External favicons, such as a GitHub
favicon, keep their original artwork; selected-tab and control surfaces are
chosen to preserve contrast with dark icons.
