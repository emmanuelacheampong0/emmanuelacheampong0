"""Exercise the playable pages with Chromium and Playwright.

Install the optional test dependency with `python -m pip install playwright`,
then `python -m playwright install chromium`. GAMES_LAB_BROWSER can select an
existing Chromium executable instead.
"""

import functools
import os
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(ROOT)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    errors = []
    external_requests = []
    try:
        with sync_playwright() as playwright:
            executable = os.environ.get("GAMES_LAB_BROWSER")
            browser = playwright.chromium.launch(headless=True, executable_path=executable)
            page = browser.new_page(viewport={"width": 1280, "height": 900}, reduced_motion="reduce")
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("request", lambda request: external_requests.append(request.url)
                    if not request.url.startswith(base) else None)
            page.add_init_script("Math.random = () => 0;")

            page.goto(base + "/")
            expect(page.locator(".card")).to_have_count(2)
            page.locator(".card.roshambo").click()
            page.get_by_role("button", name="Paper", exact=True).click()
            expect(page.locator("#playerScore")).to_have_text("1")
            page.get_by_role("button", name="Scissors", exact=True).click()
            expect(page.locator("#computerScore")).to_have_text("1")
            page.get_by_role("button", name="Rock", exact=True).click()
            expect(page.locator("#message")).to_contain_text("tie")
            page.get_by_role("button", name="Reset score").click()
            expect(page.locator("#playerScore")).to_have_text("0")
            expect(page.locator("#computerScore")).to_have_text("0")

            page.goto(base + "/neddle/")
            page.locator("h1").click()
            page.keyboard.type("allee")
            page.keyboard.press("Enter")
            expect(page.locator("#status")).to_contain_text("L absent")
            classes = page.locator(".board-row").first.locator(".tile").evaluate_all(
                "nodes => nodes.map(node => [...node.classList].filter(c => c !== 'tile')[0])")
            assert classes == ["correct", "present", "absent", "absent", "correct"], classes
            page.keyboard.type("apple")
            page.keyboard.press("Enter")
            expect(page.locator("#status")).to_contain_text("Congratulations")
            expect(page.locator("#playAgain")).to_be_visible()
            page.locator("#playAgain").click()
            expect(page.locator(".tile.correct")).to_have_count(0)

            page.locator("#wordLength").fill("4")
            page.locator("#startGame").click()
            expect(page.locator(".board-row")).to_have_count(6)
            expect(page.locator(".tile")).to_have_count(24)
            page.locator("h1").click()
            page.keyboard.type("ab")
            page.keyboard.press("Enter")
            expect(page.locator("#status")).to_contain_text("4 letters")
            page.keyboard.press("Control+a")
            expect(page.locator(".tile.filled")).to_have_count(2)
            page.keyboard.press("Backspace")
            expect(page.locator(".tile.filled")).to_have_count(1)
            page.locator("#clear").click()
            expect(page.locator(".tile.filled")).to_have_count(0)
            page.locator("h1").click()
            page.keyboard.type("dawn")
            page.keyboard.press("Enter")
            expect(page.locator("#status")).to_contain_text("Congratulations")

            page.locator("#wordLength").fill("8")
            page.locator("#startGame").click()
            expect(page.locator(".tile")).to_have_count(48)
            page.locator("h1").click()
            page.keyboard.type("building")
            page.keyboard.press("Enter")
            expect(page.locator(".tile.correct")).to_have_count(8)

            page.locator("#wordLength").fill("5")
            page.locator("#startGame").click()
            page.locator("h1").click()
            for _ in range(6):
                page.keyboard.type("zzzzz")
                page.keyboard.press("Enter")
            expect(page.locator("#status")).to_contain_text("APPLE")
            expect(page.locator("#playAgain")).to_be_visible()
            page.keyboard.type("a")
            expect(page.locator(".tile.filled")).to_have_count(0)

            for width in (375, 768, 1280):
                page.set_viewport_size({"width": width, "height": 900})
                for route in ("/", "/roshambo/", "/neddle/"):
                    page.goto(base + route)
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), (route, width)
            assert not errors, errors
            assert not external_requests, external_requests
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
    print("Browser checks passed: gameplay, replay, loss, word lengths, shortcuts, grid semantics, and 3 viewport sizes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
