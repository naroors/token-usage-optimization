import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import graph  # noqa: E402


class GraphTest(unittest.TestCase):
    def test_symbol_and_file_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app").mkdir()
            (root / "app" / "__init__.py").write_text("", encoding="utf-8")
            (root / "app" / "models.py").write_text("def load():\n    pass\n", encoding="utf-8")
            (root / "app" / "views.py").write_text(
                "from .models import load\nload()\n", encoding="utf-8")
            (root / "main.py").write_text("from app import models\n", encoding="utf-8")
            (root / "bad.py").write_text("def (", encoding="utf-8")
            trees, skipped, _ = graph.parse_all(root, 100)
            self.assertEqual(skipped, 1)
            self.assertEqual(sorted(graph.symbol(trees, "load")), [
                "calls app/views.py:2", "defines app/models.py:1", "imports app/views.py:1"])
            self.assertEqual(sorted(graph.file_links(trees, "app/models.py")), [
                "imported by app/views.py:1", "imported by main.py:1"])
            self.assertEqual(graph.main([tmp, "--file", "nope.py"]), 1)


if __name__ == "__main__":
    unittest.main()
