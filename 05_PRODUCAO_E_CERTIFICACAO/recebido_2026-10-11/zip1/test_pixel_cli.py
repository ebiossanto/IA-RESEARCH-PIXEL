import json
import pathlib
import tempfile
import unittest

import pixel_cli


class RicProofTests(unittest.TestCase):
    def test_all_64_graphs_for_four_vertices(self):
        report = pixel_cli.prove_ric(4)
        self.assertEqual(report["graphs_checked"], 64)
        self.assertEqual(report["claims"]["euler_beta1"]["status"], "PASS")
        self.assertEqual(report["claims"]["signature_invariant_under_relabeling"]["status"], "PASS")

    def test_invalid_size_is_rejected(self):
        with self.assertRaises(ValueError):
            pixel_cli.prove_ric(0)
        with self.assertRaises(ValueError):
            pixel_cli.prove_ric(7)

    def test_manifest_is_deterministic_and_hashed(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            (root / "a.txt").write_text("PIXEL\n", encoding="utf-8")
            first = pixel_cli.make_manifest(root)
            second = pixel_cli.make_manifest(root)
            self.assertEqual(first, second)
            self.assertEqual(len(first["manifest_sha256"]), 64)
            self.assertEqual(first["files"][0]["path"], "a.txt")


if __name__ == "__main__":
    unittest.main()
