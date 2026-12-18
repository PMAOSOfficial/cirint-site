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
OUT = ROOT
# Preview mode (`python3 build.py --relative DIR`): relative links ending in
# index.html, so the site works from any folder or static host without a server.
RELATIVE = False
CURRENT = ""  # path of the page being written, relative to the site root

LANGS = {
    "en": {"prefix": "", "html_lang": "en", "nav": ["Home", "Research", "Join Us"],
           "switch": ("中文", "zh"), "more": "Read more", "all": "All research",
           "back": "← All research", "date_label": "Published"},
    "zh": {"prefix": "zh/", "html_lang": "zh-CN", "nav": ["首页", "研究", "加入我们"],
           "switch": ("English", "en"), "more": "阅读全文", "all": "全部研究",
           "back": "← 全部研究", "date_label": "发布于"},
}


def url(lang, path=""):
    """URL for a page in a language (site-absolute, or relative in preview mode)."""
    target = LANGS[lang]["prefix"] + path
    if not RELATIVE:
        return "/" + target
    return asset(target + "index.html")


def asset(target):
    """Link to a root-relative file from the page being written."""
    if not RELATIVE:
        return "/" + target
    depth = CURRENT.count("/")
    return "../" * depth + target


def search_meta():
    if not RELATIVE:
        return ""
    return ('<meta name="claude:search" content="Preview of the Circuit Intelligence (cirint.com) website: '
            'a minimal bilingual English and Chinese company site about an AI software factory for embedded devices. '
            'Visitors read the mission, a ten-station pipeline diagram, research notes and a join-us page.">\n')


def logo_svg():
    return (
        '<svg class="mark" viewBox="0 0 32 32" aria-hidden="true">'
        '<rect x="1.5" y="1.5" width="29" height="29" rx="7" fill="none" stroke="currentColor" stroke-width="2.4"/>'
        '<path d="M9 16h6l3-5h5M18 21h5M15 16l3 5" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="23" cy="11" r="1.9" fill="currentColor"/><circle cx="23" cy="21" r="1.9" fill="currentColor"/>'
        '<circle cx="9" cy="16" r="1.9" fill="currentColor"/></svg>'
    )


def home_script(lang, active, path):
    if active != 0 or path:
        return ""
    return ('<script>document.documentElement.classList.add("js")</script>'
            f'<script src="{asset("assets/home.js")}" defer></script>')


def layout(lang, title, body, active, path, description):
    L = LANGS[lang]
    other = L["switch"][1]
    nav_paths = ["", "research/", "join/"]
    current_attr = ' aria-current="page"'
    nav = "".join(
        f'<a href="{url(lang, p)}"{current_attr if i == active else ""}>{n}</a>'
        for i, (n, p) in enumerate(zip(L["nav"], nav_paths))
    )
    full_title = SITE[lang]["name"] if not title else f"{title} · {SITE[lang]['short']}"
    canonical = SITE["domain"] + "/" + LANGS[lang]["prefix"] + path
    alt = SITE["domain"] + "/" + LANGS[other]["prefix"] + path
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
{search_meta()}<link rel="icon" href="{asset('favicon.svg')}" type="image/svg+xml">
<link rel="stylesheet" href="{asset('assets/style.css')}">

{home_script(lang, active, path)}
</head>
<body class="{'home' if active == 0 and path == '' else 'interior'}">
<header class="top">
  <a class="brand" href="{url(lang)}">{brand}</a>
  <nav>{nav}<a class="lang" href="{url(other, path)}" hreflang="{LANGS[other]['html_lang']}">{L['switch'][0]}</a></nav>
</header>
<main>
{body}
</main>
<footer class="foot">
  <span>{badge}{SITE[lang]['footer']}</span>
  <a href="mailto:{SITE['email']}">{SITE['email']}</a>
