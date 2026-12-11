"""Run with Python 3 to refresh the static header and footer on every page."""
from pathlib import Path
import argparse
import os
import re

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = [
    ("Home", "index.html"), ("About", "about.html"), ("Projects", "projects.html"),
    ("Travel", "travel.html"), ("Cats", "cats.html"), ("Books", "books.html"),
    ("Fun", "game.html"),
]


def render(page, section):
    def href(target):
        return Path(os.path.relpath(ROOT / target, page.parent)).as_posix()

    nav = []
    for name, target in SECTIONS:
        current = ""
        if page == ROOT / target:
            current = ' aria-current="page"'
        elif section == name:
            current = ' aria-current="location"'
        nav.append(f'        <a href="{href(target)}"{current}>{name}</a>')

    header = f'''<a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="frame header-inner">
      <a class="wordmark" href="{href("index.html")}"><span class="monogram" aria-hidden="true">DA</span> David Arthurian</a>
      <button type="button" class="menu-button" aria-expanded="false" aria-controls="site-nav" hidden>Menu <span aria-hidden="true"></span></button>
      <nav id="site-nav" aria-label="Primary">
{chr(10).join(nav)}
      </nav>
    </div>
  </header>'''

    extras = ''
    if page.name in {"pacman.html", "tictactoe.html"}:
        extras = '''
        <a href="https://www.instagram.com/davidarthurian/">Instagram</a>
        <a href="https://discord.com/users/339330160929013761">Discord</a>'''
    footer = f'''<footer class="site-footer">
    <div class="frame footer-inner">
      <span>© <span id="year"></span> David Arthurian</span>
      <div class="footer-links" aria-label="Social links">
        <a href="https://github.com/davidarthurian">GitHub</a>
        <a href="https://www.linkedin.com/in/david-arthurian-1567b91a0/">LinkedIn</a>{extras}
        <a href="https://buymeacoffee.com/davidarthurian">Buy me a coffee</a>
      </div>
    </div>
  </footer>'''
    return {"header": header, "footer": footer}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report out-of-sync pages")
    args = parser.parse_args()
    stale = []
    for page in sorted([*ROOT.glob("*.html"), *ROOT.glob("trips/*.html")]):
        original = page.read_text(encoding="utf-8")
        section = re.search(r'<body\b[^>]* data-section="([^"]+)"', original)
        if not section or section[1] not in dict(SECTIONS):
            raise ValueError(f"Missing navigation section in {page.name}")
        updated = original
        for part, markup in render(page, section[1]).items():
            start, end = f"<!-- site-{part} -->", f"<!-- /site-{part} -->"
            if updated.count(start) != 1 or updated.count(end) != 1:
                raise ValueError(f"Missing or duplicate {part} in {page.name}")
            before, middle = updated.split(start)
            _, after = middle.split(end)
            updated = f"{before}{start}\n  {markup}\n  {end}{after}"
        if original != updated:
            stale.append(page.relative_to(ROOT).as_posix())
            if not args.check:
                page.write_text(updated, encoding="utf-8")
    if args.check and stale:
        raise SystemExit("Refresh the layout in " + ", ".join(stale))


if __name__ == "__main__":
    main()
