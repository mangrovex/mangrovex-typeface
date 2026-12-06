#!/usr/bin/env python3
"""Reproducible local build entry point for Mangrovex."""

from __future__ import annotations

import argparse
import copy
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.otlLib.builder import buildLookup, buildPairPosGlyphs, buildStatTable, buildValue
from fontTools.ttLib import TTFont
from optical_spacing import adjustments
from logo_symbols import add_symbols

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"
BUILD = ROOT / "build"
REGULAR_SOURCE = SOURCES / "MontserratAlternates-Regular.ttf"
REGULAR_TTF = BUILD / "fonts" / "ttf" / "Mangrovex-Regular.ttf"
WEIGHTS = ("Thin", "ExtraLight", "Light", "Regular", "Medium", "SemiBold", "Bold", "ExtraBold", "Black")
STYLES = tuple(
    style
    for weight in WEIGHTS
    for style in (weight, "Italic" if weight == "Regular" else f"{weight}Italic")
)
PAIR_SPACING = {
    "BoldItalic": {"ro": 72},
    "ExtraBoldItalic": {"gr": 32, "ro": 35, "ng": 30},
    "BlackItalic": {"gr": 40, "ro": 46},
}


def expected_hashes():
    result = {}
    for line in (SOURCES / "SHA256SUMS").read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        result[name] = digest
    return result


def verify_sources():
    expected = expected_hashes()
    found = sorted(SOURCES.glob("MontserratAlternates-*.ttf"))
    if len(found) != 18:
        raise SystemExit(f"Se esperaban 18 TTF originales; se encontraron {len(found)}")
    for path in found:
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if expected.get(path.name) != actual:
            raise SystemExit(f"Hash no válido: {path.name}")
    print("Entradas verificadas: 18 TTF, hashes correctos")


def set_name(font, name_id, value):
    table = font["name"]
    for record in list(table.names):
        if record.nameID == name_id:
            table.setName(value, name_id, record.platformID, record.platEncID, record.langID)


def add_pair_spacing(font, adjustments):
    """Add pair adjustments alongside the original kerning lookups."""
    cmap = font.getBestCmap()
    table = font["GPOS"].table
    lookups = table.LookupList.Lookup
    index = len(lookups)
    pairs = {
        (cmap[ord(left)], cmap[ord(right)]): (buildValue({"XAdvance": amount}), None)
        for (left, right), amount in adjustments.items()
    }
    lookups.append(buildLookup(buildPairPosGlyphs(pairs, font.getReverseGlyphMap())))
    table.LookupList.LookupCount = len(lookups)
    for record in table.FeatureList.FeatureRecord:
        if record.FeatureTag == "kern":
            record.Feature.LookupListIndex.append(index)
            record.Feature.LookupCount = len(record.Feature.LookupListIndex)


