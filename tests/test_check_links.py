import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_links  # noqa: E402


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/ok":
            self.send_response(200)
        elif self.path == "/move":
            self.send_response(302)
            self.send_header("Location", f"http://localhost:{self.server.server_port}/ok")
        else:
            self.send_response(404)
        self.end_headers()

    def log_message(self, *args):
        pass


class LinkTest(unittest.TestCase):
    def test_statuses(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            self.assertEqual(check_links.check(base + "/ok", 5)[0], None)
            self.assertEqual(check_links.check(base + "/gone", 5)[0], "404")
            self.assertEqual(check_links.check(base + "/move", 5)[0], "moved")
        finally:
            server.shutdown()

    def test_find_urls_trims_punctuation_and_skips_local(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.md").write_text(
                "[x](https://a.test/p). See https://b.test/q, and http://localhost:1/z", encoding="utf-8")
            self.assertEqual(sorted(check_links.find_urls(Path(tmp))), ["https://a.test/p", "https://b.test/q"])


if __name__ == "__main__":
    unittest.main()
