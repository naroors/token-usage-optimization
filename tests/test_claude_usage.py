import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import claude_usage  # noqa: E402


def row(message_id, model, output):
    return json.dumps({
        "type": "assistant",
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "message": {"id": message_id, "model": model, "usage": {
            "input_tokens": 1, "output_tokens": output, "cache_read_input_tokens": 100,
            "cache_creation_input_tokens": 50,
            "cache_creation": {"ephemeral_1h_input_tokens": 30}}},
    })


class SummaryTest(unittest.TestCase):
    def test_dedupes_splits_and_skips_bad_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            lines = [row("a", "m1", 5), row("a", "m1", 9), "not json", "[]", row("b", "m2", 1)]
            (Path(tmp) / "s.jsonl").write_text("\n".join(lines), encoding="utf-8")
            result = claude_usage.summarize(Path(tmp), 30, 10)
        self.assertEqual(result["calls"], 2)
        self.assertEqual(result["tokens"], {"input": 2, "cache_write_5m": 40,
                         "cache_write_1h": 60, "cache_read": 200, "output": 10})
        self.assertEqual(result["median_first_call_context"], 151)
        self.assertEqual(result["model_switches"], 1)

    def test_empty_is_success_and_missing_is_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(claude_usage.main(["--dir", tmp]), 0)
            self.assertEqual(claude_usage.main(["--dir", str(Path(tmp) / "none")]), 1)


if __name__ == "__main__":
    unittest.main()
