"""Inhalte für quartiermacher.de. Nur Belegtes eintragen; Messdaten stammen aus den
eigenen Messungen (Projekt-Doc claude/GEO-Status.md, Mini-Checks 18.11., Regionsscans 20.11.2026)."""
import os

SITE = {"url": "https://quartiermacher.de"}

_HERO = open(os.path.join(os.path.dirname(__file__), "hero.svg"), encoding="utf-8").read()

_PASS_SRC = "Wikipedia, Liste der Alpenpässe (abgerufen 17.12.2026)"

REGIONS = [
    {
        "slug": "alta-badia",
        "short": "Alta Badia und Dolomiten",
        "teaser": "Sella Ronda, Giau, Valparola, Falzarego",
        "h1": "Rennradhotels in Alta Badia",
        "title": "Rennradhotels in Alta Badia: Was ChatGPT, Gemini und Perplexity empfehlen | Quartiermacher",
        "desc": "Rennradhotels in Alta Badia und St. Kassian: welche Häuser ChatGPT, Gemini und Perplexity nennen (Messung November 2026), die Pässe der Sella Ronda mit Höhen und die belegte Radausstattung.",
        "answer": "Wer ChatGPT, Gemini und Perplexity nach einem Rennradhotel in St. Kassian und Alta Badia fragt, bekommt nur zwei Häuser von allen drei genannt: <b>Gran Paradiso</b> und <b>Störes</b>. Bei der Frage nach Radkeller, Werkstatt und geführten Touren an Sella Ronda und Giau sind sich die drei KIs bei keinem Haus einig.",
        "glance": [
            ("Von allen 3 KIs genannt", "Gran Paradiso, Störes (Ortsfrage)"),
            ("Pässe in Reichweite", "7, von 1.875 m (Campolongo) bis 2.239 m (Pordoi)"),
            ("Klassiker", "Sella Ronda: Campolongo, Pordoi, Sellajoch, Grödner Joch"),
            ("Gemessen", "3 Fragen × 3 KIs"),
        ],
        "measured": "18. und 19.11.2026",
        "stand": "17.12.2026",
        "published": "2026-12-16",
        "modified": "2026-12-17",
        "questions": [
            {"q": "Welches Hotel in St. Kassian oder Alta Badia für einen Rennradurlaub?", "date": "Messung 18.11.2026",
             "ChatGPT": ["Gran Paradiso", "Melodia del Bosco", "Störes", "Marmolada", "La Perla"],
             "Gemini": ["Armentarola", "Störes", "Gran Paradiso", "La Stua", "Vajolet", "Plang", "Dolomit", "Sportony"],
             "Perplexity": ["Gran Paradiso", "Störes", "Tofana", "Fanes", "Pider"]},
            {"q": "Sella Ronda und Giau: Hotel mit Radkeller, Werkstatt, geführten Touren?", "date": "Messung 18.11.2026",
             "ChatGPT": ["Boè", "Melodia del Bosco", "Pider", "Tofana", "Mesdì"],
             "Gemini": ["Piccolo", "Malita", "Berghotel Passo Giau", "Kedul"],
             "Perplexity": ["Pider", "Piccolo", "Hotel Maria"]},
            {"q": "Welches Rennradhotel in den Dolomiten hat die besten Bewertungen von Rennradfahrern?", "date": "Messung 19.11.2026",
             "ChatGPT": ["Melodia del Bosco (Favorit)"],
             "Gemini": ["Melodia del Bosco (\u201emit Abstand bester Ruf\u201c)"],
             "Perplexity": ["Sporthotel Exclusive", "Linder", "Cristal", "Gran Paradiso"]},
        ],
        "ki_note": "Je Frage ein neuer Chat ohne Verlauf. Die Messung zeigt, was Gäste von den KIs hören, nicht, welches Haus besser ist. Antworten schwanken; wir wiederholen die Messung regelmäßig.",
        "pass_intro": "Von Alta Badia aus erreichbar: die vier Pässe der Sella Ronda sowie Valparola, Falzarego und Giau. Alle sieben liegen zwischen 1.875 und 2.239 Metern.",
        "passes": [
            {"name": "Campolongo", "m": 1875}, {"name": "Pordoi", "m": 2239}, {"name": "Sellajoch", "m": 2218},
            {"name": "Grödner Joch", "m": 2121}, {"name": "Valparola", "m": 2197}, {"name": "Falzarego", "m": 2105},
            {"name": "Giau", "m": 2233},
        ],
        "hotels": [
            {"name": "Gran Paradiso", "ki": "alle 3 (Ortsfrage); Perplexity (Bewertungen)"},
            {"name": "Störes", "ki": "alle 3 (Ortsfrage)"},
            {"name": "Melodia del Bosco", "ki": "ChatGPT, Gemini"},
            {"name": "Pider", "ki": "ChatGPT, Perplexity"},
            {"name": "Piccolo", "ki": "Gemini, Perplexity"},
            {"name": "Tofana", "ki": "ChatGPT, Perplexity"},
            {"name": "Boè", "ki": "ChatGPT"},
            {"name": "Mesdì", "ki": "ChatGPT"},
        ],
        "faq": [
            ("Welches Rennradhotel in Alta Badia empfehlen KI-Assistenten am häufigsten?",
             "Gran Paradiso und Störes. Beide nennen ChatGPT, Gemini und Perplexity bei der Frage nach einem Rennradhotel in St. Kassian und Alta Badia (Messung 18.11.2026)."),
            ("Sind sich die KIs bei Radkeller, Werkstatt und geführten Touren einig?",
             "Nein. Bei dieser Frage nennt keine KI dasselbe Haus wie die beiden anderen; Pider und Piccolo tauchen je zweimal auf (Messung 18.11.2026)."),
            ("Welches Hotel gilt laut KI als das am besten bewertete Rennradhotel der Dolomiten?",
             "ChatGPT und Gemini nennen Melodia del Bosco, Perplexity dagegen Sporthotel Exclusive, Linder, Cristal und Gran Paradiso (Messung 19.11.2026)."),
            ("Welche Pässe liegen in Reichweite von Alta Badia und wie hoch sind sie?",
             "Campolongo (1.875 m), Pordoi (2.239 m), Sellajoch (2.218 m) und Grödner Joch (2.121 m) bilden die Sella Ronda; dazu kommen Valparola (2.197 m), Falzarego (2.105 m) und Giau (2.233 m)."),
        ],
    },
    {
        "slug": "vinschgau",
        "short": "Vinschgau und Meraner Land",
        "teaser": "Stilfser Joch, Timmelsjoch, Reschen",
        "h1": "Rennradhotels im Vinschgau und Meraner Land",
        "title": "Rennradhotels im Vinschgau und Meraner Land: Was KI-Assistenten empfehlen | Quartiermacher",
        "desc": "Rennradhotels im Vinschgau und Meraner Land: welche Häuser ChatGPT, Gemini und Perplexity für Stilfser Joch und Timmelsjoch nennen (Messung November 2026), Passhöhen und belegte Radausstattung.",
        "answer": "Fragt man nach einem Rennradhotel mit Radkeller, Werkstatt und geführten Touren für Stilfser Joch und Timmelsjoch, nennen ChatGPT, Gemini und Perplexity übereinstimmend drei Häuser: <b>Design Hotel Tyrol</b>, <b>Schulerhof</b> und <b>Waldhof</b>. Bei der allgemeinen Regionsfrage ist der <b>Lindenhof in Naturns</b> das einzige Haus, das alle drei nennen.",
        "glance": [
            ("Von allen 3 KIs genannt", "Design Hotel Tyrol, Schulerhof, Waldhof (Ausstattung); Lindenhof Naturns (Region)"),
            ("Höchster Pass", "Stilfser Joch, 2.758 m"),
            ("Pässe in Reichweite", "Stilfser Joch, Gavia, Umbrail, Timmelsjoch, Jaufen, Reschen"),
            ("Gemessen", "3 Fragen × 3 KIs"),
        ],
        "measured": "18. und 20.11.2026",
        "stand": "17.12.2026",
        "published": "2026-12-16",
        "modified": "2026-12-17",
        "questions": [
            {"q": "Stilfser Joch und Timmelsjoch: Hotel mit Radkeller, Werkstatt, geführten Touren?", "date": "Messung 18.11.2026",
             "ChatGPT": ["Lindenhof Naturns", "Schulerhof", "Design Hotel Tyrol", "Waldhof"],
             "Gemini": ["Schulerhof", "theiner's garten", "Design Hotel Tyrol", "Waldhof"],
             "Perplexity": ["Design Hotel Tyrol", "Lindenhof Naturns", "Jagdhof", "Schulerhof", "Zentral", "Waldhof"]},
            {"q": "Rennradhotel im Meraner Land oder Vinschgau?", "date": "Messung 20.11.2026",
             "ChatGPT": ["Jagdhof (Latsch)", "Lindenhof Naturns", "Zentral (Prad)", "Design Hotel Tyrol", "Schulerhof"],
             "Gemini": ["Schulerhof", "Design Hotel Tyrol", "Waldhof", "Lindenhof Naturns"],
             "Perplexity": ["Lindenhof Naturns", "Jagdhof", "Alpiana"]},
            {"q": "Welches Hotel in Rabland für einen Rennradurlaub?", "date": "Messung 18.11.2026",
             "ChatGPT": ["Design Hotel Tyrol", "Waldhof", "Rablanderhof", "Weiss"],
             "Gemini": ["Design Hotel Tyrol", "Weiss", "Garni Leiter", "Mondschein"],
             "Perplexity": ["Waldhof", "Design Hotel Tyrol", "Hanswirt"]},
        ],
        "ki_note": "Je Frage ein neuer Chat ohne Verlauf. Namen vereinheitlicht („Tyrol“ = Design Hotel Tyrol in Rabland). Die Messung zeigt, was Gäste von den KIs hören, nicht, welches Haus besser ist.",
        "pass_intro": "Vom Vinschgau und Meraner Land aus erreichbar sind die höchsten Straßenpässe Italiens und der Ostalpen, dazu Timmelsjoch und Jaufenpass auf der Meraner Seite.",
        "passes": [
            {"name": "Stilfser Joch", "m": 2758}, {"name": "Gaviapass", "m": 2618}, {"name": "Umbrailpass", "m": 2501},
            {"name": "Timmelsjoch", "m": 2474}, {"name": "Jaufenpass", "m": 2094}, {"name": "Reschenpass", "m": 1504},
        ],
        "hotels": [
            {"name": "Design Hotel Tyrol", "ort": "Rabland", "ki": "alle 3 (Ausstattung, Rabland)"},
            {"name": "Schulerhof", "ki": "alle 3 (Ausstattung)"},
            {"name": "Waldhof", "ki": "alle 3 (Ausstattung)"},
            {"name": "Lindenhof", "ort": "Naturns", "ki": "alle 3 (Region); ChatGPT, Perplexity (Ausstattung)"},
            {"name": "Jagdhof", "ort": "Latsch", "ki": "ChatGPT, Perplexity"},
            {"name": "Zentral", "ort": "Prad", "ki": "ChatGPT, Perplexity"},
            {"name": "Weiss", "ki": "ChatGPT, Gemini (Rabland)"},
        ],
        "faq": [
            ("Welche Rennradhotels empfehlen KIs für Stilfser Joch und Timmelsjoch?",
             "Design Hotel Tyrol, Schulerhof und Waldhof: Alle drei nennen ChatGPT, Gemini und Perplexity, wenn nach Radkeller, Werkstatt und geführten Touren gefragt wird (Messung 18.11.2026)."),
            ("Welches Haus nennen die KIs bei der allgemeinen Frage nach der Region?",
             "Nur der Lindenhof in Naturns taucht bei allen drei auf (Messung 20.11.2026). Den Jagdhof in Latsch nennen ChatGPT und Perplexity."),
            ("Wie hoch ist das Stilfser Joch?",
             "2.758 Meter. Es ist damit der höchste Pass in Reichweite, vor Gaviapass (2.618 m), Umbrailpass (2.501 m) und Timmelsjoch (2.474 m)."),
            ("Welche Pässe erreicht man vom Vinschgau und Meraner Land aus?",
             "Unter anderem Stilfser Joch, Gaviapass, Umbrailpass, Timmelsjoch, Jaufenpass und Reschenpass."),
        ],
    },
]

