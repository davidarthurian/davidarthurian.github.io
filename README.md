# David Arthurian’s personal website

The portfolio is a static GitHub Pages site. Open `index.html` or run `python3 -m http.server` in the repository to preview it locally.

The shared styles and mobile menu live in `assets/`. Each HTML file includes its navigation so links work before JavaScript loads. To change a header destination or footer link, edit `tools/sync_layout.py` and run it with Python 3. A page’s `data-section` selects the active navigation item.

Gallery links open the original photographs. Their smaller WebP previews live in `assets/thumbs/`.

Run both checks before publishing changes.

```sh
python3 tools/sync_layout.py --check
python3 tools/check_links.py
```
