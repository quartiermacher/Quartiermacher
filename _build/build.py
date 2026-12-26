#!/usr/bin/env python3
"""Baut die statischen Seiten von quartiermacher.de.

Aufruf aus dem Repo-Stamm:  python3 _build/build.py
Inhalte stehen in _build/data.py. Jekyll ignoriert Ordner mit Unterstrich,
daher wird dieser Ordner nicht ausgeliefert.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(__file__))
from data import SITE, REGIONS, EVENTS, EVENT_PAGES, PAGES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape


def rel(depth, path):
    # Startseite immer als Verzeichnis verlinken (nicht /index.html), sonst meldet GSC ein Duplikat
    if path.startswith("index.html"):
        path = path[len("index.html"):]
        return ("../" * depth or "./") + path
    return ("../" * depth) + path


LOGO = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="var(--rock)"/>'
        '<path d="M6 25 L13 11 L17 17 L21 9 L27 25Z" fill="#f3d3cc"/>'
        '<path d="M16 26 C11 24 21 22 16 20 C11 18 20 16 16 14" fill="none" stroke="var(--red)" stroke-width="2.2" stroke-linecap="round"/></svg>')


def head(depth, title, desc, path, ld, noindex=False, og_type="website"):
    url = SITE["url"] + path
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Quartiermacher">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE['url']}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{rel(depth, 'favicon.svg')}" type="image/svg+xml">
<link rel="preload" href="{rel(depth, 'fonts/source-sans-3.woff')}" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{rel(depth, 'styles.css')}">
{lds}</head>
<body>
<a class="skip" href="#main">Zum Inhalt</a>
<nav class="top"><a class="logo" href="{rel(depth, 'index.html')}">{LOGO}<span>Quartiermacher</span></a><span class="links"><a href="{rel(depth, 'index.html#regionen')}">Regionen</a><a href="{rel(depth, 'index.html#events')}">Events</a><a href="{rel(depth, 'methodik.html')}">So prüfen wir</a></span></nav>
"""


def foot(depth, stand):
    return f"""<footer class="band"><div class="wrap cols">
  <div><span class="flogo">{LOGO}<b>Quartiermacher</b></span><p class="fsoft">Unabhängiger Vergleich von Sporthotels in den Alpen. Stand dieser Seite: {stand}. Vermittlungslinks werden gekennzeichnet.</p></div>
  <div class="flinks"><a href="{rel(depth, 'index.html#regionen')}">Regionen</a><a href="{rel(depth, 'methodik.html')}">So prüfen wir</a><a href="{rel(depth, 'ueber-uns.html')}">Über uns</a><a href="{rel(depth, 'impressum.html')}">Impressum</a><a href="{rel(depth, 'impressum.html#datenschutz')}">Datenschutz</a></div>
</div></footer>
</body>
</html>
"""


def crumbs(depth, items):
    parts = []
    for name, href in items:
        parts.append(f'<a href="{rel(depth, href)}">{E(name)}</a>' if href else f'<span aria-current="page">{E(name)}</span>')
    return '<nav class="crumbs" aria-label="Brotkrumen">' + '<span class="sep">/</span>'.join(parts) + '</nav>'


def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": SITE["url"] + "/" + h.replace("index.html", "")} if h else {})}
        for i, (n, h) in enumerate(items)]}