</footer>
</body>
</html>
"""


from content import TOUR
icons=[
'M22 20H62L77 35V83H22Z M62 20V35H77 M33 44H65 M33 53H60 M33 62H51 M33 71H58 M16 29V89H68',
'M10 49L48 27L90 49L52 72Z M10 49V57L52 80L90 57V49 M52 72V80 M27 48L48 36L70 48L50 60Z M48 36V12 M44 18L48 12L52 18 M34 54L25 59 M66 57L75 62',
'M10 50H32Q40 50 40 42V27Q40 20 48 20H79 M32 50H79 M32 50Q40 50 40 58V73Q40 80 48 80H79 M80 14H92V26H80Z M80 44H92V56H80Z M80 74H92V86H80Z',
'M11 22H89V72H11Z M50 72V83 M34 83H66 M18 49H32L39 35L48 61L58 42L64 49H82',
'M50 11L82 23V49Q82 73 50 89Q18 73 18 49V23Z M33 48L46 61L69 35',
'M20 53A31 31 0 1 1 52 81H12 M10 42L20 54L30 42 M38 49L49 60L66 39',
'M12 38L50 16L88 38L50 60Z M12 50L50 72L88 50 M12 62L50 84L88 62']
def art(i):
    return f'<svg viewBox="0 0 100 100" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="{icons[i]}"/></svg>'

def overview(lang):
    t=TOUR[lang]
    targets=[1,2,3,5,9]
    buttons=''.join(f'<button aria-pressed="{str(i==0).lower()}" data-step="{targets[i]}">{art(i)}<span>{name}</span></button>' for i,name in enumerate(t[6].split('|')))
    notes=''.join(f'<p {"" if i==0 else "hidden"}>{v}</p>' for i,v in enumerate(t[7].split('|')))
    return f"""<section class="tour"><div class="legend"><span>FIG. 01　 /　 {t[2]}</span><button data-stop="{t[3]}" data-run="{t[4]}">{t[3]}</button></div>
    <div class="track">{buttons}</div><div class="explain">{notes}</div>
    <a class="more" href="{url(lang,'research/')}#p1">{t[5]} →</a></section><script src="{asset('assets/tour.js')}" defer></script>"""

def post_list(lang, posts):
    L = LANGS[lang]
    items = []
    for p in posts:
        c = p[lang]
        href = url(lang, f"research/{p['slug']}/")
        badge=('<mark>'+('新' if lang=='zh' else 'New')+'</mark>') if p is POSTS[0] else ''
        items.append(f"""<li><a href="{href}"><time datetime="{p['date']}">{c['date']}</time><strong>{badge}{c['title']}</strong><span>{c['summary']}</span></a></li>""")
    return '<ol class="timeline">'+''.join(items)+'</ol>'


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def at(page):
    """Set the page being written, so relative links resolve from it."""
    global CURRENT
    CURRENT = page


from content import LINE
from brandflow import flow
from identity import brand,badge
def factory(lang):
    data=LINE[lang].splitlines()
    lab,options,results=[x.split('|') for x in data[6:9]]
    nav=pages=''
    for i,row in enumerate(data[9:19]):
        title,src,work,out,gate=row.split('|')
        nav+=f'<button aria-pressed="{str(i==2).lower()}" aria-label="P{i+1} {title}">P{i+1}</button>'
        related=POSTS[[0,0,2,2,1,3,3,3,3,4][i]]
        link=url(lang,'research/'+related['slug']+'/')
        if i==2:
            work='<div class="choices" role="group" aria-label="'+lab[8]+'">'+''.join(f'<button aria-pressed="{str(j==1).lower()}">{opt}</button>' for j,opt in enumerate(options))+'</div><div aria-live="polite">'+''.join(f'<p {"" if j==1 else "hidden"}>{v}</p>' for j,v in enumerate(results))+'</div>'
        fault=f'<button class="fault">{TOUR[lang][9]}</button>' if i==4 else ''
        if i==3: fault=f'<aside hidden class="repair">{TOUR[lang][10]} <button>{TOUR[lang][11]} →</button></aside>'
        pages+=f"""<section class="stage" {'' if i==2 else 'hidden'}><small>{lab[0]} {i+1:02} / 10</small><h3>{title}</h3>
        <div class="io">{lab[1]} · {src}　→　{lab[2]} · {out}</div><div>{work}</div>
        {fault}<div class="gate"><b>{lab[3]}</b>　{gate}</div>
        <a href="{link}">{lab[7]} · {related[lang]['title']} ↗</a></section>"""
    return f"""<section id="line"><h2>{data[4]}</h2><p>{data[5]}</p>
    <div class="machine"><div class="rail">{nav}</div><div aria-live="polite">{pages}</div>
    <div class="walk"><button disabled>← {lab[4]}</button><button data-next="{lab[5]}" data-reset="{lab[6]}">{lab[5]} →</button></div></div></section>
    <script src="{asset('assets/line.js')}" defer></script>"""

def build():
    for lang, L in LANGS.items():
        pre = L["prefix"]
        at(pre + "index.html")
        home = PAGES["home"][lang]
        d=LINE[lang].splitlines()
        t=TOUR[lang]
        body = f"""<section class="hero">
  <p class="mission"><strong>cirint</strong> {"致力于让算力和内存有限的电子设备也能在本地运行 AI。我们正在研究如何用 AI 开发嵌入式软件，让软件自动适配不同的芯片和外设，并在真实设备上验证它的表现。" if lang=="zh" else "is working to bring on-device AI to electronics with limited memory and computing power. We study how AI can develop embedded software, adapt it to different chips and peripherals, and test it on real devices."}</p>
