#!/usr/bin/env python3
"""Validate the static Firefox theme without third-party dependencies."""

from __future__ import annotations

import json
import argparse
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "manifest.json"
EXPECTED_ID = "everforest-dark-hard@yamil.villarreal"
HEX_COLOR = "#"
REQUIRED_ICON_SIZES = {16, 32, 64}
REQUIRED_SCREENSHOTS = {
    "firefox-theme-overview.png",
    "firefox-theme-dark-favicon.png",
}
FORBIDDEN_MANIFEST_KEYS = {
    "background",
    "content_scripts",
    "host_permissions",
    "optional_permissions",
    "permissions",
    "theme_experiment",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def load_manifest() -> dict:
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        fail(f"manifest.json is not valid JSON: {error}")
    if not isinstance(manifest, dict):
        fail("manifest.json must contain an object")
    return manifest


def parse_hex(value: object, name: str) -> tuple[int, int, int]:
    if not isinstance(value, str) or len(value) != 7 or not value.startswith(HEX_COLOR):
        fail(f"theme color {name} must be a six-digit hexadecimal color")
    try:
        return tuple(int(value[index : index + 2], 16) for index in (1, 3, 5))
    except ValueError:
        fail(f"theme color {name} contains invalid hexadecimal digits")


def luminance(value: tuple[int, int, int]) -> float:
    channels = []
    for channel in value:
        normalized = channel / 255
        channels.append(
            normalized / 12.92
            if normalized <= 0.04045
            else ((normalized + 0.055) / 1.055) ** 2.4
        )
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(first: tuple[int, int, int], second: tuple[int, int, int]) -> float:
    bright, dark = sorted((luminance(first), luminance(second)), reverse=True)
    return (bright + 0.05) / (dark + 0.05)


def check_contrast(colors: dict[str, tuple[int, int, int]]) -> None:
    text_pairs = [
        ("tab_text", "tab_selected"),
        ("tab_background_text", "frame"),
        ("toolbar_text", "toolbar"),
        ("bookmark_text", "toolbar"),
        ("toolbar_field_text", "toolbar_field"),
        ("toolbar_field_text_focus", "toolbar_field_focus"),
        ("toolbar_field_highlight_text", "toolbar_field_highlight"),
        ("sidebar_text", "sidebar"),
        ("sidebar_highlight_text", "sidebar_highlight"),
        ("popup_text", "popup"),
        ("popup_highlight_text", "popup_highlight"),
        ("ntp_text", "ntp_background"),
    ]
    ui_pairs = [
        ("icons", "frame"),
        ("icons", "button_background_hover"),
        ("icons", "button_background_active"),
        ("icons_attention", "frame"),
        ("tab_line", "tab_selected"),
        ("black favicon", "tab_selected"),
    ]
    required_colors = {
        color_name
        for pair in text_pairs + ui_pairs
        for color_name in pair
        if color_name != "black favicon"
    }
    missing = sorted(required_colors.difference(colors))
    if missing:
        fail(f"manifest is missing required theme colors: {', '.join(missing)}")
    for foreground, background in text_pairs:
        ratio = contrast(colors[foreground], colors[background])
        if ratio < 4.5:
            fail(f"text contrast {foreground}/{background} is only {ratio:.2f}:1")
        print(f"PASS: text contrast {foreground}/{background} = {ratio:.2f}:1")
    for foreground, background in ui_pairs:
        first = (0, 0, 0) if foreground == "black favicon" else colors[foreground]
        ratio = contrast(first, colors[background])
        if ratio < 3:
            fail(f"UI contrast {foreground}/{background} is only {ratio:.2f}:1")
        print(f"PASS: UI contrast {foreground}/{background} = {ratio:.2f}:1")


def png_info(path: Path) -> tuple[int, int, int, int, set[str]]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail(f"{path.relative_to(ROOT)} is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail(f"{path.relative_to(ROOT)} has no valid PNG header")
    width, height, depth, color_type = struct.unpack(">IIBB", data[16:26])
    chunks: set[str] = set()
    offset = 8
    while offset + 12 <= len(data):
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8].decode("ascii", errors="replace")
        chunks.add(chunk_type)
        offset += 12 + length
        if chunk_type == "IEND":
            break
    return width, height, depth, color_type, chunks


def check_assets(manifest: dict) -> None:
    icon_map = manifest.get("icons")
    if not isinstance(icon_map, dict):
        fail("manifest icons must be an object")
    declared_sizes = {int(size) for size in icon_map}
    if declared_sizes != REQUIRED_ICON_SIZES:
        fail(f"manifest icons must declare exactly {sorted(REQUIRED_ICON_SIZES)}")
    for size, relative_path in sorted(icon_map.items(), key=lambda item: int(item[0])):
        path = ROOT / relative_path
        if not path.is_file():
            fail(f"missing icon: {relative_path}")
        width, height, depth, color_type, chunks = png_info(path)
        expected_size = int(size)
        if (width, height) != (expected_size, expected_size):
            fail(f"{relative_path} must be {expected_size}x{expected_size}, got {width}x{height}")
        if (depth, color_type) != (8, 6):
            fail(f"{relative_path} must use 8-bit RGBA PNG, got depth={depth}, color_type={color_type}")
        if chunks.intersection({"iCCP", "tEXt", "zTXt", "iTXt", "eXIf", "tIME"}):
            fail(f"{relative_path} contains unnecessary metadata chunks")
        if path.stat().st_size > 20_000:
            fail(f"{relative_path} is unexpectedly large ({path.stat().st_size} bytes)")
        print(f"PASS: icon {relative_path} ({width}x{height}, {path.stat().st_size} bytes)")


def check_screenshots() -> None:
    screenshot_dir = ROOT / "docs" / "screenshots"
    found = {path.name for path in screenshot_dir.glob("*.png")}
    if found != REQUIRED_SCREENSHOTS:
        fail(
            "documentation screenshots must be exactly: "
            + ", ".join(sorted(REQUIRED_SCREENSHOTS))
        )
    for name in sorted(REQUIRED_SCREENSHOTS):
        path = screenshot_dir / name
        width, height, depth, color_type, chunks = png_info(path)
        if width > 1280 or height > 800:
            fail(f"{name} must not exceed 1280x800, got {width}x{height}")
        if depth != 8 or color_type not in {2, 6}:
            fail(f"{name} must use an 8-bit RGB or RGBA PNG")
        if chunks.intersection({"iCCP", "tEXt", "zTXt", "iTXt", "eXIf", "tIME"}):
            fail(f"{name} contains unnecessary metadata chunks")
        if path.stat().st_size > 500_000:
            fail(f"{name} is unexpectedly large ({path.stat().st_size} bytes)")
        print(f"PASS: screenshot {name} ({width}x{height}, {path.stat().st_size} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", help="require a specific manifest version")
    args = parser.parse_args()
    manifest = load_manifest()
    if manifest.get("manifest_version") != 2:
        fail("the theme must remain Manifest V2")
    if args.version and manifest.get("version") != args.version:
        fail(f"expected version {args.version}, got {manifest.get('version')!r}")
    gecko = manifest.get("browser_specific_settings", {}).get("gecko", {})
    if gecko.get("id") != EXPECTED_ID:
        fail(f"expected stable ID {EXPECTED_ID}, got {gecko.get('id')!r}")
    forbidden = sorted(FORBIDDEN_MANIFEST_KEYS.intersection(manifest))
    if forbidden:
        fail(f"forbidden executable or permission keys present: {', '.join(forbidden)}")
    serialized_manifest = json.dumps(manifest, ensure_ascii=False)
    if any(scheme in serialized_manifest for scheme in ("http://", "https://")):
        fail("manifest must not contain external URLs")
    colors = manifest.get("theme", {}).get("colors")
    if not isinstance(colors, dict):
        fail("theme.colors must be an object")
    parsed_colors = {name: parse_hex(value, name) for name, value in colors.items()}
    check_contrast(parsed_colors)
    check_assets(manifest)
    check_screenshots()
    print("PASS: manifest, palette, contrast, assets, and screenshots are valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