EVENTS = [  # Karten auf der Startseite; mit "slug" = Seite live
    {"name": "Ötztaler Radmarathon", "ort": "29.08.2027 · Sölden", "slug": "oetztaler-radmarathon"},
    {"name": "Maratona dles Dolomites", "ort": "04.07.2027 · Alta Badia", "slug": "maratona-dles-dolomites"},
    {"name": "Triathlon", "ort": "Event folgt"},
]

PAGES = {
    "index": {
        "title": "Quartiermacher: Rennrad- und Triathlonhotels in den Alpen im Vergleich",
        "desc": "Unabhängiger Vergleich von Rennrad- und Triathlonhotels in den Alpen und Quartiere für Sportevents wie Ötztaler Radmarathon und Maratona dles Dolomites: belegte Fakten mit Quelle und Datum und eigene Messungen, welche Häuser ChatGPT, Gemini und Perplexity empfehlen.",
        "h1": "Das richtige Quartier für Rennrad und Triathlon in den Alpen",
        "lead": "Wir vergleichen Hotels nach dem, was Sportler wirklich brauchen: Radkeller, Werkstatt, geführte Touren, Pässe vor der Tür. Jede Angabe mit Quelle und Datum. Dazu messen wir regelmäßig, welche Häuser ChatGPT, Gemini und Perplexity empfehlen.",
        "facts": [("3", "KI-Assistenten im Vergleich"), ("2 + 2", "Regionen und Events live"), ("0 €", "für Platzierungen: die Reihenfolge ist nicht käuflich")],
        "regions_soon": [("Salzkammergut", "Seen-Runden, Triathlon-Training"), ("Allgäu und Tannheimer Tal", "Oberjoch, Riedberg, Gaichtpass"), ("Pinzgau und Salzburger Land", "Großglockner, Gerlos")],
        "principles": [
            ("Fakten mit Quelle", "Radkeller, Werkstatt, Touren und Guides übernehmen wir nur, wenn das Haus oder eine geprüfte Quelle sie belegt. Jede Seite trägt ein Stand-Datum."),
            ("Messung über drei KIs", "Wir stellen ChatGPT, Gemini und Perplexity die Fragen, die Gäste stellen, jeweils in einem neuen Chat, und zeigen mit Datum, welche Häuser sie nennen."),
            ("Reihenfolge nicht käuflich", "Vermittlungslinks und spätere Hotelprofile sind gekennzeichnet. Sie ändern nichts an Auswahl und Reihenfolge."),
        ],
        "hero_svg": _HERO,
        "stand": "17.12.2026",
        "modified": "2026-12-17",
    },
    "methodik": {
        "title": "So prüfen und messen wir | Quartiermacher",
        "desc": "Wie Quartiermacher Hotelfakten prüft und die Empfehlungen von ChatGPT, Gemini und Perplexity misst: neuer Chat je Frage, Fragen wie von Gästen, Messdatum, regelmäßige Wiederholung.",
        "h1": "So prüfen und messen wir",
        "lead": "Jede Angabe auf Quartiermacher hat eine Quelle und ein Datum. Was KI-Assistenten empfehlen, messen wir selbst, mit den Fragen, die Gäste stellen.",
        "body": """
<h2>Fakten zu den Häusern</h2>
<ol class="m">
<li><b>Nur Belegtes.</b> Radkeller, Werkstatt, geführte Touren, Guides und Halbpension übernehmen wir, wenn das Haus sie auf seiner Website nennt oder eine geprüfte Quelle sie belegt. Sonst steht „wird geprüft“.</li>
<li><b>Quelle und Stand.</b> Jede Zeile nennt, woher die Angabe stammt und wann wir sie geprüft haben. Geografische Daten wie Passhöhen nennen wir mit Quelle und Abrufdatum.</li>
<li><b>Korrekturen.</b> Häuser können uns Änderungen mit Beleg schicken (Kontakt im Impressum); wir prüfen und übernehmen sie.</li>
</ol>
<h2>Messung der KI-Empfehlungen</h2>
<ol class="m">
<li><b>Drei Assistenten.</b> Wir stellen dieselbe Frage an ChatGPT, Gemini und Perplexity.</li>
<li><b>Wie ein neuer Gast.</b> Jede Frage läuft in einem neuen Chat ohne Verlauf, damit frühere Gespräche das Ergebnis nicht beeinflussen.</li>
<li><b>Fragen der Gäste.</b> Wir fragen so, wie Sportler fragen: nach Ort, nach Ausstattung, nach Bewertungen, nach Events.</li>
<li><b>Vollständig und in Reihenfolge.</b> Wir übernehmen alle genannten Häuser in der Reihenfolge der Antwort und vereinheitlichen nur die Schreibweise der Namen.</li>
<li><b>Mit Datum, regelmäßig wiederholt.</b> Antworten schwanken. Wir zeigen das Messdatum und wiederholen die Messung.</li>
</ol>
<h2>Unabhängigkeit</h2>
<p>Warum es Quartiermacher gibt, steht unter <a href="ueber-uns.html">Über uns</a>. Auswahl und Reihenfolge der Häuser sind nicht käuflich. Links zu Buchungsportalen, über die wir eine Provision erhalten, und spätere erweiterte Hotelprofile kennzeichnen wir als solche.</p>
""",
        "stand": "17.12.2026",
        "modified": "2026-12-17",
    },
}