def finalize_ttf(path, source_path, style):
    edited = TTFont(path)
    font = TTFont(source_path)
    for character in "mwMWnNuarg":
        codepoint = ord(character)
        name = font.getBestCmap()[codepoint]
        edited_name = edited.getBestCmap()[codepoint]
        glyph = copy.deepcopy(edited["glyf"][edited_name])
        glyph.removeHinting()
        font["glyf"][name] = glyph
        font["hmtx"].metrics[name] = edited["hmtx"].metrics[edited_name]
    edited.close()
    add_symbols(font, SOURCES / "symbols")
    italic = style.endswith("Italic")
    weight = style.removesuffix("Italic") or "Regular"
    linked = weight in ("Regular", "Bold")
    family = "Mangrovex" if linked else f"Mangrovex {weight}"
    subfamily = ("Bold" if weight == "Bold" else "") if linked else ""
    subfamily = " ".join(filter(None, (subfamily, "Italic" if italic else ""))) or "Regular"
    set_name(font, 1, family)
    set_name(font, 2, subfamily)
    set_name(font, 4, f"Mangrovex {style}")
    set_name(font, 5, "Version 0.1.0")
    set_name(font, 6, f"Mangrovex-{style}")
    names = font["name"]
    for name_id, value in ((16, "Mangrovex"), (17, style), (3, f"Mangrovex-{style};0.1.0")):
        set_name(font, name_id, value)
        names.setName(value, name_id, 3, 1, 0x409)
    ital_value = dict(name="Italic", value=1) if italic else dict(
        name="Roman", value=0, linkedValue=1, flags=2
    )
    buildStatTable(font, [
        dict(tag="wght", name="Weight", values=[
            dict(name=weight, value=font["OS/2"].usWeightClass, flags=2 if weight == "Regular" else 0)
        ]),
        dict(tag="ital", name="Italic", values=[ital_value]),
    ])
    set_name(
        font,
        9,
        "Original Montserrat Project Authors; Mangrovex derivative design: Manuel Vega Ulloa",
    )
    font["name"].names = [record for record in font["name"].names if record.platformID != 1]
    font["head"].fontRevision = 0.1
    # Shared Windows metrics cover the family-wide outline extents.
    font["OS/2"].usWinAscent = 1110
    font["OS/2"].usWinDescent = 513
    cmap = font.getBestCmap()
    widths = font["hmtx"].metrics
    space, nbsp = cmap[0x20], cmap[0xA0]
    widths[nbsp] = (widths[space][0], widths[nbsp][1])
    widths = [width for width, _ in font["hmtx"].metrics.values() if width]
    font["OS/2"].xAvgCharWidth = round(sum(widths) / len(widths))
    if "DSIG" in font:
        del font["DSIG"]

    # A visible .notdef is required by the OpenType recommendations.
    pen = TTGlyphPen(None)
    pen.moveTo((80, 0)); pen.lineTo((520, 0)); pen.lineTo((520, 700)); pen.lineTo((80, 700)); pen.closePath()
    pen.moveTo((160, 100)); pen.lineTo((160, 600)); pen.lineTo((440, 600)); pen.lineTo((440, 100)); pen.closePath()
    font["glyf"][".notdef"] = pen.glyph()
    font["hmtx"].metrics[".notdef"] = (600, 80)
    font.save(path, reorderTables=False)
    add_pair_spacing(font, adjustments(path, PAIR_SPACING.get(style, {})))
    font.save(path, reorderTables=False)


def build_style(style):
    verify_sources()
    fontforge = shutil.which("fontforge")
    if not fontforge:
        raise SystemExit("FontForge no está disponible en PATH")
    stem = f"Mangrovex-{style}"
    ttf = REGULAR_TTF.with_name(f"{stem}.ttf")
    source = REGULAR_SOURCE.with_name(f"MontserratAlternates-{style}.ttf")
    ttf.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [fontforge, "-script", str(ROOT / "scripts/fontforge_regular.py"), str(source), str(ttf)],
        check=True,
    )
    finalize_ttf(ttf, source, style)

    otf = BUILD / "fonts" / "otf" / f"{stem}.otf"
    otf.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([fontforge, "-lang=ff", "-c", f'Open("{ttf}"); Generate("{otf}")'], check=True)

    woff2 = BUILD / "fonts" / "woff2" / f"{stem}.woff2"
    woff2.parent.mkdir(parents=True, exist_ok=True)
    webfont = TTFont(ttf)
    webfont.flavor = "woff2"
    webfont.save(woff2)
    print(f"{style}: TTF, OTF y WOFF2")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("verify-sources", "build-regular", "build-bold", "build-family"))
    args = parser.parse_args()
    if args.command == "verify-sources":
        verify_sources()
    elif args.command in ("build-regular", "build-bold"):
        build_style(args.command.removeprefix("build-").capitalize())
    else:
        approval = ROOT / "approvals" / "regular-400-approved.txt"
        if not approval.exists():
            raise SystemExit("COMP-009: Regular 400 aún no tiene aprobación visual humana")
        for style in STYLES:
            build_style(style)


if __name__ == "__main__":
    main()