</section>
<section id="how-it-works">
<h2>{"嵌入式软件工厂" if lang=="zh" else "The embedded software factory"}</h2>
<p>{"拿到一块新板，哪些驱动能复用，哪些需要改参数或重写？我们正在构建一条由 AI 辅助的流水线，从读取器件手册开始，逐项在实机上验证。" if lang=="zh" else "Which drivers can we reuse on a new board? Which need tuning or a rewrite? We’re building an AI-assisted workflow that starts with datasheets and checks each decision on real hardware."}</p>
{flow(lang, compact=True)}
<p class="cta"><a href="{url(lang,'research/')}#p1">{"探索十个工段" if lang=="zh" else "Explore all ten stages"} ↗</a></p>
<details><summary style="cursor:pointer;padding:12px 0">{"逐步查看适配过程" if lang=="zh" else "See each step"}</summary>{overview(lang)}</details>
  <p class="cta"><a href="{url(lang,'join/')}">{home['cta']} ↗</a></p>
</section>
<h2 class="label">{t[8]}</h2>
{post_list(lang, POSTS[:3])}
<p class="cta"><a href="{url(lang,'research/')}#notes">{L['all']} →</a></p>"""
        write(pre + "index.html", layout(lang, "", body, 0, "", d[0]))
        at(pre + "research/index.html")
        r = dict(PAGES["research"][lang],lead=("当芯片、内存或外设发生变化，软件需要改多少？我们研究如何复用已有的驱动，并在目标设备上验证每一次改动。" if lang=="zh" else "How much software needs to change when a chip, memory budget or peripheral changes? We study how to reuse drivers and verify each change on the target device."))
        body = f"""<section class="page-head"><h1>{r['title']}</h1><p class="lead">{r['lead']}</p></section>
{factory(lang)}<section id="notes"><h2 class="label">{d[19]}</h2>"""
        body+=post_list(lang,POSTS)
        body+='</section>'
        write(pre + "research/index.html", layout(lang, r["title"], body, 1, "research/", r["lead"]))

        for p in POSTS:
            c = p[lang]
            at(pre + f"research/{p['slug']}/index.html")
            body = f"""<article class="article">
  <a class="back" href="{url(lang, 'research/')}#notes">{L['back']}</a>
  <h1>{c['title']}</h1>
  <p class="meta"><time datetime="{p['date']}">{c['date']}</time></p>
  <p class="lead">{c['summary']}</p>
  {c['body'].replace('{line}',url(lang,'research/'))}
</article>"""
            write(pre + f"research/{p['slug']}/index.html",
                  layout(lang, c["title"], body, 1, f"research/{p['slug']}/", c["summary"]))

        at(pre + "join/index.html")
        j = PAGES["join"][lang]
        body = f"""<article class="article">
  <h1>{j['title']}</h1>
  <p class="lead">{j['lead']}</p>
  {j['body']}
</article>"""
        write(pre + "join/index.html", layout(lang, j["title"], body, 2, "join/", j["lead"]))

        at("404.html")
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
    import sys
    if len(sys.argv) == 3 and sys.argv[1] == "--relative":
        RELATIVE = True
        OUT = os.path.abspath(sys.argv[2])
        build()
        shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
        for f in ["favicon.svg"]:
            os.makedirs(os.path.dirname(os.path.join(OUT, f)) or OUT, exist_ok=True)
            shutil.copy(os.path.join(ROOT, f), os.path.join(OUT, f))
        print("built preview in", OUT)
    else:
        build()
        print("built")