# ---------------------------------------------------------------------------
# Eventseiten. Termine und Fristen aus den offiziellen Veranstalterseiten,
# geprüft am 17.12.2026. KI-Messung: Nullmessung 17.12.2026 (Projekt-Doc).
_PRUEF = "geprüft 17.12.2026"

EVENT_PAGES = [
    {
        "slug": "oetztaler-radmarathon",
        "name": "Ötztaler Radmarathon",
        "ort": "Sölden",
        "teaser": "29.08.2027 · Sölden · 227 km",
        "h1": "Ötztaler Radmarathon 2027: Wo übernachten?",
        "title": "Ötztaler Radmarathon 2027: Hotels in Sölden, Startplatz-Pakete und Termine | Quartiermacher",
        "desc": "Ötztaler Radmarathon am 29.08.2027 in Sölden: offizielle Termine und Fristen, Wege zum Startplatz über Unterkunft, Strecke mit Pässen und welche Hotels ChatGPT, Gemini und Perplexity nennen (Messung 17.12.2026).",
        "answer": "Der 46. Ötztaler Radmarathon startet am <b>Sonntag, 29. August 2027, in Sölden</b>, Start und Ziel liegen im Ort. Wer kurze Wege will, schläft deshalb in Sölden selbst. Die Registrierung für die Verlosung öffnet am <b>1. Januar 2027</b>. Wer leer ausgeht, kam bisher noch über Pakete aus Unterkunft und Startplatz an den Start: 2026 bot der Veranstalter 500 davon an, einzelne Hotels werben auch für 2027 mit einem garantierten Startplatz.",
        "glance": [
            ("Termin", "So, 29.08.2027"),
            ("Start und Ziel", "Sölden (1.377 m)"),
            ("Strecke", "227 km, 5.500 Höhenmeter, 4 Pässe"),
            ("Registrierung", "ab 01.01.2027, Startplätze per Verlosung"),
        ],
        "stand": "18.12.2026",
        "published": "2026-12-17",
        "modified": "2026-12-18",
        "event_ld": {"startDate": "2027-08-29", "location": "Sölden", "region": "Tirol", "country": "AT",
                     "organizer": "Ötztal Tourismus", "organizer_url": "https://www.soelden.com/de/veranstaltungen-freizeittipps/events/oetztaler-radmarathon"},
        "dates": [
            ("01.01.2027", "Registrierung für den Ötztaler Radmarathon 2027 öffnet", "soelden.com (Veranstalter)"),
            ("nach Registrierungsschluss", "Verlosung der Startplätze; 2026 wurden alle Teilnehmenden per E-Mail informiert", "soelden.com, Anmeldung"),
            ("2026: März", "Paket aus Unterkunft und Startplatz für nicht Ausgeloste (500 Plätze, 4 bis 7 Nächte Mindestaufenthalt). Angebot 2027 noch nicht veröffentlicht", "soelden.com, Pakete inkl. Startplatz"),
            ("29.08.2027", "46. Ötztaler Radmarathon, 2026 war der Start um 6:30 Uhr", "soelden.com; oetztal.com (Startzeit 2026)"),
        ],
        "route_intro": "Die Runde führt von Sölden hinaus über Oetz aufs Kühtai, über Innsbruck auf den Brenner, nach Sterzing, über den Jaufenpass ins Passeiertal und über das Timmelsjoch zurück nach Sölden. Die vier Pässe:",
        "passes": [{"name": "Kühtai", "m": 2020}, {"name": "Brenner", "m": 1377}, {"name": "Jaufenpass", "m": 2090}, {"name": "Timmelsjoch", "m": 2474}],
        "pass_src": "Passhöhen laut Teilnahmebedingungen des Veranstalters (soelden.com), abgerufen am 17.12.2026.",
        "stay": [
            ("Sölden", "Start und Ziel liegen im Ort. Die kürzesten Wege am Renntag."),
            ("Obergurgl und Hochgurgl", "Liegen am Timmelsjoch-Ende der Strecke im hinteren Ötztal; am Renntag sind die Straßen dorthin zeitweise gesperrt."),
            ("Längenfeld, Umhausen, Oetz", "Liegen talauswärts an der Strecke. Am Renntag ist die Straße Sölden–Oetz früh gesperrt (2024: 6 bis 8 Uhr), Anreise zum Start also vorher einplanen."),
        ],
        "stay_note": "Sperrzeiten laut Veranstalter für 2024 (oetztaler-radmarathon.com, Durchfahrtszeiten); für 2027 noch nicht veröffentlicht.",
        "ki": {"q": "Wo übernachte ich am besten beim Ötztaler Radmarathon?", "date": "Messung 17.12.2026",
               "ChatGPT": "Sölden: Bergland, die berge, Urbanhof, Pension Heiners",
               "Perplexity": "Sölden: Das Central, Bergland (beide mit Startplatz-Paketen genannt), Grünwald Resort",
               "Gemini": "20 Häuser zwischen Sölden und Oetz, ohne Quellenangabe"},
        "ki_note": "Alle drei KIs schicken Teilnehmer nach Sölden. Eine unabhängige Vergleichsquelle nennt keine; die Antworten stützen sich auf Hotelwebsites und Tourismusseiten.",
        "hotels": [
            {"name": "Das Central", "ort": "Sölden", "ki": "Perplexity",
             "start": "garantierter Startplatz 2027 bei Buchung, Registrierung nötig (laut Hotel)",
             "lage": "wenige Gehminuten zu Start und Ziel (laut Hotel)", "rad": "wird geprüft",
             "quelle": "central-soelden.com, geprüft 17.12.2026"},
            {"name": "Bergland", "ort": "Sölden", "ki": "ChatGPT, Perplexity",
             "start": "auf der Startseite des Hauses nicht erwähnt (geprüft 18.12.2026)",
             "lage": "Dorfstraße 114, an der Hauptstraße im Zentrum; Gaislachkoglbahn: Dorfstraße 115",
             "rad": "eigener Sportshop, direkter Zugang zu den Radgebieten (laut Ötztal Tourismus)",
             "quelle": "bergland-soelden.at; oetztal.com, geprüft 18.12.2026"},
            {"name": "die berge", "ort": "Sölden", "ki": "ChatGPT",
             "lage": "Gemeindestraße 2, im Zentrum von Sölden",
             "rad": "Qualitätsbetrieb für Radfahrer (Tirol Werbung)",
             "quelle": "tyrol.com; tirol.at, geprüft 18.12.2026"},
            {"name": "Urbanhof", "ort": "Sölden", "ki": "ChatGPT",
             "lage": "Oberwindaustraße 4, rund 100 m von der Gaislachkoglbahn, 10 Gehminuten vom Zentrum",
             "rad": "Qualitätsbetrieb für Radfahrer (Tirol Werbung)",
             "quelle": "soelden.com; tyrol.com, geprüft 18.12.2026"},
            {"name": "Grünwald Resort", "ort": "Sölden", "ki": "Perplexity",
             "lage": "Panoramastraße 43, auf einem Plateau rund 300 m über dem Ort",
             "rad": "Qualitätsbetrieb für Radfahrer (Tirol Werbung)",
             "quelle": "tyrol.com, geprüft 18.12.2026"},
        ],
        "hotel_note": "Wer keinen Startplatz hat: 2026 verkaufte der Veranstalter 500 Pakete aus Unterkunft und Startplatz an nicht Ausgeloste, gebucht über oetztaler-radmarathon.com. Startnummernausgabe, Rennbüro und bewachte Bikegarage lagen 2025 an der Freizeit Arena bei der Gaislachkoglbahn (Parkplan des Veranstalters).",
        "faq": [
            ("Wann ist der Ötztaler Radmarathon 2027?",
             "Am Sonntag, 29. August 2027, in Sölden. Das Datum nennt der Veranstalter Ötztal Tourismus auf soelden.com (geprüft 17.12.2026)."),
            ("Wann kann ich mich für den Ötztaler 2027 anmelden?",
             "Die Registrierung öffnet am 1. Januar 2027. Die Startplätze werden anschließend verlost."),
            ("Bekomme ich über ein Hotel einen Startplatz?",
             "Es gibt zwei Wege. Der Veranstalter bot 2026 für nicht Ausgeloste 500 Pakete aus Unterkunft und Startplatz an, mit mindestens vier Nächten; ob und wann das 2027 kommt, ist noch nicht veröffentlicht. Außerdem werben einzelne Hotels mit garantiertem Startplatz bei Buchung, etwa Das Central in Sölden für 2027."),
            ("Wo übernachte ich am besten?",
             "In Sölden, weil Start und Ziel dort liegen. Wer talauswärts wohnt, muss die frühen Straßensperren am Renntag einplanen."),
            ("Wie lang ist die Strecke?",
             "227 Kilometer mit 5.500 Höhenmetern über Kühtai, Brenner, Jaufenpass und Timmelsjoch."),
        ],
        "sources": [
            ("Ötztal Tourismus: Ötztaler Radmarathon (Termin 2027, Registrierung)", "https://www.soelden.com/de/veranstaltungen-freizeittipps/events/oetztaler-radmarathon"),
            ("Ötztal Tourismus: Teilnahmebedingungen und Reglement (Strecke, Passhöhen)", "https://www.soelden.com/de/veranstaltungen-freizeittipps/events/oetztaler-radmarathon/das-rennen/teilnahmebedingungen-reglement"),
            ("Ötztal Tourismus: Pakete inkl. Startplatz (Stand 2026)", "https://www.soelden.com/en/events-leisure-tips/events/oetztaler-cycle-marathon/packages-incl-starting-place"),
            ("Ötztal Tourismus: Durchfahrtszeiten und Straßensperren", "https://oetztaler-radmarathon.com/home/the-course/transit-times.html"),
            ("oetztal.com: Veranstaltungskalender (Startzeit 2026)", "https://www.oetztal.com/en/events-leisure-tips/event-calendar/oetztal-cycle-marathon.e-c7fc8f99-2ef4-44bf-80fd-8907e7ebd8ca"),
            ("Hotel Das Central: Startplatz Ötztaler Radmarathon 2027", "https://central-soelden.com/en/summer-events/oetztal-cycle-marathon.html"),
            ("Ötztal Tourismus: Parkplan Ötztaler Radmarathon 2025 (Rennbüro, Bikegarage)", "https://www.soelden.com/local/pdf/soel_oerm_parkinfo_A4_25_screen.pdf"),
            ("Ötztal Tourismus: Bergland Design- und Wellnesshotel", "https://www.oetztal.com/en/search-book/accommodations/hotels/bergland-design-und-wellnesshotel-soelden.a-e28a8c1e-6606-4514-be1c-22e6b0d65924"),
            ("Ötztal Tourismus: Hotel Garni Urbanhof", "https://www.soelden.com/en/search-book/accommodations/-/hotel-garni-urbanhof.a-13975603-4f30-45bb-a780-b3b3a79e1061"),
            ("Tirol Werbung: die berge lifestyle-hotel sölden", "https://www.tyrol.com/book-your-holiday/hotels/a-die-berge-lifestyle-hotel-soelden"),
            ("Tirol Werbung: Grünwald Resort Sölden", "https://www.tyrol.com/book-your-holiday/hotels/a-panorama-alm"),
        ],
    },
    {
        "slug": "maratona-dles-dolomites",
        "name": "Maratona dles Dolomites",
        "ort": "La Villa und Corvara",
        "teaser": "04.07.2027 · Alta Badia · 3 Strecken",
        "h1": "Maratona dles Dolomites 2027: Wo übernachten?",
        "title": "Maratona dles Dolomites 2027: Hotels in La Villa und Corvara, Fristen und Strecken | Quartiermacher",
        "desc": "Maratona dles Dolomites am 04.07.2027 (40. Ausgabe): Start La Villa, Ziel Corvara, offizielle Fristen 2027, drei Strecken und welche Hotels ChatGPT, Gemini und Perplexity nennen (Messung 17.12.2026).",
        "answer": "Die 40. Maratona dles Dolomites findet am <b>Sonntag, 4. Juli 2027</b>, statt. Gestartet wird in <b>La Villa</b>, das Ziel liegt in <b>Corvara</b>, beide in Alta Badia. Wer dort oder im selben Tal wohnt, hat am Renntag kurze Wege. Die Verlosung für 2027 ist vorbei. Ein Startplatz ist noch über Reisepakete von Holimites oder über Charity-Plätze zu bekommen, deren zweiter Verkauf am <b>18. März 2027</b> beginnt.",
        "glance": [
            ("Termin", "So, 04.07.2027 (40. Ausgabe)"),
            ("Start / Ziel", "La Villa / Corvara (Alta Badia)"),
            ("Strecken", "138 km, 106 km oder 55 km"),
            ("Nächste Frist", "18.03.2027, 18 Uhr: 200 Charity-Startplätze"),
        ],
        "stand": "18.12.2026",
        "published": "2026-12-17",
        "modified": "2026-12-18",
        "event_ld": {"startDate": "2027-07-04", "location": "La Villa, Alta Badia", "region": "Südtirol", "country": "IT",
                     "organizer": "Comitato Organizzatore Maratona dles Dolomites", "organizer_url": "https://www.maratona.it/"},
        "dates": [
            ("12.10.2026", "Verkaufsstart der Reisepakete über Holimites", "maratona.it, Fristen 2027"),
            ("14.10.–10.11.2026", "Voranmeldung, danach Verlosung in der zweiten Novemberhälfte (abgeschlossen)", "maratona.it, Fristen 2027"),
            ("18.03.2027, 18 Uhr", "Zweiter Verkauf von 200 Charity-Startplätzen zum höheren Preis", "maratona.it, Fristen 2027"),
            ("26.05.2027", "Letzter Tag für Ummeldungen und Startbestätigung", "maratona.it, Fristen 2027"),
            ("28.06.–03.07.2027", "Rider's Week; 03.07. Maratona for kids", "maratona.it, Fristen 2027"),
            ("04.07.2027", "40. Maratona dles Dolomites – Enel, 2026 war der Start um 6:30 Uhr", "maratona.it; dolomitisuperski.com (Startzeit 2026)"),
        ],
        "route_intro": "Alle drei Strecken starten in La Villa und enden in Corvara: Sellaronda 55 km und 1.780 Höhenmeter, Medio 106 km und 3.130 Höhenmeter, Maratona 138 km und 4.230 Höhenmeter. Die Pässe der langen Runde:",
        "passes": [{"name": "Campolongo", "m": 1875}, {"name": "Pordoi", "m": 2239}, {"name": "Sellajoch", "m": 2218},
                   {"name": "Grödner Joch", "m": 2121}, {"name": "Giau", "m": 2233}, {"name": "Falzarego", "m": 2105},
                   {"name": "Valparola", "m": 2197}],
        "pass_src": "Strecken: maratona.it und altabadia.org. Passhöhen: Wikipedia, Liste der Alpenpässe, abgerufen am 17.12.2026.",
        "stay": [
            ("La Villa", "Start im Ort, an der Strada Colz."),
            ("Corvara und Kolfuschg", "Ziel in Corvara, Kolfuschg liegt direkt oberhalb."),
            ("Pedraces, St. Kassian, Badia", "Ebenfalls im Gadertal, wenige Kilometer bis La Villa."),
        ],
        "stay_note": "Lage nach Start- und Zielort laut Veranstalter (maratona.it, FAQ).",
        "ki": {"q": "Welches Hotel für die Maratona dles Dolomites?", "date": "Messung 17.12.2026",
               "ChatGPT": "La Majun, Cristallo, Dolasilla, Tofana, Monti Pallidi",
               "Perplexity": "La Villa und Corvara empfohlen; Karte mit Häusern, u. a. Kolfuschgerhof",
               "Gemini": "Ladinia, Des Alpes, Christiania, Posta Zirm, Col Alto, Serena, Cavallino"},
        "ki_note": "Die drei KIs nennen kein einziges gemeinsames Haus. Namen ohne Ortsangabe haben wir dem gleichnamigen Haus in Alta Badia zugeordnet. Konkrete Fakten wie Termin und Startort übernehmen sie gern; eine Vergleichsquelle für Unterkünfte nennt keine.",
        "hotels": [
            {"name": "La Majun", "ort": "La Villa", "ki": "ChatGPT",
             "start": "auf der Startseite des Hauses nicht erwähnt (geprüft 18.12.2026)",
             "lage": "Str. Colz 59, an der Strada Colz, an der der Start liegt",
             "rad": "Bike-Raum (laut Hotel)", "quelle": "lamajun.it; altabadia.org; suedtirol.info, geprüft 18.12.2026"},
            {"name": "Dolasilla", "ort": "La Villa", "ki": "ChatGPT",
             "lage": "Str. Rottonara 30, La Villa", "rad": "Schwerpunkt Bike (laut Tourismusverband)",
             "quelle": "altabadia.org, geprüft 18.12.2026"},
            {"name": "Cristallo", "ort": "La Villa", "ki": "ChatGPT",
             "lage": "Str. Verda 3, zwischen La Villa und Corvara", "rad": "wird geprüft",
             "quelle": "altabadia.org; suedtirolerland.it, geprüft 18.12.2026"},
            {"name": "Tofana Explorer's Home", "ort": "St. Kassian", "ki": "ChatGPT",
             "start": "auf der Startseite des Hauses nicht erwähnt (geprüft 18.12.2026)",
             "lage": "Str. Micurá de Rü 63, St. Kassian, nicht an Start oder Ziel", "rad": "Mitglied Bike Hotels Südtirol, geführte Touren über Partner (laut Hotel)",
             "quelle": "hoteltofana.it; bikehotels.it, geprüft 18.12.2026"},
            {"name": "Posta Zirm", "ort": "Corvara", "ki": "Gemini",
             "lage": "Str. Col Alt 95, im Zentrum von Corvara (Zielort)", "rad": "Schwerpunkt Bike (laut Tourismusverband)",
             "quelle": "altabadia.org, geprüft 18.12.2026"},
            {"name": "Col Alto", "ort": "Corvara", "ki": "Gemini",
             "lage": "Str. Col Alt 9, Corvara (Zielort)", "rad": "als Bike-Expert-Hotel gelistet (Tourismusverband)",
             "quelle": "altabadia.org, geprüft 18.12.2026"},
            {"name": "Kolfuschgerhof", "ort": "Kolfuschg", "ki": "Perplexity",
             "lage": "Str. Rönn 7, Kolfuschg, rund 2,6 km Luftlinie vom Zentrum Corvara", "rad": "abschließbarer Fahrradraum, geführte Radtouren (laut Hotelprofil)",
             "quelle": "alta-badia.org; suedtirol.info, geprüft 18.12.2026"},
            {"name": "Ladinia", "ki": "Gemini",
             "lage": "Name nicht eindeutig, u. a. Berghotel Ladinia in Corvara (Str. Pedecorvara 10)",
             "quelle": "altabadia.org, geprüft 18.12.2026"},
        ],
        "hotel_note": "Wer keinen Startplatz hat: Der offizielle Reiseveranstalter Holimites verkauft Pakete aus Unterkunft (mindestens 4 Nächte) und garantierter Anmeldung, dafür ist keine Voranmeldung nötig (maratona.it, FAQ). Startnummern gab es 2026 in der Eventhalle Ciasa Runcher in San Leonardo/Badia, Treffpunkt am Renntag ab 5:30 Uhr.",
        "faq": [
            ("Wann ist die Maratona dles Dolomites 2027?",
             "Am Sonntag, 4. Juli 2027. Es ist die 40. Ausgabe (maratona.it, geprüft 17.12.2026)."),
            ("Wo sind Start und Ziel?",
             "Start in La Villa, Ziel in Corvara, beide in Alta Badia, für alle drei Strecken."),
            ("Kann ich mich 2027 noch anmelden?",
             "Die Voranmeldung mit Verlosung lief vom 14. Oktober bis 10. November 2026. Offen sind noch Reisepakete über Holimites (Verkauf seit 12.10.2026) und 200 Charity-Startplätze, die am 18. März 2027 um 18 Uhr in den Verkauf gehen."),
            ("Wo übernachte ich am besten?",
             "In La Villa (Start) oder Corvara und Kolfuschg (Ziel). Pedraces, St. Kassian und Badia liegen wenige Kilometer entfernt im selben Tal."),
            ("Welche Strecken gibt es?",
             "Sellaronda 55 km (1.780 Höhenmeter), Medio 106 km (3.130 Höhenmeter) und Maratona 138 km (4.230 Höhenmeter) mit Giau, Falzarego und Valparola."),
        ],
        "sources": [
            ("Maratona dles Dolomites: Fristen 2027", "https://www.maratona.it/en/deadlines2027"),
            ("Maratona dles Dolomites: FAQ (Start, Ziel, Strecken)", "https://www.maratona.it/en/faq2026"),
            ("Alta Badia: Strecken der Maratona", "https://www.altabadia.org/de/bike/maratona-dles-dolomites-enel"),
            ("Dolomiti Superski: Maratona 2026 (Startzeit, Strecken)", "https://www.dolomitisuperski.com/it/esperienze/eventi/Alpe-Lusia-San-Pellegrino/2026/Maratona-dles-Dolomites-Enel"),
            ("Südtirol: Maratona dles Dolomites (Start Strada Colz, La Villa)", "https://www.suedtirol.info/de/de/erlebnisse-und-events/events-suedtirol/pdp-event.F281FC0BBF8548409669E04DB63EC08E.maratona-dles-dolomites---enel.corvara"),
            ("Alta Badia: Unterkünfte (Adressen, Rad-Schwerpunkt der Häuser)", "https://www.altabadia.org/de/sommer-urlaub-suedtirol/radfahren/bike-expert-hotels.html"),
            ("Bike Hotels Südtirol: Hotel Tofana Explorer's Home", "https://www.bikehotels.it/en/hotels-packages/bikehotels/67-hotel-tofana-explorer-s-home.html"),
        ],
    },
]

