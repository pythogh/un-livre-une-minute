"""Tests hors navigateur du contrôle des calques animés."""
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

import render
import riso


class Bords(unittest.TestCase):
    def test_deplacement(self):
        image = Image.new("RGBA", (16, 16), "black")
        spans = [(side, 2, 10) for side in ("left", "right", "top", "bottom")]
        render.check_edges(image, spans, offset=(-4, -3), size=(10, 10))
        for dx, dy in [(1, 0), (0, 1), (-7, 0), (0, -7)]:
            with self.assertRaises(ValueError):
                render.check_edges(image, spans, offset=(dx, dy), size=(10, 10))
        image.putpixel((9, 8), (0, 0, 0, 60))
        with self.assertRaisesRegex(ValueError, "right"):
            render.check_edges(image, spans, size=(10, 10))
        render.check_edges(image, [("right", 0, 8)], size=(10, 10))

    def test_marge(self):
        doc = riso.doc("", 3, False)
        self.assertIn('viewBox="-50 -50 1180 1460"', riso.with_bleed(doc, 50))
        self.assertEqual(doc, riso.with_bleed(doc, 0))

    def test_image_intermediaire(self):
        async def fake(jobs, workers, scale):
            for name, path, _ in jobs:
                im = Image.new("RGBA", (int(1080*scale), int(1360*scale)), "black")
                if name == "trou":
                    im.putpixel((im.width-1, im.height-1), (0, 0, 0, 0))
                im.save(path)

        frames = [["fond", "ok"]] * 6
        frames[3] = ["fond", "trou"]
        with tempfile.TemporaryDirectory() as folder, patch.object(render, "_render_all", fake):
            for draft in (False, True):
                with self.assertRaisesRegex(ValueError, "c17 image 3 calque 1 bord right"):
                    render.make_plans({"c17": frames}, folder, None, draft=draft,
                                      edge_checks={"c17": {1: [("right", 960, 1360)]}})


if __name__ == "__main__":
    unittest.main()
