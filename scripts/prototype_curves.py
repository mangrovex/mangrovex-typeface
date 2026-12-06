"""Draw the experimental v, x and e using FontForge's Python runtime."""

import math
import sys

import fontforge

def toward(origin, target, distance):
    length = math.dist(origin, target)
    ratio = min(distance / length, 0.30)
    return tuple(a + (b - a) * ratio for a, b in zip(origin, target))


def round_diagonals(glyph, bend, quadratic_layer):
    points = [(p.x, p.y) for p in glyph.foreground[0]]
    center = (min(x for x, _ in points) + max(x for x, _ in points)) / 2
    corners = [
        (toward(p, points[i - 1], 16), toward(p, points[(i + 1) % len(points)], 16))
        for i, p in enumerate(points)
    ]
    c, layer = quadratic_layer(corners[0][0])
    for i, (point, (_, departure)) in enumerate(zip(points, corners)):
        c.quadraticTo(*point, *departure)
        arrival = corners[(i + 1) % len(points)][0]
        if abs(arrival[1] - departure[1]) > 120:
            x = (arrival[0] + departure[0]) / 2
            y = (arrival[1] + departure[1]) / 2
            c.quadraticTo(x + math.copysign(bend, center - x), y, *arrival)
        elif arrival != corners[0][0]:
            c.lineTo(*arrival)
    c.closed = True
    layer += c
    return layer


def level_e_bar(glyph, quadratic_layer):
    layer = glyph.foreground
    for index, contour in enumerate(layer):
        for i in range(len(contour) - 1, 0, -1):
            point, previous = contour[i], contour[i - 1]
            if math.hypot(point.x - previous.x, point.y - previous.y) < 2:
                del contour[i]
        candidates = []
        for i in range(len(contour)):
            next_index = (i + 1) % len(contour)
            a, b = contour[i], contour[next_index]
            if a.on_curve and b.on_curve:
                candidates.append((abs(a.x - b.x), i, next_index))
        if candidates:
            _, i, next_index = max(candidates)
            a, b = contour[i], contour[next_index]
            a.y = b.y = (a.y + b.y) / 2
            contour[i] = a
            contour[next_index] = b
            if index and contour.isClockwise() == -1:
                x0, x1 = sorted((a.x, b.x))
                top = contour.boundingBox()[3]
                middle = (x0 + x1) / 2
                contour, _ = quadratic_layer((x0, a.y))
                contour.quadraticTo(x0, top, middle, top)
                contour.quadraticTo(x1, top, x1, a.y)
                contour.closed = True
        layer[index] = contour
    return layer


def apply_curves(font, quadratic_layer, *, horizontal_e=False):
    for char, bend in (("v", 44), ("x", 33)):
        glyph = font[ord(char)]
        glyph.foreground = round_diagonals(glyph, bend, quadratic_layer)
        glyph.correctDirection()
    if horizontal_e:
        e = font[ord("e")]
        e.foreground = level_e_bar(e, quadratic_layer)
        e.correctDirection()


if __name__ == "__main__":
    from fontforge_regular import quadratic_layer

    source, destination = sys.argv[1:]
    font = fontforge.open(source)
    apply_curves(font, quadratic_layer, horizontal_e=True)
    font.generate(destination)
    font.close()