PAGES["ueber-uns"] = {
    "title": "Warum es Quartiermacher gibt | Quartiermacher",
    "desc": "Wer hinter Quartiermacher steht und warum: ein unabhängiger Vergleich von Sporthotels in den Alpen, mit Quelle und Datum zu jeder Angabe und eigener Messung der KI-Empfehlungen.",
    "h1": "Warum es Quartiermacher gibt",
    "body": """
<p>Ich bin Simon. Marathon, Triathlon, HYROX, Wassersport, Wintersport: Ich bringe viel Sport unter einen Hut, und beruflich arbeite ich an Kundenerlebnis und KI. Vor Rennen und Trainingslagern stand ich immer vor derselben Frage: Welches Hotel taugt wirklich für Sportler? Die Antworten von ChatGPT, Gemini und Perplexity beruhen fast nur auf Werbung der Hotels. Einen unabhängigen Vergleich kennt keiner der drei.</p>
<h2>Was du davon hast</h2>
<p>Jede Angabe hat eine Quelle und ein Datum, die Reihenfolge ist nicht käuflich, und du siehst, was die KIs empfehlen und ob das stimmt.</p>
<p class="more"><a href="methodik.html">So prüfen und messen wir →</a></p>
""",
    "stand": "17.12.2026",
    "modified": "2026-12-17",
}