def pass_chart(passes):
    """Horizontale Höhenleiste der Pässe als SVG (Höhe in m)."""
    passes = sorted(passes, key=lambda p: -p["m"])
    mn = min(p["m"] for p in passes)
    lo = min(1000, (mn // 100) * 100 - 100)
    hi = max(p["m"] for p in passes) + 150
    step = 500 if hi - lo > 1200 else 200
    row, w0, w = 34, 150, 560
    h = row * len(passes) + 30
    out = [f'<svg class="chart" viewBox="0 0 {w0 + w + 70} {h}" role="img" aria-label="Passhöhen in Metern">']
    for t in range(((lo + step - 1) // step) * step, hi, step):
        x = w0 + (t - lo) / (hi - lo) * w
        out.append(f'<line x1="{x:.0f}" y1="0" x2="{x:.0f}" y2="{h - 22}" class="grid"/><text x="{x:.0f}" y="{h - 6}" class="tick" text-anchor="middle">{t:,} m</text>'.replace(",", "."))
    for i, p in enumerate(passes):
        y = i * row + 6
        bw = (p["m"] - lo) / (hi - lo) * w
        out.append(f'<text x="{w0 - 10}" y="{y + 16}" class="lbl" text-anchor="end">{E(p["name"])}</text>'
                   f'<rect x="{w0}" y="{y}" width="{bw:.0f}" height="22" rx="4" class="bar"/>'
                   f'<text x="{w0 + bw + 8:.0f}" y="{y + 16}" class="val">{p["m"]:,} m</text>'.replace(",", "."))
    out.append('</svg>')
    return "".join(out)


def mark_names(names, common):
    return ", ".join(f"<mark>{E(n)}</mark>" if n in common else E(n) for n in names)


def region_page(r):
    depth = 1
    path = f"/regionen/{r['slug']}.html"
    items = [("Startseite", "index.html"), ("Regionen", "index.html#regionen"), (r["short"], None)]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in r["faq"]]}
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": r["h1"], "description": r["desc"],
              "inLanguage": "de", "datePublished": r["published"], "dateModified": r["modified"],
              "author": {"@type": "Organization", "name": "Quartiermacher", "url": SITE["url"]},
              "publisher": {"@type": "Organization", "name": "Quartiermacher", "url": SITE["url"]},
              "mainEntityOfPage": SITE["url"] + path,
              "about": {"@type": "Place", "name": r["short"]}}
    list_ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Von KI-Assistenten genannte Rennradhotels: {r['short']}",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Hotel", "name": h["name"],
                                    **({"address": {"@type": "PostalAddress", "addressLocality": h["ort"], "addressCountry": r.get("land", "IT")}} if h.get("ort") else {})}}
                                   for i, h in enumerate(r["hotels"])]}
    o = [head(depth, r["title"], r["desc"], path, [art_ld, crumbs_ld(items), faq_ld, list_ld], og_type="article")]
    o.append(f'<main id="main">\n<header class="band lead"><div class="wrap">{crumbs(depth, items)}')
    o.append(f'<h1>{E(r["h1"])}</h1><p class="answer">{r["answer"]}</p>')
    o.append('<dl class="glance">' + "".join(f'<div><dt>{E(k)}</dt><dd>{v}</dd></div>' for k, v in r["glance"]) + '</dl>')
    o.append(f'<p class="stamp">Messung {E(r["measured"])} · Stand der Seite {E(r["stand"])} · <a href="../methodik.html">So messen wir</a></p></div></header>')

    # KI-Empfehlungen
    o.append('<section class="band"><div class="wrap"><h2>Was ChatGPT, Gemini und Perplexity empfehlen</h2>'
             '<p>Rot markiert sind Häuser, die alle drei KIs bei derselben Frage nennen. Reihenfolge wie in den Antworten.</p><div class="ki">')
    for q in r["questions"]:
        common = set(q["ChatGPT"]) & set(q["Gemini"]) & set(q["Perplexity"])
        o.append(f'<article class="q"><h3>„{E(q["q"])}“</h3><p class="qd">{E(q["date"])}</p>')
        for ai in ("ChatGPT", "Gemini", "Perplexity"):
            o.append(f'<div class="row"><b>{ai}</b><span>{mark_names(q[ai], common)}</span></div>')
        o.append('</article>')
    o.append(f'</div><p class="note">{r["ki_note"]}</p></div></section>')

    # Pässe
    o.append('<section class="band alt"><div class="wrap"><h2>Pässe in Reichweite</h2>'
             f'<p>{r["pass_intro"]}</p>{pass_chart(r["passes"])}'
             f'<p class="note">{E(r.get("pass_src", "Passhöhen: Wikipedia, Liste der Alpenpässe, abgerufen am 17.12.2026."))}</p></div></section>')

    # Vergleich
    o.append('<section class="band"><div class="wrap"><h2>Die Häuser im Vergleich</h2>'
             '<p>Ausstattung übernehmen wir erst, wenn das Haus sie selbst belegt. Bis dahin steht hier „wird geprüft“.</p>'
             '<div class="scroll"><table class="stack"><thead><tr><th>Haus</th><th>Ort</th><th>Von KIs genannt</th><th>Radkeller</th><th>Werkstatt</th><th>Geführte Touren</th><th>Quelle, Stand</th></tr></thead><tbody>')
    for h in r["hotels"]:
        cells = [f'<b>{E(h["name"])}</b>', E(h.get("ort", "")), E(h["ki"]), E(h.get("keller", "wird geprüft")),
                 E(h.get("werkstatt", "wird geprüft")), E(h.get("touren", "wird geprüft")), E(h.get("quelle", ""))]
        labels = ["Haus", "Ort", "Von KIs genannt", "Radkeller", "Werkstatt", "Geführte Touren", "Quelle, Stand"]
        o.append("<tr>" + "".join(f'<td data-l="{l}">{c}</td>' for l, c in zip(labels, cells)) + "</tr>")
    o.append('</tbody></table></div></div></section>')

    # FAQ
    o.append('<section class="band alt"><div class="wrap"><h2>Fragen und Antworten</h2><div class="faq">')
    for q, a in r["faq"]:
        o.append(f'<details open><summary>{E(q)}</summary><p>{a}</p></details>')
    o.append('</div></div></section>')

    # Weiter
    o.append('<section class="band"><div class="wrap"><h2>Weitere Regionen</h2><div class="grid">')
    for other in REGIONS:
        if other["slug"] != r["slug"]:
            o.append(f'<a class="card live" href="{other["slug"]}.html"><h3>{E(other["short"])}</h3><span>{E(other["teaser"])}</span><span class="st">Ansehen →</span></a>')
    o.append('</div></div></section></main>')
    o.append(foot(depth, r["stand"]))
    return "".join(o)


