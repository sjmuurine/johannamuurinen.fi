#!/usr/bin/env python3
"""Rakentaa blogin sivut johannamuurinen.fi-sivustolle.

Lähteet: _blogi/<tunnus>.html (alussa kommentissa otsikko, päiväys ym., sen jälkeen kirjoituksen HTML).
Tulos:   blogi/index.html (lista), blogi/<tunnus>/index.html (kirjoitukset)
         ja etusivun (index.html) blogi-nosto merkkien BLOGINOSTO välissä.

Ulkoasu (tyylit, logo, ylävalikko, alatunniste) kopioidaan etusivulta, joten blogi
näyttää aina samalta kuin muu sivusto. Aja aina, kun etusivun ulkoasu tai blogi muuttuu:
    python3 _blogi/rakenna.py
"""
import html, json, pathlib, re, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_blogi"
SITE = "https://johannamuurinen.fi"
FI_MONTHS = None


def fi_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d}.{m}.{y}"


def read_posts():
    posts = []
    for f in sorted(SRC.glob("*.html")):
        text = f.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(.*?)-->\s*", text, re.S)
        meta = {}
        for line in m.group(1).strip().splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        meta["slug"] = f.stem
        meta["body"] = text[m.end():]
        words = len(re.sub(r"<[^>]+>", " ", meta["body"].split('class="article__sources-title"')[0]).split())
        meta["minutes"] = max(1, round(words / 150))
        posts.append(meta)
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


def chrome():
    """Takes the shared parts of the front page: styles, logo symbols, header and footer."""
    h = (ROOT / "index.html").read_text(encoding="utf-8")
    styles = "".join(re.findall(r"<style[^>]*>.*?</style>", h, re.S))
    symbols = re.search(r'<svg width="0".*?</svg>', h, re.S).group(0)
    header = re.search(r'<header class="top">.*?</header>', h, re.S).group(0)
    footer = re.search(r'<footer class="foot">.*?</footer>', h, re.S).group(0)
    return h, styles, symbols, header, footer


def localise(styles, header, footer, root):
    styles = styles.replace('url("fonts/', f'url("{root}fonts/')
    # Header links go back to the front page's views; Blogi points to the blog list.
    header = re.sub(r'href="#([a-z-]+)" data-view="[a-z-]+"( data-anchor="[a-z-]+")?', lambda m: f'href="{root}#{m.group(1)}"', header)
    header = header.replace(f'href="{root}#blogi"', f'href="{root}blogi/" aria-current="page"')
    header = re.sub(r'href="blogi/"[^>]*>Blogi', f'href="{root}blogi/" aria-current="page">Blogi', header)
    header = header.replace(f'href="{root}#etusivu"', f'href="{root}"')
    header = header.replace('aria-current="true">FI', '>FI')
    return styles, header, footer


def page(title, description, url, og_type, image, root, body, extra_head=""):
    h, styles, symbols, header, footer = chrome()
    styles, header, footer = localise(styles, header, footer, root)
    e = html.escape
    return f"""<!doctype html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fi_FI">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{SITE}/{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{extra_head}{styles}
</head>
<body>
{symbols}

<div class="site" id="site" lang="fi" data-world="blogi">

{header}

<main>
{body}
</main>

{footer}

</div>
<script>
(function () {{
  // Copy-link button for sharing (e.g. Instagram, WhatsApp).
  document.querySelectorAll('[data-copy]').forEach(function (b) {{
    b.addEventListener('click', function () {{
      var url = b.getAttribute('data-copy'), done = function () {{ b.textContent = 'Linkki kopioitu ✓'; setTimeout(function () {{ b.textContent = 'Kopioi linkki'; }}, 2500); }};
      if (navigator.clipboard && navigator.clipboard.writeText) {{ navigator.clipboard.writeText(url).then(done, function () {{ window.prompt('Kopioi linkki:', url); }}); }}
      else {{ window.prompt('Kopioi linkki:', url); }}
    }});
  }});
}})();
</script>
<!-- Simple Analytics: no cookies, no personal data. -->
<script async src="https://scripts.simpleanalyticscdn.com/latest.js"></script>
<noscript><img src="https://queue.simpleanalyticscdn.com/noscript.gif" alt="" referrerpolicy="no-referrer-when-downgrade"></noscript>
</body>
</html>
"""


def share_links(p, url):
    q = urllib.parse.quote
    text = p["title"]
    links = [
        ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={q(url, safe='')}"),
        ("Threads", f"https://www.threads.net/intent/post?text={q(text + ' ' + url, safe='')}"),
        ("Bluesky", f"https://bsky.app/intent/compose?text={q(text + ' ' + url, safe='')}"),
        ("LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={q(url, safe='')}"),
    ]
    a = " · ".join(f'<a href="{html.escape(h)}" target="_blank" rel="noopener">{n}</a>' for n, h in links)
    return f'<p class="share">Jaa kirjoitus: {a} <button class="copy" type="button" data-copy="{url}">Kopioi linkki</button></p>'


