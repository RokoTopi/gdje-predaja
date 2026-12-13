# Otvori tests/index.html u Chromeu (ili Chromiumu) bez prozora (Playwright) i pročita rezultate.
# .venv/bin/python tests/run_js_tests.py  -> izlazni kod 0 ako sve prođe

import functools
import http.server
import sys
import threading
from pathlib import Path

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT_MS = 30_000


# Obični server za datoteke, samo ne ispisuje svaki zahtjev.
class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def _launch_browser(p):
    # Prvo probaj instalirani Google Chrome. Ako ga nema (npr. na Raspberry Piju),
    # uzmi Playwrightov Chromium (instalira se s: python -m playwright install chromium).
    try:
        return p.chromium.launch(channel="chrome", headless=True)
    except PlaywrightError:
        return p.chromium.launch(headless=True)


def run_js_tests():
    # Vraća listu [{file, name, ok, error}, ...]
    # Port 0 znači: daj bilo koji slobodan port.
    handler = functools.partial(_QuietHandler, directory=str(ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as p:
            browser = _launch_browser(p)
            try:
                page = browser.new_page()
                page_errors = []
                page.on("pageerror", lambda e: page_errors.append(str(e)))
                port = server.server_address[1]
                page.goto(f"http://127.0.0.1:{port}/tests/index.html")
                page.wait_for_function("window.__TEST_RESULTS__ !== undefined", timeout=TIMEOUT_MS)
                results = page.evaluate("window.__TEST_RESULTS__")
                for err in page_errors:
                    results.append({"file": "index.html", "name": "(pageerror)", "ok": False, "error": err})
                return results
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()


def main():
    results = run_js_tests()
    failed = [r for r in results if not r["ok"]]
    for r in results:
        status = "PASS" if r["ok"] else "FAIL"
        extra = "" if r["ok"] else f": {r.get('error')}"
        print(f"{status} {r['file']} > {r['name']}{extra}")
    print(f"\n{len(results) - len(failed)} passed, {len(failed)} failed")
    # prazna lista ne smije proći kao uspjeh
    return 0 if results and not failed else 1


if __name__ == "__main__":
    sys.exit(main())