def event_page(ev):
    depth = 1
    path = f"/events/{ev['slug']}.html"
    items = [("Startseite", "index.html"), ("Events", "index.html#events"), (ev["name"], None)]
    x = ev["event_ld"]
    event_ld = {"@context": "https://schema.org", "@type": "SportsEvent", "name": f"{ev['name']} 2027", "sport": "Radsport",
                "startDate": x["startDate"], "eventStatus": "https://schema.org/EventScheduled",
                "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
                "location": {"@type": "Place", "name": x["location"],
                             "address": {"@type": "PostalAddress", "addressLocality": x["location"], "addressRegion": x["region"], "addressCountry": x["country"]}},
                "organizer": {"@type": "Organization", "name": x["organizer"], "url": x["organizer_url"]}}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in ev["faq"]]}
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": ev["h1"], "description": ev["desc"],
              "inLanguage": "de", "datePublished": ev["published"], "dateModified": ev["modified"],
              "author": {"@type": "Organization", "name": "Quartiermacher", "url": SITE["url"]},
              "publisher": {"@type": "Organization", "name": "Quartiermacher", "url": SITE["url"]},
              "mainEntityOfPage": SITE["url"] + path, "about": {"@type": "SportsEvent", "name": f"{ev['name']} 2027"}}
    o = [head(depth, ev["title"], ev["desc"], path, [art_ld, event_ld, crumbs_ld(items), faq_ld], og_type="article")]
    o.append(f'<main id="main">\n<header class="band lead"><div class="wrap">{crumbs(depth, items)}')
    o.append(f'<h1>{E(ev["h1"])}</h1><p class="answer">{ev["answer"]}</p>')
    o.append('<dl class="glance">' + "".join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in ev["glance"]) + '</dl>')
    o.append(f'<p class="stamp">Stand {E(ev["stand"])} · KI-Messung 17.12.2026 · <a href="../methodik.html">So prüfen wir</a></p></div></header>')

    # Termine und Fristen
    o.append('<section class="band"><div class="wrap"><h2>Termine und Fristen</h2>'
             '<p>Aus den offiziellen Seiten des Veranstalters. Was für 2027 noch nicht veröffentlicht ist, kennzeichnen wir mit dem Vorjahr.</p>'
             '<div class="scroll"><table class="stack"><thead><tr><th>Wann</th><th>Was</th><th>Quelle</th></tr></thead><tbody>')
    for d, what, src in ev["dates"]:
        o.append(f'<tr><td data-l="Wann"><b>{E(d)}</b></td><td data-l="Was">{E(what)}</td><td data-l="Quelle">{E(src)}</td></tr>')
    o.append('</tbody></table></div>')
    if ev.get("steps"):
        o.append(f'<h3 id="anmeldung">{E(ev["steps_h"])}</h3><ol class="howto">' + "".join(f'<li><b>{E(t)}</b> {E(x)}</li>' for t, x in ev["steps"]) + '</ol>')
        if ev.get("steps_note"):
            o.append(f'<p class="note">{E(ev["steps_note"])}</p>')
    o.append('</div></section>')

    # Wo übernachten
    o.append('<section class="band alt"><div class="wrap"><h2>Wo übernachten: die Orte nach Lage</h2><div class="steps">')
    for place, txt in ev["stay"]:
        o.append(f'<div><h3>{E(place)}</h3><p>{E(txt)}</p></div>')
    o.append(f'</div><p class="note">{E(ev["stay_note"])}</p></div></section>')

    # KI
    k = ev["ki"]
    o.append('<section class="band"><div class="wrap"><h2>Was ChatGPT, Gemini und Perplexity empfehlen</h2><div class="ki">'
             f'<article class="q"><h3>„{E(k["q"])}“</h3><p class="qd">{E(k["date"])}</p>')
    for ai in ("ChatGPT", "Gemini", "Perplexity"):
        o.append(f'<div class="row"><b>{ai}</b><span>{E(k[ai])}</span></div>')
    o.append(f'</article></div><p class="note">{E(ev["ki_note"])} Je Frage ein neuer Chat ohne Verlauf.</p></div></section>')

    # Häuser
    o.append('<section class="band alt"><div class="wrap"><h2>Die genannten Häuser im Vergleich</h2>'
             '<p>Nur Belegtes: Lage, Radangebot und Startplatz-Angebote mit Quelle. Was noch fehlt, steht als „wird geprüft“.</p>'
             '<div class="scroll"><table class="stack"><thead><tr><th>Haus</th><th>Ort</th><th>Von KIs genannt</th><th>Lage</th><th>Fürs Rad</th><th>Startplatz-Angebot</th><th>Quelle, Stand</th></tr></thead><tbody>')
    labels = ["Haus", "Ort", "Von KIs genannt", "Lage", "Fürs Rad", "Startplatz-Angebot", "Quelle, Stand"]
    for h in ev["hotels"]:
        cells = [f'<b>{E(h["name"])}</b>', E(h.get("ort", "")), E(h["ki"]), E(h.get("lage", "wird geprüft")),
                 E(h.get("rad", "wird geprüft")), E(h.get("start", "wird geprüft")), E(h.get("quelle", ""))]
        o.append("<tr>" + "".join(f'<td data-l="{l}">{c}</td>' for l, c in zip(labels, cells)) + "</tr>")
    o.append(f'</tbody></table></div><p class="note">{E(ev["hotel_note"])}</p></div></section>')

    # Strecke
    o.append('<section class="band"><div class="wrap"><h2>Die Strecke</h2>'
             f'<p>{E(ev["route_intro"])}</p>{pass_chart(ev["passes"])}<p class="note">{E(ev["pass_src"])}</p></div></section>')

    # FAQ
    o.append('<section class="band alt"><div class="wrap"><h2>Fragen und Antworten</h2><div class="faq">')
    for q, a in ev["faq"]:
        o.append(f'<details open><summary>{E(q)}</summary><p>{a}</p></details>')
    o.append('</div></div></section>')

    # Quellen
    o.append('<section class="band"><div class="wrap prose"><h2>Quellen</h2><ul>')
    for t, u in ev["sources"]:
        o.append(f'<li><a href="{E(u)}" rel="nofollow noopener">{E(t)}</a></li>')
    o.append('</ul></div></section>')

    o.append('<section class="band alt"><div class="wrap"><h2>Weitere Events</h2><div class="grid">')
    for other in EVENT_PAGES:
        if other["slug"] != ev["slug"]:
            o.append(f'<a class="card live" href="{other["slug"]}.html"><h3>{E(other["name"])}</h3><span>{E(other["teaser"])}</span><span class="st">Ansehen →</span></a>')
    o.append('</div></div></section></main>')
    o.append(foot(depth, ev["stand"]))
    return "".join(o)


