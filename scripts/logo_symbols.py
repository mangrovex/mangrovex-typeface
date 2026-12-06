"""Compile the two traced marks as upright private-use glyphs."""

from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import SVGPath

SYMBOLS = {
    0xE000: ("uniE000", "tree.svg"),
    0xE001: ("uniE001", "manexware.svg"),
}
TREE_HEIGHT_FACTOR = 1.15


def add_symbols(font, directory):
    order = font.getGlyphOrder().copy()
    cap_height = round(font["head"].unitsPerEm * 0.7)
    margin = round(font["head"].unitsPerEm * 0.06)
    unicode_tables = [table for table in font["cmap"].tables if table.isUnicode() and hasattr(table, "cmap")]
    for codepoint, (name, filename) in SYMBOLS.items():
        if name in order or any(codepoint in table.cmap for table in unicode_tables):
            raise ValueError(f"Symbol slot already occupied: U+{codepoint:04X}")
        svg = SVGPath(directory / filename)
        bounds = BoundsPen(None)
        svg.draw(bounds)
        left, top, right, bottom = bounds.bounds
        height = round(cap_height * TREE_HEIGHT_FACTOR) if codepoint == 0xE000 else cap_height
        baseline = (cap_height - height) / 2
        scale = height / (bottom - top)
        matrix = Transform(scale, 0, 0, -scale, margin - left * scale, bottom * scale + baseline)
        pen = TTGlyphPen(None)
        svg.draw(TransformPen(Cu2QuPen(pen, 0.6), matrix))
        glyph = pen.glyph()
        glyph.recalcBounds(font["glyf"])
        font["glyf"][name] = glyph
        font["hmtx"].metrics[name] = (round((right - left) * scale) + 2 * margin, glyph.xMin)
        for table in unicode_tables:
            table.cmap[codepoint] = name
        order.append(name)
    font.setGlyphOrder(order)
