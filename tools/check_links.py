"""Check static page links, fragments and assets using case-sensitive paths."""
from html.parser import HTMLParser
from pathlib import Path
from posixpath import normpath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src", "poster"):
            if key in attrs:
                self.urls.append(attrs[key])
        for candidate in attrs.get("srcset", "").split(","):
            if candidate.strip():
                self.urls.append(candidate.split()[0])


def main():
    files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
             if ".git" not in p.parts and p.is_file()}
    pages = {}
    errors = []
    for path in sorted(p for p in files if p.endswith(".html")):
        page = pages[path] = Page()
        page.feed((ROOT / path).read_text(encoding="utf-8"))
        if len(set(page.ids)) != len(page.ids):
            errors.append(f"{path} has duplicate IDs")
    for path, page in pages.items():
        for url in page.urls:
            ref = urlsplit(url)
            if ref.scheme or ref.netloc:
                continue
            target = path
            if ref.path:
                dest = unquote(ref.path)
                target = normpath(dest.lstrip("/") if dest.startswith("/")
                                  else str(Path(path).parent / dest))
            if target not in files:
                errors.append(f"{path} links to missing file {url}")
            elif ref.fragment and target in pages and unquote(ref.fragment) not in pages[target].ids:
                errors.append(f"{path} links to missing fragment {url}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked links and assets on {len(pages)} pages.")


if __name__ == "__main__":
    main()
