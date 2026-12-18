"""Map an opaque Codex layout to its logical canvas without silently changing its crop."""
import argparse
from pathlib import Path
from PIL import Image


def prepare_layout(source, dest, width=640, height=360):
    if width < 256 or height < 144:
        raise ValueError("The logical layout must fit at least one 256x144 tile.")
    with Image.open(source) as raw:
        if abs(raw.width * height / (raw.height * width) - 1) > 0.015:
            raise ValueError("Requested canvas changes the composition. Supply a matching crop.")
        if raw.width < width or raw.height < height:
            raise ValueError("Source is smaller than the logical canvas.")
        if raw.convert("RGBA").getchannel("A").getextrema()[0] != 255:
            raise ValueError("Use an opaque base for the scene.")
        layout = raw.convert("RGB").resize((width, height), Image.Resampling.BOX)
        with Path(dest).open("xb") as out:
            layout.save(out, format="PNG")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--width", type=int, default=640)
    parser.add_argument("--height", type=int, default=360)
    prepare_layout(**vars(parser.parse_args()))
