import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import scaffold  # noqa: E402
import tree  # noqa: E402


class FolderTest(unittest.TestCase):
    def test_scaffold_previews_then_writes_without_overwriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "src" / "a.py").write_text("", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "CLAUDE.md").write_text("# mine", encoding="utf-8")
            self.assertEqual(scaffold.main([tmp]), 0)
            self.assertFalse((root / "src" / "CLAUDE.md").exists())
            self.assertEqual(scaffold.main([tmp, "--write"]), 0)
            self.assertTrue((root / "src" / "CLAUDE.md").exists())
            self.assertEqual((root / "CLAUDE.md").read_text(encoding="utf-8"), "# mine")

    def test_dead_link_fails_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "CLAUDE.md").write_text("[x](gone.md)", encoding="utf-8")
            self.assertEqual(tree.main([tmp, "--check"]), 1)

    def test_this_repo_passes_check(self):
        self.assertEqual(tree.main([str(REPO), "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
