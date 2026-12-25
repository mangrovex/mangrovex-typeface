#!/usr/bin/env bash
set -euo pipefail

archive=${1:?Indica el ZIP oficial de Mangrovex v0.1.0}
site=${2:?Indica el directorio de salida}
expected_sha=57fc57a8f7d595c9f60df16b48fbe3b1b2daefd81d38b6fae494ab9f6a6f0e5c
printf '%s  %s\n' "$expected_sha" "$archive" | shasum -a 256 -c -

mkdir -p "$site/fonts"
unzip -joq "$archive" 'build/fonts/woff2/Mangrovex-*.woff2' -d "$site/fonts"
font_count=$(find "$site/fonts" -maxdepth 1 -type f -name '*.woff2' | wc -l)
test "$font_count" -eq 18

sed 's|\.\./build/fonts/woff2/|./fonts/|g' specimen/index.html > "$site/index.html"
sed 's|\.\./build/fonts/woff2/|./fonts/|g' specimen/mangrovex.css > "$site/mangrovex.css"
for font in "$site"/fonts/*.woff2; do
  grep -Fq "./fonts/$(basename "$font")" "$site/mangrovex.css"
done
cp OFL.txt "$site/OFL.txt"