def build():
    posts = read_posts()
    out = ROOT / "blogi"
    e = html.escape

    for i, p in enumerate(posts):
        root = "../../"
        url = f"{SITE}/blogi/{p['slug']}/"
        body = p["body"].replace("{{root}}", root)
        if p.get("image"):
            hero = f"""  <section class="hero on-deep">
    <div class="wrap hero__in">
      <div class="stack stack--lg">
        <p class="eyebrow"><a href="{root}blogi/">Blogi</a> · <time datetime="{p['date']}">{fi_date(p['date'])}</time></p>
        <h1>{e(p['title'])}</h1>
        <p class="byline">Johanna Muurinen · lukuaika noin {p['minutes']} min</p>
      </div>
      <figure class="hero__fig"><img class="hero__img" src="{root}{p['image']}" width="{p.get('image_width', '1600')}" height="{p.get('image_height', '1147')}" alt="{e(p.get('image_alt', ''))}"><figcaption>{e(p.get('image_caption', ''))}</figcaption></figure>
    </div>
  </section>"""
        else:
            hero = f"""  <section class="hero on-deep">
    <div class="wrap hero__solo stack stack--lg">
      <p class="eyebrow"><a href="{root}blogi/">Blogi</a> · <time datetime="{p['date']}">{fi_date(p['date'])}</time></p>
      <h1>{e(p['title'])}</h1>
      <p class="byline">Johanna Muurinen · lukuaika noin {p['minutes']} min</p>
    </div>
  </section>"""
        nav = []
        if i + 1 < len(posts):
            o = posts[i + 1]
            nav.append(f'<a class="postnav__prev" href="{root}blogi/{o["slug"]}/"><span>Edellinen kirjoitus</span>{e(o["title"])}</a>')
        if i > 0:
            o = posts[i - 1]
            nav.append(f'<a class="postnav__next" href="{root}blogi/{o["slug"]}/"><span>Seuraava kirjoitus</span>{e(o["title"])}</a>')
        postnav = f'<nav class="postnav" aria-label="Muut kirjoitukset">{"".join(nav)}</nav>' if nav else ""
        body_html = f"""{hero}

  <section class="band">
    <div class="wrap">
      <article class="article">
{body}
        <div class="article__end">
          {share_links(p, url)}
          {postnav}
          <p><a class="textlink" href="{root}blogi/">← Kaikki kirjoitukset</a></p>
        </div>
      </article>
    </div>
  </section>

  <section class="band band--deep on-deep">
    <div class="wrap stack">
      <h2>Haluan viedä tutkitun tiedon sinne, missä päätökset tehdään.</h2>
      <div class="actions"><a class="btn" href="{root}#mukaan">Tule mukaan</a> <a class="btn btn--ghost" href="{root}#kantani">Lue kantani</a></div>
    </div>
  </section>"""
        d = out / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(f"{p['title']} · Johanna Muurinen", p["description"], url, "article", p["share_image"], root, body_html,
                                          f'<meta property="article:published_time" content="{p["date"]}">\n'), encoding="utf-8")

    # Blog list
    root = "../"
    items = "\n".join(f"""        <li>
          <p class="media__meta"><time datetime="{p['date']}">{fi_date(p['date'])}</time> · lukuaika noin {p['minutes']} min</p>
          <h3><a href="{root}blogi/{p['slug']}/">{e(p['title'])}</a></h3>
          <p>{e(p['summary'])}</p>
        </li>""" for p in posts)
    list_body = f"""  <section class="hero on-deep">
    <div class="wrap hero__in">
      <div class="stack stack--lg">
        <p class="eyebrow">Blogi</p>
        <h1>Tutkittua tietoa päätösten tueksi</h1>
        <p class="lead">Kirjoitan tutkimuksesta, ympäristöstä ja politiikasta: mitä tiede tietää ja miten se näkyisi päätöksissä.</p>
      </div>
      <svg class="logo logo--nega hero__logo" viewBox="0 0 316.26 98.51" role="img" aria-label="Vihreät, De Gröna, The Greens"><use href="#logo-nega"/></svg>
    </div>
  </section>

  <section class="band">
    <div class="wrap split">
      <h2>Kirjoitukset</h2>
      <ul class="media">
{items}
      </ul>
    </div>
  </section>"""
    (out / "index.html").write_text(page("Blogi · Johanna Muurinen", "Johanna Muurinen kirjoittaa tutkimuksesta, ympäristöstä ja politiikasta.", f"{SITE}/blogi/", "website", "kuvat/jakokuva.jpg", root, list_body), encoding="utf-8")

    # Front page teaser (newest post)
    p = posts[0]
    idx = ROOT / "index.html"
    h = idx.read_text(encoding="utf-8")
    teaser = f"""<!-- BLOGINOSTO: rakenna.py päivittää tämän -->
        <li>
          <p class="media__meta"><time datetime="{p['date']}">{fi_date(p['date'])}</time> · Uusin kirjoitus</p>
          <h3><a href="blogi/{p['slug']}/">{e(p['title'])}</a></h3>
          <p>{e(p['summary'])}</p>
        </li>
        <!-- /BLOGINOSTO -->"""
    h = re.sub(r"<!-- BLOGINOSTO.*?<!-- /BLOGINOSTO -->", teaser, h, flags=re.S)
    idx.write_text(h, encoding="utf-8")
    print("Rakennettu:", ", ".join(p["slug"] for p in posts))


if __name__ == "__main__":
    build()
