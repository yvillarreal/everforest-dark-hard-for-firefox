#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"
manifest_version="$(python3 -c 'import json, pathlib; print(json.loads(pathlib.Path("manifest.json").read_text())["version"])' 2>/dev/null || true)"
if [[ -z "$manifest_version" ]]; then
  echo "ERROR: could not read version from manifest.json." >&2
  exit 1
fi
output_path="${1:-$repo_root/dist/everforest-dark-hard-for-firefox-${manifest_version}.xpi}"
output_dir="$(dirname "$output_path")"
mkdir -p "$output_dir"
rm -f "$output_path"

zip -q -r "$output_path" \
  manifest.json \
  icons/everforest-dark-hard-16.png \
  icons/everforest-dark-hard-32.png \
  icons/everforest-dark-hard-64.png \
  LICENSE \
  NOTICE.md

mapfile -t package_files < <(unzip -Z1 "$output_path")
expected_files=(
  manifest.json
  icons/everforest-dark-hard-16.png
  icons/everforest-dark-hard-32.png
  icons/everforest-dark-hard-64.png
  LICENSE
  NOTICE.md
)
if [[ "${package_files[*]}" != "${expected_files[*]}" ]]; then
  echo "ERROR: XPI contains an unexpected file list or order." >&2
  printf '%s\n' "${package_files[@]}" >&2
  exit 1
fi
if unzip -Z1 "$output_path" | grep -Eq '(^|/)[^/]+\.(js|mjs)$'; then
  echo "ERROR: XPI must not contain executable JavaScript." >&2
  exit 1
fi
unzip -t "$output_path" >/dev/null
package_size="$(stat -c '%s' "$output_path")"
if (( package_size > 25000 )); then
  echo "ERROR: XPI is unexpectedly large (${package_size} bytes)." >&2
  exit 1
fi
echo "PASS: packaged $output_path (${package_size} bytes)"
