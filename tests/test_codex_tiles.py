"""Regression coverage for dimension drift and incomplete built-in image runs."""
from argparse import Namespace
from pathlib import Path
import sys
import tempfile
import unittest

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import domino_v52 as dv
from prepare_layout import prepare_layout


class CodexTiles(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.raw = self.root / "raw.png"

    def test_nonstandard_wide_card(self):
        Image.new("RGB", (1672, 941), (118, 120, 130)).save(self.raw)
        for method in ("box", "median"):
            tile, _ = dv.extract_tile_256x144(self.raw, method)
            self.assertEqual(tile.size, (256, 144))
            self.assertEqual(tile.getcolors(), [(256*144, (118, 120, 130))])

    def test_bad_card(self):
        for size, mode in [((1536, 1024), "RGB"), ((1280, 720), "RGBA")]:
            Image.new(mode, size).save(self.raw)
            with self.assertRaises(ValueError):
                dv.extract_tile_256x144(self.raw)

    def test_layout_preserves_grid_and_source(self):
        Image.new("RGB", (1672, 941), "navy").save(self.raw)
        dest = self.root / "layout.png"
        prepare_layout(self.raw, dest)
        with Image.open(dest) as layout:
            self.assertEqual(layout.size, (640, 360))
        with self.assertRaises(FileExistsError):
            prepare_layout(self.raw, dest)

    def test_resume_and_coverage(self):
        Image.new("RGB", (640, 360), (112, 140, 160)).save(self.raw)
        args = Namespace(guide=self.raw, out=self.root, hard_mask=None,
                         double_key=False, erode_margin=12)
        dv.cmd_init(args)
        with self.assertRaises(FileExistsError):
            dv.cmd_init(args)
        with self.assertRaisesRegex(ValueError, "Unpainted"):
            dv.cmd_restitch(Namespace(work=self.root, margin=12))
