"""Render a labeled type specimen from the built TTFs."""

from html import escape

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

from build import BUILD, WEIGHTS


def outline(path, sample, size=43):
    face = hb.Face(path.read_bytes())
    shaper = hb.Font(face)
    buffer = hb.Buffer()
    buffer.add_str(sample)
    buffer.guess_segment_properties()
    hb.shape(shaper, buffer)
    advance = 0
    parts = []
    with TTFont(path) as font:
        glyphs = font.getGlyphSet()
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            pen = SVGPathPen(glyphs)
            glyphs[font.getGlyphName(info.codepoint)].draw(pen)
            parts.append(
                f'<path transform="translate({advance + pos.x_offset} {pos.y_offset})" '
                f'd="{escape(pen.getCommands(), quote=True)}"/>'
            )
            advance += pos.x_advance
    return '<g transform="scale({0} -{0})">'.format(size / face.upem) + "".join(parts) + "</g>"


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--symbols", action="store_true", help="include the two private-use logo glyphs")
    args = parser.parse_args()
    sample = "mangrovex   \uE000  \uE001" if args.symbols else "mangrovex"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1170" height="875" viewBox="0 0 1170 875">',
           '<rect width="1170" height="875" fill="#f6f2e8"/>',
           '<g fill="#18372e" font-family="sans-serif">',
           '<text x="48" y="56" font-size="32" font-weight="bold">Mangrovex · 18 variantes</text>',
           '<text x="250" y="108" font-size="18">Recta</text>',
           '<text x="720" y="108" font-size="18">Cursiva</text>']
    for index, weight in enumerate(WEIGHTS):
        baseline = 171 + index * 80
        if index % 2 == 0:
            svg.append(f'<rect x="32" y="{baseline - 51}" width="1106" height="76" fill="#e9eee6"/>')
        svg.append(f'<text x="48" y="{baseline - 5}" font-size="16">{(index + 1) * 100} · {weight}</text>')
        italic = "Italic" if weight == "Regular" else weight + "Italic"
        for x, style in ((250, weight), (720, italic)):
            path = BUILD / "fonts" / "ttf" / f"Mangrovex-{style}.ttf"
            svg.append(f'<g transform="translate({x} {baseline})">{outline(path, sample)}</g>')
    svg.append("</g></svg>")
    filename = "mangrovex-18-simbolos.svg" if args.symbols else "mangrovex-18.svg"
    dest = BUILD / "proofs" / filename
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    main()
