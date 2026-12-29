"""Check Games Lab's local page links, IDs, and offline dependencies."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", ROOT / "roshambo/index.html", ROOT / "neddle/index.html"]


class PageCheck(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.errors = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        ident = attributes.get("id")
        if ident:
            if ident in self.ids:
                self.errors.append(f"Duplicate ID: {ident}")
            self.ids.add(ident)
        if tag == "html" and not attributes.get("lang"):
            self.errors.append("Missing page language")
        for name in ("href", "src"):
            target = attributes.get(name)
            if not target:
                continue
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("//"):
                if tag in ("script", "img", "iframe", "audio", "video") or tag == "link":
                    self.errors.append(f"External runtime dependency: {target}")
                continue
            if not parsed.path:
                continue
            destination = (self.path.parent / unquote(parsed.path)).resolve()
            if destination.is_dir():
                destination /= "index.html"
            if not destination.is_relative_to(ROOT):
                self.errors.append(f"Link leaves the standalone project: {target}")
            elif not destination.is_file():
                self.errors.append(f"Missing local file: {target}")


def main():
    failures = []
    for page in PAGES:
        check = PageCheck(page)
        check.feed(page.read_text(encoding="utf-8"))
        failures.extend(f"{page.relative_to(ROOT)}: {error}" for error in check.errors)
    if failures:
        print("\n".join(failures))
        return 1
    print(f"Checked {len(PAGES)} pages: local links, unique IDs, and no external runtime dependencies.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
