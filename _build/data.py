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

EVENTS = [
    {"name": "Ötztaler Radmarathon", "ort": "Sölden"},
    {"name": "Maratona dles Dolomites", "ort": "Alta Badia"},
    {"name": "Triathlon", "ort": "Event folgt"},
]

PAGES = {
    "index": {
        "title": "Quartiermacher: Rennrad- und Triathlonhotels in den Alpen im Vergleich",
        "desc": "Unabhängiger Vergleich von Rennrad- und Triathlonhotels in den Alpen: belegte Fakten mit Quelle und Datum und eigene Messungen, welche Häuser ChatGPT, Gemini und Perplexity empfehlen.",
        "h1": "Das richtige Quartier für Rennrad und Triathlon in den Alpen",
        "lead": "Wir vergleichen Hotels nach dem, was Sportler wirklich brauchen: Radkeller, Werkstatt, geführte Touren, Pässe vor der Tür. Jede Angabe mit Quelle und Datum. Dazu messen wir regelmäßig, welche Häuser ChatGPT, Gemini und Perplexity empfehlen.",
        "facts": [("3", "KI-Assistenten im Vergleich"), ("2", "Regionen live, 3 in Arbeit"), ("0 €", "für Platzierungen: die Reihenfolge ist nicht käuflich")],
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
<p>Auswahl und Reihenfolge der Häuser sind nicht käuflich. Links zu Buchungsportalen, über die wir eine Provision erhalten, und spätere erweiterte Hotelprofile kennzeichnen wir als solche.</p>
""",
        "stand": "17.12.2026",
        "modified": "2026-12-17",
    },
}
