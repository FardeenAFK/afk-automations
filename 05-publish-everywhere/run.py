"""Publish everywhere: one article in, a page per language, a sitemap, search-engine pings and social posts out.

Run:  python3 run.py            (reads sample/article.md, writes out/site/ and out/social/)

Translation is a plug-in point. The demo marks each paragraph with its language code so it runs with no account
or key; swap translate() for a real translation service to go live.
"""
import html, json, os, re
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SITE = "https://news.example.com"
LANGS = ["en", "it", "es", "fr", "de", "pt", "tr", "ja"]


def translate(text, lang):
    return text if lang == "en" else f"[{lang}] {text}"


def main():
    raw = open(os.path.join(HERE, "sample", "article.md"), encoding="utf-8").read().strip()
    title, *paras = [p.strip() for p in raw.split("\n\n")]
    title = title.lstrip("# ")
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    urls = {lang: f"{SITE}/{lang}/{slug}/" for lang in LANGS}
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in urls.items())
    for lang in LANGS:
        folder = os.path.join(OUT, "site", lang, slug)
        os.makedirs(folder, exist_ok=True)
        t, body = translate(title, lang), [translate(p, lang) for p in paras]
        page = (f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>{html.escape(t)}</title>'
                f'<meta name="description" content="{html.escape(body[0][:150])}"><link rel="canonical" href="{urls[lang]}">{alt}'
                f"<h1>{html.escape(t)}</h1>" + "".join(f"<p>{html.escape(p)}</p>" for p in body) + "</html>")
        open(os.path.join(folder, "index.html"), "w", encoding="utf-8").write(page)
    today = date.today().isoformat()
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
               + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls.values()) + "</urlset>")
    open(os.path.join(OUT, "site", "sitemap.xml"), "w").write(sitemap)
    # the request a search engine's "new page" endpoint expects (IndexNow format); saved, not sent, in the demo
    json.dump({"host": SITE.split("//")[1], "urlList": list(urls.values())}, open(os.path.join(OUT, "indexnow.json"), "w"), indent=2)
    os.makedirs(os.path.join(OUT, "social"), exist_ok=True)
    first = paras[0]
    posts = {"x.txt": (title + " " + urls["en"])[:280], "linkedin.txt": f"{title}\n\n{first}\n\nRead it: {urls['en']}",
             "telegram.txt": f"{title}\n{urls['en']}"}
    for name, text in posts.items():
        open(os.path.join(OUT, "social", name), "w", encoding="utf-8").write(text + "\n")
    print(f"1 article -> {len(LANGS)} language pages, 1 sitemap, 1 search ping, {len(posts)} social posts. See {OUT}")


if __name__ == "__main__":
    main()