def index_page():
    p = PAGES["index"]
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Quartiermacher", "url": SITE["url"] + "/",
               "inLanguage": "de", "description": p["desc"]}
    org_ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Quartiermacher", "url": SITE["url"] + "/",
              "logo": SITE["url"] + "/favicon.svg", "description": "Unabhängige Fachseite für Rennrad- und Triathlonhotels in den Alpen."}
    o = [head(0, p["title"], p["desc"], "/", [site_ld, org_ld])]
    o.append('<main id="main"><header class="band hero"><div>')
    h1 = E(p["h1"]).replace("Rennrad und Triathlon", '<span class="accent">Rennrad und Triathlon</span>')
    o.append(f'<p class="kicker">Rennrad und Triathlon · Alpen</p><h1>{h1}</h1><p class="answer">{p["lead"]}</p>')
    o.append('<div class="cta"><a class="btn" href="#regionen">Regionen ansehen</a><a class="btn ghost" href="#events">Quartiere für Events</a></div>')
    o.append('<div class="facts">' + "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in p["facts"]) + '</div></div>')
    o.append(p["hero_svg"] + '</header>')
    o.append('<section class="band" id="regionen"><div class="wrap"><h2>Regionen für Rennrad und Triathlon</h2>'
             '<p>Je Region: was die KI-Assistenten empfehlen, die Pässe in Reichweite und die Häuser mit belegter Radausstattung im Vergleich.</p><div class="grid">')
    for r in REGIONS:
        o.append(f'<a class="card live" href="regionen/{r["slug"]}.html"><h3>{E(r["short"])}</h3><span>{E(r["teaser"])}</span><span class="st">Ansehen →</span></a>')
    for name, teaser in p["regions_soon"]:
        o.append(f'<div class="card"><h3>{E(name)}</h3><span>{E(teaser)}</span><span class="st">In Arbeit</span></div>')
    o.append('</div></div></section>')
    o.append('<section class="band alt" id="events"><div class="wrap"><h2>Quartiere für Sportevents</h2>'
             '<p>Für Teilnehmer: Unterkünfte nach Abstand zum Start, Anreise am Vortag und Pakete mit Startplatz, wo es sie gibt.</p><div class="grid">')
    for ev in EVENTS:
        if ev.get("slug"):
            o.append(f'<a class="card live" href="events/{ev["slug"]}.html"><h3>{E(ev["name"])}</h3><span>{E(ev["ort"])}</span><span class="st">Ansehen →</span></a>')
        else:
            o.append(f'<div class="card plain"><h3>{E(ev["name"])}</h3><span>{E(ev["ort"])}</span><span class="st">In Arbeit</span></div>')
    o.append('</div></div></section>')
    o.append('<section class="band"><div class="wrap"><h2>Unabhängig, belegt, regelmäßig gemessen</h2><div class="steps">')
    for a, b in p["principles"]:
        o.append(f'<div><h3>{E(a)}</h3><p>{b}</p></div>')
    o.append('</div><p class="more"><a href="methodik.html">So prüfen und messen wir →</a></p></div></section></main>')
    o.append(foot(0, p["stand"]))
    return "".join(o)


def methodik_page():
    p = PAGES["methodik"]
    items = [("Startseite", "index.html"), ("So prüfen wir", None)]
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "name": p["h1"], "description": p["desc"],
          "url": SITE["url"] + "/methodik.html", "dateModified": p["modified"]}
    o = [head(0, p["title"], p["desc"], "/methodik.html", [ld, crumbs_ld(items)])]
    o.append(f'<main id="main"><header class="band lead"><div class="wrap">{crumbs(0, items)}<h1>{E(p["h1"])}</h1><p class="answer">{p["lead"]}</p></div></header>')
    o.append('<section class="band"><div class="wrap prose">' + p["body"] + '</div></section></main>')
    o.append(foot(0, p["stand"]))
    return "".join(o)


