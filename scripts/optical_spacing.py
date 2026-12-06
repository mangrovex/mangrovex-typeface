"""Balance the visible spacing of the eight pairs in mangrovex."""

import freetype
import uharfbuzz as hb

WORD = "mangrovex"
PAIRS = tuple(zip(WORD, WORD[1:]))


def row_edges(face, glyph_id):
    face.load_glyph(glyph_id, freetype.FT_LOAD_RENDER | freetype.FT_LOAD_NO_HINTING)
    slot = face.glyph
    bitmap = slot.bitmap
    pixels = bitmap.buffer
    edges = {}
    for row in range(bitmap.rows):
        start = row * bitmap.pitch
        ink = [x for x in range(bitmap.width) if pixels[start + x] >= 128]
        if ink:
            edges[slot.bitmap_top - row] = (slot.bitmap_left + ink[0], slot.bitmap_left + ink[-1])
    return edges


def measure_word(path):
    font = hb.Font(hb.Face(path.read_bytes()))
    buf = hb.Buffer()
    buf.add_str(WORD)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    face = freetype.Face(str(path))
    face.set_pixel_sizes(0, font.face.upem)
    edges = [row_edges(face, info.codepoint) for info in buf.glyph_infos]
    result = {}
    for index, pair in enumerate(PAIRS):
        left, right = edges[index:index + 2]
        first, second = buf.glyph_positions[index:index + 2]
        advance = first.x_advance - first.x_offset + second.x_offset
        gaps = sorted(advance + right[y][0] - left[y][1] for y in left.keys() & right.keys())
        result["".join(pair)] = (gaps[0], gaps[len(gaps) // 10])
    return result


def adjustments(path, approved):
    # Lower quantiles compare the part of the gap the eye reads as the opening.
    # The minimum-gap guard prevents a close tip from touching its neighbor.
    return {
        pair: max(80 - visible, 48 - minimum, approved.get(pair, -1000))
        for pair, (minimum, visible) in measure_word(path).items()
    }
