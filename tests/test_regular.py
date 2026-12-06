from pathlib import Path
import runpy

import pytest
from fontTools.ttLib import TTFont
from optical_spacing import measure_word
from logo_symbols import SYMBOLS
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path(__file__).resolve().parents[1]
TTF = ROOT / "build/fonts/ttf/Mangrovex-Regular.ttf"
STYLES = runpy.run_path(str(ROOT / "scripts/build.py"))["STYLES"]


@pytest.fixture(scope="module")
def font():
    if not TTF.exists():
        pytest.skip("Construya Regular con: python scripts/build.py build-regular")
    return TTFont(TTF)


@pytest.mark.parametrize("style", STYLES)
def test_comp_011_fonts_and_approved_outlines(style):
    with TTFont(TTF.with_name(f"Mangrovex-{style}.ttf")) as derived, TTFont(
        ROOT / f"sources/MontserratAlternates-{style}.ttf"
    ) as original:
        cmap = derived.getBestCmap()
        assert "e_x.liga" not in derived.getGlyphOrder()
        for char in "evx":
            name = cmap[ord(char)]
            assert name == original.getBestCmap()[ord(char)]
            assert derived["glyf"][name].getCoordinates(derived["glyf"]) == original[
                "glyf"
            ][name].getCoordinates(original["glyf"])
        assert derived["glyf"][cmap[ord("N")]].yMax > derived["glyf"][cmap[ord("n")]].yMax
        # COMP-012: the single-storey bowls each have one enclosed counter.
        a, r, g = (derived["glyf"][cmap[ord(char)]] for char in "arg")
        assert (a.numberOfContours, r.numberOfContours, g.numberOfContours) == (2, 1, 2)
        assert -195 <= g.yMin <= -180 < a.yMin
        assert len({derived["hmtx"].metrics[cmap[ord(char)]][0] for char in "oag"}) == 1
        assert derived["OS/2"].usWeightClass == original["OS/2"].usWeightClass
        for extension in ("ttf", "otf", "woff2"):
            path = ROOT / f"build/fonts/{extension}/Mangrovex-{style}.{extension}"
            with TTFont(path) as output:
                assert output["name"].getDebugName(6) == f"Mangrovex-{style}"
                assert output["OS/2"].usWeightClass == original["OS/2"].usWeightClass


def test_comp_006_regular_formats_exist(font):
    """COMP-006: Regular existe en TTF, OTF y WOFF2."""
    assert TTF.exists()
    assert (ROOT / "build/fonts/otf/Mangrovex-Regular.otf").exists()
    assert (ROOT / "build/fonts/woff2/Mangrovex-Regular.woff2").exists()


def test_comp_008_metadata(font):
    """COMP-008: nombre, versión y autor derivado constan en metadatos."""
    names = {record.toUnicode() for record in font["name"].names}
    assert "Mangrovex" in names
    assert "Version 0.1.0" in names
    assert any("Manuel Vega Ulloa" in value for value in names)


def test_comp_009_family_gate():
    """COMP-009: sin registro, la construcción de familia se bloquea."""
    from unittest.mock import patch

    main = runpy.run_path(str(ROOT / "scripts/build.py"))["main"]
    with patch("sys.argv", ["build.py", "build-family"]), patch.object(Path, "exists", return_value=False):
        with pytest.raises(SystemExit, match="COMP-009"):
            main()


@pytest.mark.parametrize("style", STYLES)
def test_comp_016_word_spacing(style):
    gaps = measure_word(TTF.with_name(f"Mangrovex-{style}.ttf"))
    assert all(minimum >= 46 and visible >= 78 for minimum, visible in gaps.values())


@pytest.mark.parametrize("style", STYLES)
def test_comp_019_logos_in_all_formats(style, font):
    for extension in ("ttf", "otf", "woff2"):
        path = ROOT / f"build/fonts/{extension}/Mangrovex-{style}.{extension}"
        with TTFont(path) as variant:
            glyphs = variant.getGlyphSet()
            for codepoint, (name, _) in SYMBOLS.items():
                assert variant.getBestCmap()[codepoint] == name
                pen = BoundsPen(glyphs)
                glyphs[name].draw(pen)
                left, bottom, right, top = pen.bounds
                height = 805 if codepoint == 0xE000 else 700
                assert 58 <= left <= 62
                assert abs((top + bottom) / 2 - 350) <= 2
                assert abs(top - bottom - height) <= 2
                assert right > left
                assert variant["hmtx"].metrics[name][0] == font["hmtx"].metrics[name][0]
                if "glyf" in variant:
                    assert variant["glyf"][name].getCoordinates(variant["glyf"]) == font[
                        "glyf"
                    ][name].getCoordinates(font["glyf"])
