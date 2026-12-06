#!/usr/bin/env fontforge
"""Build the approved Mangrovex outlines for one static style."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import fontforge
import psMat


def centered_rotation(layer, bbox):
    x0, y0, x1, y1 = bbox
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return layer.transform(
        psMat.compose(
            psMat.translate(-cx, -cy),
            psMat.compose(psMat.rotate(math.pi), psMat.translate(cx, cy)),
        )
    )


def fit_layer(layer, source_bbox, target_bbox):
    sx0, sy0, sx1, sy1 = source_bbox
    tx0, ty0, tx1, ty1 = target_bbox
    scale_x = (tx1 - tx0) / (sx1 - sx0)
    scale_y = (ty1 - ty0) / (sy1 - sy0)
    matrix = psMat.compose(
        psMat.translate(-sx0, -sy0),
        psMat.compose(psMat.scale(scale_x, scale_y), psMat.translate(tx0, ty0)),
    )
    return layer.transform(matrix)




def quadratic_layer(start):
    contour = fontforge.contour()
    contour.is_quadratic = True
    contour.moveTo(*start)
    layer = fontforge.layer()
    layer.is_quadratic = True
    return contour, layer


def arches(glyph, count, thickness):
    left, base, right, top = glyph.boundingBox()
    span = (right - left - thickness) / count
    shoulder = base + (top - base) * 0.59
    c, layer = quadratic_layer((left, base))
    c.lineTo(left, shoulder)
    for index in range(count):
        start = left + index * span
        middle = start + (span + thickness) / 2
        end = start + span + thickness
        c.quadraticTo(start, top, middle, top)
        c.quadraticTo(end, top, end, shoulder)
        if index + 1 < count:
            c.quadraticTo(end, shoulder + 85, end - thickness / 2, shoulder + 118)
            c.quadraticTo(end - thickness, shoulder + 85, end - thickness, shoulder)
    c.lineTo(right, base)
    for index in reversed(range(count)):
        start = left + index * span
        middle = start + (span + thickness) / 2
        end = start + span + thickness
        c.lineTo(end - thickness, base)
        c.lineTo(end - thickness, shoulder)
        c.quadraticTo(end - thickness, top - thickness, middle, top - thickness)
        c.quadraticTo(start + thickness, top - thickness, start + thickness, shoulder)
        c.lineTo(start + thickness, base)
    c.closed = True
    layer += c
    return layer




def round_letter(o, thickness, slant, descends):
    layer = o.foreground
    layer.transform((1, 0, -slant, 1, 0, 0))
    left, bottom, right, top = layer.boundingBox()
    t = thickness
    waist = (bottom + top) / 2
    c, extension = quadratic_layer((right - 1, waist))
    if descends:
        span = right - left
        middle = left + span * 0.54
        hook = min(t, 115)
        depth = -188
        tip_x = left + span * 0.07
        tip_y = depth + 56
        c.lineTo(right - 1, -25)
        c.quadraticTo(right - 1, depth, middle, depth)
        c.quadraticTo(left + span * 0.27, depth, tip_x, tip_y)
        c.lineTo(tip_x + hook * 0.45, tip_y + hook * 0.83)
        c.quadraticTo(left + span * 0.28, depth + hook, middle, depth + hook)
        c.quadraticTo(right - t, depth + hook, right - t, -25)
    else:
        c.lineTo(right - 1, 0)
        c.lineTo(right - t, 0)
    c.lineTo(right - t, waist)
    c.closed = True
    if c.isClockwise() != layer[0].isClockwise():
        c.reverseDirection()
    extension += c
    layer += extension
    layer.removeOverlap()
    layer.transform((1, 0, slant, 1, 0, 0))
    return layer


def shoulder(left, right, top, thickness):
    t = thickness
    rise = top * 0.58
    c, layer = quadratic_layer((left, 0))
    c.lineTo(left, rise)
    c.quadraticTo(left, top, right - t * 0.3, top)
    c.lineTo(right, top)
    c.lineTo(right, top - t)
    c.quadraticTo(left + t, top - t, left + t, rise)
    c.lineTo(left + t, 0)
    c.closed = True
    layer += c
    return layer


def main(source, destination):
    font = fontforge.open(source)
    for character in "mwMWnNuarg":
        glyph = font[ord(character)]
        if glyph.references:
            font.selection.select(ord(character))
            font.unlinkReferences()
    style = Path(source).stem.removeprefix("MontserratAlternates-")
    weight_name = style.removesuffix("Italic") or "Regular"
    thickness = {
        "Thin": 19, "ExtraLight": 32, "Light": 52, "Regular": 76,
        "Medium": 92, "SemiBold": 109, "Bold": 125, "ExtraBold": 150, "Black": 176,
    }[weight_name]

    # The double arch is the lowercase master for m, w, M and W.
    m = font["m"]
    m.foreground = arches(m, 2, thickness)
    m.correctDirection()

    # w is a true 180-degree rotation of m, recentered into m's advance box.
    w = font[ord("w")]
    rotated_m = centered_rotation(m.foreground, m.boundingBox())
    rb = rotated_m.boundingBox()
    mb = m.boundingBox()
    rotated_m.transform(psMat.translate(mb[0] - rb[0], mb[1] - rb[1]))
    w.foreground = rotated_m
    w.width = m.width
    w.removeOverlap()
    w.correctDirection()

    # Uppercase forms scale the lowercase structure into the original cap boxes.
    upper_m = font[ord("M")]
    upper_m.foreground = fit_layer(m.foreground, m.boundingBox(), upper_m.boundingBox())
    upper_m.removeOverlap()
    upper_m.correctDirection()

    upper_w = font[ord("W")]
    upper_w.foreground = fit_layer(w.foreground, w.boundingBox(), upper_w.boundingBox())
    upper_w.removeOverlap()
    upper_w.correctDirection()

    # n is the single upper arch master; u is its 180-degree lower-arch mate.
    n = font["n"]
    n.foreground = arches(n, 1, thickness)
    n.correctDirection()
    upper_n = font[ord("N")]
    left, bottom, right, top = n.boundingBox()
    cap_left, cap_bottom, _, cap_top = upper_n.boundingBox()
    scale = (cap_top - cap_bottom) / (top - bottom)
    cap_right = cap_left + (right - left) * scale
    upper_n.foreground = fit_layer(
        n.foreground, n.boundingBox(), (cap_left, cap_bottom, cap_right, cap_top)
    )
    upper_n.width = round(cap_right + (n.width - right) * scale)
    u = font[ord("u")]
    rotated_n = centered_rotation(n.foreground, n.boundingBox())
    rb = rotated_n.boundingBox()
    ub = u.boundingBox()
    rotated_n.transform(psMat.translate(ub[0] - rb[0], ub[1] - rb[1]))
    u.foreground = rotated_n
    u.width = n.width
    u.removeOverlap()
    u.correctDirection()

    r = font[ord("r")]
    left, _, right, _ = r.boundingBox()
    r.foreground = shoulder(left, right, top, thickness)
    r.correctDirection()
    slant = math.tan(math.radians(-font.italicangle))
    o = font[ord("o")]
    for character in "ag":
        glyph = font[ord(character)]
        glyph.foreground = round_letter(o, thickness, slant, character == "g")
        glyph.width = o.width
        glyph.correctDirection()

    if style.endswith("Italic"):
        for character in "mwMWnNur":
            glyph = font[ord(character)]
            layer = glyph.foreground
            left = layer.boundingBox()[0]
            layer.transform((1, 0, slant, 1, 0, 0))
            layer.transform(psMat.translate(left - layer.boundingBox()[0], 0))
            glyph.foreground = layer


    font.familyname = "Mangrovex"
    font.fontname = f"Mangrovex-{style}"
    font.fullname = f"Mangrovex {style}"
    font.version = "0.1.0"
    font.generate(destination, flags=("opentype", "dummy-dsig"))
    font.close()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: fontforge -script scripts/fontforge_regular.py SOURCE DEST")
    main(sys.argv[1], sys.argv[2])
