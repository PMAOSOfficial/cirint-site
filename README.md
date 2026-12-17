# cirint.com

Source of https://cirint.com, a static bilingual (English / 中文) site served by GitHub Pages.

- All copy lives in `content.py` (posts, home, research, join pages, both languages).
- Run `python3 build.py` to regenerate the HTML (`index.html`, `research/`, `join/`, `zh/`, `404.html`, `sitemap.xml`).
- Styles: `assets/style.css`. No dependencies beyond Python 3.

Preview locally: `python3 build.py && python3 -m http.server 8000`, then open http://localhost:8000.