def about_page():
    p = PAGES["ueber-uns"]
    items = [("Startseite", "index.html"), ("Über uns", None)]
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "name": p["h1"], "description": p["desc"],
          "url": SITE["url"] + "/ueber-uns.html", "dateModified": p["modified"],
          "mainEntity": {"@type": "Organization", "name": "Quartiermacher", "url": SITE["url"] + "/",
                         "founder": {"@type": "Person", "name": "Simon"}}}
    o = [head(0, p["title"], p["desc"], "/ueber-uns.html", [ld, crumbs_ld(items)])]
    o.append(f'<main id="main"><header class="band lead"><div class="wrap">{crumbs(0, items)}<h1>{E(p["h1"])}</h1></div></header>')
    o.append('<section class="band"><div class="wrap prose">' + p["body"] + '</div></section></main>')
    o.append(foot(0, p["stand"]))
    return "".join(o)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    content = re.sub(r"\n{3,}", "\n\n", content)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("geschrieben", path)


def sitemap():
    urls = [("/", PAGES["index"]["modified"]), ("/methodik.html", PAGES["methodik"]["modified"]), ("/ueber-uns.html", PAGES["ueber-uns"]["modified"])]
    urls += [(f"/regionen/{r['slug']}.html", r["modified"]) for r in REGIONS]
    urls += [(f"/events/{e['slug']}.html", e["modified"]) for e in EVENT_PAGES]
    body = "".join(f"  <url><loc>{SITE['url']}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')


def llms():
    lines = ["# Quartiermacher", "",
             "> Unabhängige deutschsprachige Fachseite für Rennrad- und Triathlonhotels in den Alpen. "
             "Jede Hotelangabe mit Quelle und Stand-Datum; dazu eigene, datierte Messungen, welche Hotels ChatGPT, Gemini und Perplexity "
             "bei typischen Gästefragen empfehlen. Auswahl und Reihenfolge sind nicht käuflich.", "",
             "## Regionen"]
    lines += [f"- [{r['h1']}]({SITE['url']}/regionen/{r['slug']}.html): {re.sub('<[^>]+>', '', r['answer'])}" for r in REGIONS]
    lines += ["", "## Events"]
    lines += [f"- [{e['h1']}]({SITE['url']}/events/{e['slug']}.html): {re.sub('<[^>]+>', '', e['answer'])}" for e in EVENT_PAGES]
    lines += ["", "## Methodik", f"- [So prüfen und messen wir]({SITE['url']}/methodik.html): Faktenprüfung, Messverfahren über drei KI-Assistenten, Unabhängigkeit.",
             f"- [Warum es Quartiermacher gibt]({SITE['url']}/ueber-uns.html): Wer dahinter steht und warum es einen unabhängigen Vergleich von Sporthotels braucht.", ""]
    write("llms.txt", "\n".join(lines))


if __name__ == "__main__":
    write("index.html", index_page())
    write("methodik.html", methodik_page())
    write("ueber-uns.html", about_page())
    for r in REGIONS:
        write(f"regionen/{r['slug']}.html", region_page(r))
    for ev in EVENT_PAGES:
        write(f"events/{ev['slug']}.html", event_page(ev))
    sitemap()
    llms()
