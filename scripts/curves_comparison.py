"""Produce a before-and-after specimen without replacing any family binaries."""

import copy
import subprocess
from pathlib import Path

from fontTools.ttLib import TTFont

from comparison import outline

ROOT = Path(__file__).resolve().parents[1]
PROOFS = ROOT / "build/proofs"


def build_draft(source, style):
    draft = PROOFS / f"curves-{style}.ttf"
    outlines = PROOFS / f"curves-{style}-outline.ttf"
    subprocess.run(["fontforge", "-script", str(ROOT / "scripts/prototype_curves.py"),
                    str(source), str(outlines)], check=True)
    with TTFont(source) as font, TTFont(outlines) as edited:
        for char in "vxe":
            key = ord(char)
            name = font.getBestCmap()[key]
            glyph = copy.deepcopy(edited["glyf"][edited.getBestCmap()[key]])
            glyph.removeHinting()
            font["glyf"][name] = glyph
            glyph.recalcBounds(font["glyf"])
            font["hmtx"].metrics[name] = (font["hmtx"].metrics[name][0], glyph.xMin)
        font.save(draft)
    return draft


def main():
    PROOFS.mkdir(parents=True, exist_ok=True)
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="590">',
        '<rect width="1120" height="590" fill="#f6f2e8"/>',
        '<g fill="#18372e" font-family="sans-serif">',
        '<text x="42" y="54" font-size="31" font-weight="bold">Mangrovex · prueba de v, x y e</text>',
        '<text x="46" y="105" font-size="18">Antes</text>',
        '<text x="588" y="105" font-size="18">Después</text>',
        '<path d="M560 86V555" stroke="#c8d0c2"/>',
    ]
    for index, (style, weight) in enumerate((("Regular", 400), ("Bold", 700))):
        source = ROOT / f"build/fonts/ttf/Mangrovex-{style}.ttf"
        draft = build_draft(source, style)
        top = 129 + index * 216
        svg.append(f'<rect x="31" y="{top}" width="1058" height="198" fill="#e9eee6"/>')
        for x, font in ((46, source), (588, draft)):
            svg.append(f'<text x="{x}" y="{top + 30}" font-size="16">{style} {weight}</text>')
            svg.append(f'<g transform="translate({x} {top + 102})">{outline(font, "mangrovex", 64)}</g>')
            svg.append(f'<g transform="translate({x} {top + 166})">{outline(font, "v x e", 72)}</g>')
    svg.append("</g></svg>")
    (PROOFS / "mangrovex-curvas.svg").write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
