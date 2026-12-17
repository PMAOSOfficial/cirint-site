#!/usr/bin/env python3
"""Build the static cirint.com site.

All copy lives in content.py. Run `python3 build.py` from the repo root;
it rewrites the HTML files in place (index.html, research/, join/, zh/...).
"""
import html
import os
import shutil

from content import SITE, POSTS, PAGES

ROOT = os.path.dirname(os.path.abspath(__file__))

LANGS = {
    "en": {"prefix": "", "html_lang": "en", "nav": ["Home", "Research", "Join Us"],
           "switch": ("中文", "zh"), "more": "Read more", "all": "All research",
           "back": "← All research", "date_label": "Published"},
    "zh": {"prefix": "zh/", "html_lang": "zh-CN", "nav": ["首页", "研究", "加入我们"],
           "switch": ("English", "en"), "more": "阅读全文", "all": "全部研究",
           "back": "← 全部研究", "date_label": "发布于"},
}


def url(lang, path=""):
    """Site-absolute URL for a page in a language."""
    return "/" + LANGS[lang]["prefix"] + path


def logo_svg():
    return (
        '<svg class="mark" viewBox="0 0 32 32" aria-hidden="true">'
        '<rect x="1.5" y="1.5" width="29" height="29" rx="7" fill="none" stroke="currentColor" stroke-width="2.4"/>'
        '<path d="M9 16h6l3-5h5M18 21h5M15 16l3 5" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="23" cy="11" r="1.9" fill="currentColor"/><circle cx="23" cy="21" r="1.9" fill="currentColor"/>'
        '<circle cx="9" cy="16" r="1.9" fill="currentColor"/></svg>'
    )


def layout(lang, title, body, active, path, description):
    L = LANGS[lang]
    other = L["switch"][1]
    nav_paths = ["", "research/", "join/"]
    nav = "".join(
        f'<a href="{url(lang, p)}"{" aria-current=\"page\"" if i == active else ""}>{n}</a>'
        for i, (n, p) in enumerate(zip(L["nav"], nav_paths))
    )
    full_title = SITE[lang]["name"] if not title else f"{title} · {SITE[lang]['short']}"
    canonical = SITE["domain"] + url(lang, path)
    alt = SITE["domain"] + url(other, path)
    return f"""<!DOCTYPE html>
<html lang="{L['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="{L['html_lang']}" href="{canonical}">
<link rel="alternate" hreflang="{LANGS[other]['html_lang']}" href="{alt}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="{url(lang)}">{logo_svg()}<span>{SITE[lang]['name']}</span></a>
  <nav>{nav}<a class="lang" href="{url(other, path)}" hreflang="{LANGS[other]['html_lang']}">{L['switch'][0]}</a></nav>
</header>
<main>
{body}
</main>
<footer class="foot">
  <span>{SITE[lang]['footer']}</span>
  <a href="mailto:{SITE['email']}">{SITE['email']}</a>
</footer>
</body>
</html>
"""


def post_list(lang, posts):
    L = LANGS[lang]
    items = []
    for p in posts:
        c = p[lang]
        href = url(lang, f"research/{p['slug']}/")
        items.append(f"""<li class="post">
  <a class="post-title" href="{href}">{c['title']}</a>
  <time datetime="{p['date']}">{c['date']}</time>
  <p>{c['summary']}</p>
  <a class="more" href="{href}">{L['more']} →</a>
</li>""")
    return '<ul class="posts">\n' + "\n".join(items) + "\n</ul>"


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def build():
    for lang, L in LANGS.items():
        pre = L["prefix"]
        home = PAGES["home"][lang]
        body = f"""<section class="hero">
  <h1>{home['headline']}</h1>
  {home['intro']}
  <p class="cta"><a href="{url(lang, 'join/')}">{home['cta']} →</a></p>
</section>
<figure class="diagram">{home['diagram']}<figcaption>{home['caption']}</figcaption></figure>
<section>
  <h2 class="label">{L['nav'][1]}</h2>
  {post_list(lang, POSTS)}
</section>
<section class="principles">
  <h2 class="label">{home['principles_title']}</h2>
  <ol>{''.join(f'<li><b>{a}</b> {b}</li>' for a, b in home['principles'])}</ol>
</section>"""
        write(pre + "index.html", layout(lang, "", body, 0, "", home["description"]))

        r = PAGES["research"][lang]
        body = f"""<section class="page-head"><h1>{r['title']}</h1><p class="lead">{r['lead']}</p></section>
{post_list(lang, POSTS)}"""
        write(pre + "research/index.html", layout(lang, r["title"], body, 1, "research/", r["lead"]))

        for p in POSTS:
            c = p[lang]
            body = f"""<article class="article">
  <a class="back" href="{url(lang, 'research/')}">{L['back']}</a>
  <h1>{c['title']}</h1>
  <p class="meta"><time datetime="{p['date']}">{c['date']}</time></p>
  <p class="lead">{c['summary']}</p>
  {c['body']}
</article>"""
            write(pre + f"research/{p['slug']}/index.html",
                  layout(lang, c["title"], body, 1, f"research/{p['slug']}/", c["summary"]))

        j = PAGES["join"][lang]
        body = f"""<article class="article">
  <h1>{j['title']}</h1>
  <p class="lead">{j['lead']}</p>
  {j['body']}
</article>"""
        write(pre + "join/index.html", layout(lang, j["title"], body, 2, "join/", j["lead"]))

        nf = PAGES["404"][lang]
        if lang == "en":
            write("404.html", layout(lang, "404", f'<section class="page-head"><h1>404</h1><p class="lead">{nf}</p></section>', -1, "", nf))

    # sitemap
    urls = []
    for lang in LANGS:
        for path in ["", "research/", "join/"] + [f"research/{p['slug']}/" for p in POSTS]:
            urls.append(f"  <url><loc>{SITE['domain']}{url(lang, path)}</loc></url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")


if __name__ == "__main__":
    build()
    print("built")
