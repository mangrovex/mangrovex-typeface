"""Trace the two supplied transparent logo images into monochrome SVGs."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops
import vtracer

PARENT = Path(__file__).resolve().parents[1]


def trace(source, destination):
    alpha = Image.open(source).convert("RGBA").getchannel("A")
    mask = alpha.point(lambda value: 255 if value >= 128 else 0)
    # A white margin lets the tracer close outlines that meet the PNG edge.
    bounds = mask.getbbox()
    ink = ImageChops.invert(mask.crop(bounds))
    canvas = Image.new("L", (ink.width + 8, ink.height + 8), 255)
    canvas.paste(ink, (4, 4))
    with TemporaryDirectory() as folder:
        bitmap = Path(folder) / "silhouette.png"
        canvas.convert("RGB").save(bitmap)
        config = vtracer.Config.bw()
        config.path_precision = 3
        vtracer.convert_file(str(bitmap), str(destination), config)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tree", type=Path)
    parser.add_argument("manexware", type=Path)
    args = parser.parse_args()
    directory = PARENT / "sources/symbols"
    directory.mkdir(parents=True, exist_ok=True)
    trace(args.tree, directory / "tree.svg")
    trace(args.manexware, directory / "manexware.svg")


if __name__ == "__main__":
    main()
