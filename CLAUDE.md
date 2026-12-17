# CLAUDE.md

Static bilingual (EN `/`, ZH `/zh/`) site for cirint.com, served by GitHub Pages from `main`. Pushing to `main` deploys to production immediately.

- All copy lives in `content.py`. Never hand-edit generated files (`index.html`, `research/`, `join/`, `zh/`, `404.html`, `sitemap.xml`); run `python3 build.py` after every change and commit the regenerated output with the source.
- Every post and page needs both `en` and `zh` versions with matching meaning.
- New posts go at the top of `POSTS` (newest first). Slugs: lowercase ASCII with hyphens.
- Do not delete `CNAME` or `.nojekyll`.
- Content rules: the internal "Circuit Intelligence 图解说明书" is internal philosophy, not public copy. Public text explains ideas only: no internal folder names, commands, script names, version numbers. Never present targets or milestones as achieved results; no invented customers, investors, or team credentials. Tone: concise research notes, like pi.website.
- Preview before pushing: `python3 build.py && python3 -m http.server 8000`.
- See README.md (Chinese) for hosting, DNS and email-routing details.
