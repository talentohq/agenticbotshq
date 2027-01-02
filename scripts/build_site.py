#!/usr/bin/env python3
"""Generate module/guide pages and refresh shared chrome on existing pages."""
from __future__ import annotations

import re
from html import escape
from pathlib import Path

from content_de import GUIDE as GUIDE_DE
from content_de import MODULES as MODULES_DE
from content_en import GUIDE as GUIDE_EN
from content_en import MODULES as MODULES_EN
from content_es import GUIDE as GUIDE_ES
from content_es import MODULES as MODULES_ES
from content_fr import GUIDE as GUIDE_FR
from content_fr import MODULES as MODULES_FR
from content_it import GUIDE as GUIDE_IT
from content_it import MODULES as MODULES_IT
from seo import HOME, faq_html, json_ld
from site_chrome import (
    LANGS,
    MODULE_NAV,
    MODULES,
    ORIGIN,
    UI,
    abs_url,
    footer,
    head,
    header,
    page_url,
    prefix,
    prompt_block,
    signup_href,
)

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

CONTENT = {
    "en": (MODULES_EN, GUIDE_EN),
    "es": (MODULES_ES, GUIDE_ES),
    "de": (MODULES_DE, GUIDE_DE),
    "fr": (MODULES_FR, GUIDE_FR),
    "it": (MODULES_IT, GUIDE_IT),
}

HOME_FILES = {
    "en": PUBLIC / "index.html",
    "es": PUBLIC / "es" / "index.html",
    "de": PUBLIC / "de" / "index.html",
    "fr": PUBLIC / "fr" / "index.html",
    "it": PUBLIC / "it" / "index.html",
}
STORE_FILES = [
    PUBLIC / "setup" / "index.html",
    PUBLIC / "privacy" / "index.html",
    PUBLIC / "terms" / "index.html",
    PUBLIC / "support" / "index.html",
    PUBLIC / "security" / "index.html",
]
STORE_SLUGS = {
    PUBLIC / "setup" / "index.html": "setup",
    PUBLIC / "privacy" / "index.html": "privacy",
    PUBLIC / "terms" / "index.html": "terms",
    PUBLIC / "support" / "index.html": "support",
    PUBLIC / "security" / "index.html": "security",
}

GUIDE_BRIDGE = {
    "en": ("New to AI bots?", "Start with the plain-language guide.", "See what talking to a business bot looks like, and 15 things to ask in your first week.", "Read the beginner's guide"),
    "es": ("¿Nuevo con los bots de IA?", "Empieza por la guía en lenguaje claro.", "Mira cómo es hablar con un bot de negocio y 15 cosas que pedirle la primera semana.", "Leer la guía para empezar"),
    "de": ("Neu bei KI-Bots?", "Starten Sie mit dem Leitfaden in klarer Sprache.", "Sehen Sie, wie ein Gespräch mit einem Geschäftsbot aussieht, und 15 Fragen für die erste Woche.", "Einsteigerleitfaden lesen"),
    "fr": ("Nouveau avec les bots d'IA ?", "Commencez par le guide en langage clair.", "Voyez à quoi ressemble un échange avec un bot d'activité, et 15 choses à demander la première semaine.", "Lire le guide débutant"),
    "it": ("Nuovo con i bot di IA?", "Inizia dalla guida in linguaggio chiaro.", "Guarda com'è parlare con un bot di attività e 15 cose da chiedere nella prima settimana.", "Leggi la guida per principianti"),
}

OLD_PROMPTS = {
    "en": "Set up my AgenticBotsHQ account using https://agenticbotshq.com/setup.md",
    "es": "Configura mi cuenta de AgenticBotsHQ usando https://agenticbotshq.com/setup.md",
    "de": "Richte mein AgenticBotsHQ-Konto mit https://agenticbotshq.com/setup.md ein",
    "fr": "Configure mon compte AgenticBotsHQ avec https://agenticbotshq.com/setup.md",
    "it": "Configura il mio account AgenticBotsHQ usando https://agenticbotshq.com/setup.md",
}

FEAT_HREFS = list(MODULES)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def talk_card(lang: str, talk: dict, idx: int, slug: str) -> str:
    ui = UI[lang]
    pid = f"talk-{slug}-{idx}"
    rows = "".join(
        f"<li><span>{escape(a)}</span><span>{escape(b)}</span></li>" for a, b in talk["card_rows"]
    )
    return f"""<article class="talk-card">
          <p class="talk-kicker">{escape(talk["kicker"])}</p>
          <div class="chat">
            <p class="msg you">{escape(talk["you"])}</p>
            <div class="msg bot">{escape(talk["bot"])}
              <div class="reply-card"><strong>{escape(talk["card_title"])}</strong><ul>{rows}</ul></div>
            </div>
          </div>
          <div class="prompt-chip">
            <code id="{pid}">{escape(talk["prompt"])}</code>
            <span class="copy">
              <button type="button" class="copy-button" command="--copy" commandfor="{pid}" data-copied-label="{ui["copied"]}" data-failed-label="{ui["copy_failed"]}">{ui["copy_prompt"]}</button>
              <span class="tip" role="status"></span>
            </span>
          </div>
        </article>"""


def render_module(lang: str, slug: str) -> str:
    data = CONTENT[lang][0][slug]
    ui = UI[lang]
    talks = "\n        ".join(talk_card(lang, talk, i, slug) for i, talk in enumerate(data["talks"], 1))
    flows = "\n          ".join(
        f'<li><h3>{escape(title)}</h3><p>{escape(text)}</p><a href="{page_url(lang, href)}">{escape(label)}</a></li>'
        for title, text, href, label in data["flows"]
    )
    related = "\n          ".join(
        f'<a class="related-card" href="{page_url(lang, key)}"><b>{escape(MODULE_NAV[lang][key][0])}</b><span>{escape(MODULE_NAV[lang][key][1])}</span></a>'
        for key in data["related"]
    )
    points = "".join(f"<li>{escape(p)}</li>" for p in data["control_points"])
    name = MODULE_NAV[lang][slug][0]
    return f"""{head(lang, slug, data["title"], data["description"], json_ld=json_ld(lang, slug))}
<body>
{header(lang, slug)}
<main id="main">
  <div class="mod-hero">
    <div class="wrap">
      <p class="crumb"><a href="{ui["home"]}">{ui["home_label"]}</a> · <span>{ui["modules_label"]}</span> · <span>{escape(name)}</span></p>
      <p class="label">{escape(data["kicker"])}</p>
      <h1>{escape(data["h1"])}</h1>
      <p class="lede">{escape(data["lede"])}</p>
      <div class="mod-hero-actions">
        <a class="btn btn-brand" href="{signup_href(lang)}">{ui["trial_long"]}</a>
        <a class="btn btn-soft" href="{page_url(lang, "guide")}">{ui["guide"]}</a>
      </div>
    </div>
  </div>

  <section class="mod-intro">
    <div class="wrap mod-intro-grid">
      <article class="mod-panel">
        <h2>{escape(data["does_title"])}</h2>
        <p>{escape(data["does"])}</p>
      </article>
      <article class="mod-panel soft">
        <h2>{escape(data["pain_title"])}</h2>
        <p>{escape(data["pain"])}</p>
      </article>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{ui["you_say"]} → {ui["bot_does"]}</p>
        <h2>{escape(data["kicker"])}</h2>
      </div>
      <div class="talk-grid">
        {talks}
      </div>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{ui["related"]}</p>
        <h2>{escape(data["flow_title"])}</h2>
      </div>
      <ol class="flow-strip">
          {flows}
      </ol>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="control-callout">
        <div>
          <p class="label">{ui["control"]}</p>
          <h2>{ui["control_h2"]}</h2>
          <p>{escape(data["control"])}</p>
          <ul class="ticks">{points}</ul>
        </div>
        <div class="guard">
          <span class="lock">{escape(data["talks"][0]["card_title"].split("·")[-1].strip() if "·" in data["talks"][0]["card_title"] else ui["control"])}</span>
          <p class="msg bot">{escape(data["talks"][0]["bot"])}</p>
          <div class="reply-card"><strong>{escape(data["talks"][0]["card_title"])}</strong>
            <ul>{"".join(f"<li><span>{escape(a)}</span><span>{escape(b)}</span></li>" for a, b in data["talks"][0]["card_rows"])}</ul>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{ui["related"]}</p>
        <h2>{ui["related_h2"]}</h2>
      </div>
      <div class="related-grid">
          {related}
          <a class="related-card" href="{page_url(lang, "guide")}"><b>{ui["guide"]}</b><span>{ui["guide_link"]}</span></a>
      </div>
    </div>
  </section>

{faq_html(lang)}

  <section class="mod-cta">
    <div class="wrap">
      <div class="final-card">
        <h2>{ui["cta_h2"]}</h2>
        <p style="margin:-1rem auto 1.5rem;max-width:36rem;color:#efeaff">{ui["prompt_hint"]}</p>
        {prompt_block(lang, f"prompt-{slug}")}
        <p style="margin:1.2rem 0 0;color:#efeaff">{ui["pricing_note"]}</p>
        <a class="btn btn-soft" href="{signup_href(lang)}">{ui["trial_long"]}</a>
      </div>
    </div>
  </section>
</main>
{footer(lang, slug)}
</body>
</html>
"""


def render_guide(lang: str) -> str:
    data = CONTENT[lang][1]
    ui = UI[lang]
    old = "".join(f"<li>{escape(s)}</li>" for s in data["old_steps"])
    new = "".join(f"<li>{escape(s)}</li>" for s in data["new_steps"])
    hours = "".join(
        f'<article class="hours-card"><b>{escape(title)}</b><p>{escape(text)}</p></article>'
        for title, text in data["hours"]
    )
    start = "".join(
        f"<li><h3>{escape(title)}</h3><p>{escape(text)}</p></li>" for title, text in data["start"]
    )
    moments = []
    n = 0
    for moment in data["moments"]:
        items = []
        for num, prompt, module in moment["items"]:
            n += 1
            pid = f"guide-ask-{num}"
            items.append(
                f"""<div class="ask-item">
              <span class="ask-num">{num}</span>
              <div>
                <p><code id="{pid}">{escape(prompt)}</code></p>
                <a href="{page_url(lang, module)}">{escape(MODULE_NAV[lang][module][0])}</a>
              </div>
              <span class="copy">
                <button type="button" class="copy-button" command="--copy" commandfor="{pid}" data-copied-label="{ui["copied"]}" data-failed-label="{ui["copy_failed"]}">{ui["copy_prompt"]}</button>
                <span class="tip" role="status"></span>
              </span>
            </div>"""
            )
        moments.append(
            f"""<article class="week-block">
          <h3>{escape(moment["title"])}</h3>
          <p>{escape(moment["blurb"])}</p>
          <div class="ask-list">{"".join(items)}</div>
        </article>"""
        )
    return f"""{head(lang, "guide", data["title"], data["description"], json_ld=json_ld(lang, "guide"))}
<body>
{header(lang, "guide")}
<main id="main">
  <div class="mod-hero">
    <div class="wrap">
      <p class="crumb"><a href="{ui["home"]}">{ui["home_label"]}</a> · <span>{ui["guide"]}</span></p>
      <p class="label">{escape(data["kicker"])}</p>
      <h1>{escape(data["h1"])}</h1>
      <p class="lede">{escape(data["lede"])}</p>
      <div class="mod-hero-actions">
        <a class="btn btn-brand" href="{signup_href(lang)}">{ui["trial_long"]}</a>
      </div>
    </div>
  </div>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head">
        <h2>{escape(data["compare_title"])}</h2>
      </div>
      <div class="guide-compare">
        <article class="compare-card old"><h3>{escape(data["old_title"])}</h3><ol>{old}</ol></article>
        <article class="compare-card new"><h3>{escape(data["new_title"])}</h3><ol>{new}</ol></article>
      </div>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head"><h2>{escape(data["hours_title"])}</h2></div>
      <div class="hours-grid">{hours}</div>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head"><h2>{escape(data["start_title"])}</h2></div>
      <ol class="steps">{start}</ol>
      <div style="margin-top:1.5rem">
        <p class="lede" style="text-align:left;margin:0 0 1rem">{ui["prompt_hint"]}</p>
        {prompt_block(lang, "prompt-guide")}
      </div>
    </div>
  </section>

  <section class="mod-section">
    <div class="wrap">
      <div class="sec-head">
        <h2>{escape(data["week_title"])}</h2>
        <p>{escape(data["week_lede"])}</p>
      </div>
      <div class="week-grid">
        {"".join(moments)}
      </div>
    </div>
  </section>

{faq_html(lang)}

  <section class="mod-cta">
    <div class="wrap">
      <div class="final-card">
        <h2>{ui["cta_h2"]}</h2>
        <p style="margin:-1rem auto 1.5rem;max-width:36rem;color:#efeaff">{ui["pricing_note"]}</p>
        <a class="btn btn-soft" href="{signup_href(lang)}">{ui["trial_long"]}</a>
      </div>
    </div>
  </section>
</main>
{footer(lang, "guide")}
</body>
</html>
"""


SIGNUP_URL_RE = re.compile(
    r"(https://talentohq\.com/signup-redirect\?locale=(?:en|es|de|fr|it))"
    r"(?:&(?:amp;)?bundle=agentic-bots)?"
)
SIGNUP_TEXT_RE = re.compile(
    r"(?<!https://)(talentohq\.com/signup-redirect\?locale=(?:en|es|de|fr|it))"
    r"(?:&(?:amp;)?bundle=agentic-bots)?"
)


def rewrite_signup_urls(html: str) -> str:
    html = SIGNUP_URL_RE.sub(r"\1&amp;bundle=agentic-bots", html)
    return SIGNUP_TEXT_RE.sub(r"\1&amp;bundle=agentic-bots", html)


def replace_chrome(html: str, lang: str, slug: str = "", store: bool = False, home: bool = False) -> str:
    html = re.sub(
        r'<a class="skip-link".*?</header>',
        header(lang, slug, store=store, home=home),
        html,
        count=1,
        flags=re.S,
    )
    html = re.sub(
        r'<footer class="site-footer">.*?</footer>',
        footer(lang, slug, store=store),
        html,
        count=1,
        flags=re.S,
    )
    return html


HOME_CARD_FIXES = {
    "en": [
        (
            "Draft, preview and issue. Record a payment, get the PDF, and see who still owes you.",
            "Draft with VAT on each line, preview the totals, and issue only after you confirm. See who still owes you.",
        ),
        ("Marta paid 200 of INV-0046", "Who hasn't paid me?"),
        (
            "Draft a quote, send the client a link to accept it, and turn a yes into a draft invoice.",
            "Track the proposal as a deal. When they say yes, turn it into a draft invoice. The formal quote PDF stays in the web app.",
        ),
        ("Make a €1,800 quote for Acme", "Mark the Acme redesign as won."),
        (
            "See the diary, share a booking link, find a free time, and book a visit.",
            "See who is booked, find a free time, and book a visit on a calendar already set up.",
        ),
        (
            "Find a filed document, list categories, and file a PDF when your chat can attach it.",
            "List document categories, and file a PDF or photo when your chat can attach it.",
        ),
    ],
    "es": [
        (
            "Borrador, vista previa y emisión. Registra un cobro, pide el PDF y mira quién te debe.",
            "Borrador con IVA en cada línea, vista previa y emisión solo cuando confirmas. Mira quién te debe.",
        ),
        ("Marta ha pagado 200 de la INV-0046", "¿Quién no me ha pagado?"),
        (
            "Prepara un presupuesto, envía al cliente un enlace para aceptarlo y convierte un sí en borrador de factura.",
            "Sigue la propuesta como un trabajo. Cuando digan que sí, pásalo a borrador de factura. El PDF formal se hace en la web.",
        ),
        ("Haz un presupuesto de 1.800 € para Acme", "Marca el rediseño de Acme como ganado."),
        (
            "Mira la agenda, comparte un enlace de reserva, encuentra un hueco y reserva una visita.",
            "Mira quién viene, encuentra un hueco y reserva una visita en un calendario ya creado.",
        ),
        (
            "Busca un documento archivado, consulta las categorías y archiva un PDF cuando tu chat pueda adjuntarlo.",
            "Consulta las categorías y archiva un PDF o una foto cuando tu chat pueda adjuntarlo.",
        ),
    ],
    "de": [
        (
            "Entwerfen, prüfen und ausstellen. Eine Zahlung erfassen, das PDF holen und sehen, wer noch schuldet.",
            "Mit MwSt. auf jeder Zeile entwerfen, Summen prüfen und erst nach Ihrer Bestätigung ausstellen. Sehen, wer noch schuldet.",
        ),
        ("Marta hat 200 von INV-0046 bezahlt", "Wer hat noch nicht bezahlt?"),
        (
            "Ein Angebot entwerfen, dem Kunden einen Link zum Annehmen schicken und aus einem Ja einen Rechnungsentwurf machen.",
            "Das Angebot als Auftrag führen. Nach einem Ja wird daraus ein Rechnungsentwurf. Das formelle Angebots-PDF bleibt in der Web-App.",
        ),
        ("Ein Angebot über 1.800 € für Acme machen", "Den Acme-Auftrag als gewonnen markieren."),
        (
            "Den Kalender sehen, einen Buchungslink teilen, eine freie Zeit finden und einen Besuch buchen.",
            "Sehen, wer gebucht ist, eine freie Zeit finden und einen Besuch in einem bestehenden Kalender buchen.",
        ),
        (
            "Ein abgelegtes Dokument finden, Kategorien auflisten und ein PDF ablegen, wenn Ihr Chat es anhängen kann.",
            "Kategorien auflisten und ein PDF oder Foto ablegen, wenn Ihr Chat es anhängen kann.",
        ),
    ],
    "fr": [
        (
            "Brouillon, aperçu et émission. Enregistrez un paiement, obtenez le PDF et voyez qui vous doit encore.",
            "Brouillon avec la TVA sur chaque ligne, aperçu, et émission seulement après votre accord. Voyez qui vous doit encore.",
        ),
        ("Marta a payé 200 sur INV-0046", "Qui ne m’a pas payé ?"),
        (
            "Préparez un devis, envoyez au client un lien pour l’accepter et transformez un oui en brouillon de facture.",
            "Suivez la proposition comme une affaire. Après un oui, passez-la en brouillon de facture. Le PDF formel reste dans l’appli web.",
        ),
        ("Faites un devis de 1 800 € pour Acme", "Marquez l’affaire Acme comme gagnée."),
        (
            "Consultez l’agenda, partagez un lien de réservation, trouvez un créneau et réservez une visite.",
            "Voyez qui est prévu, trouvez un créneau et réservez une visite sur un agenda déjà créé.",
        ),
        (
            "Retrouvez un document classé, listez les catégories et classez un PDF quand votre chat peut le joindre.",
            "Listez les catégories et classez un PDF ou une photo quand votre chat peut le joindre.",
        ),
    ],
    "it": [
        (
            "Bozza, anteprima ed emissione. Registra un pagamento, prendi il PDF e vedi chi ti deve ancora.",
            "Bozza con IVA su ogni riga, anteprima ed emissione solo dopo la tua conferma. Vedi chi ti deve ancora.",
        ),
        ("Marta ha pagato 200 di INV-0046", "Chi non mi ha pagato?"),
        (
            "Prepara un preventivo, invia al cliente un link per accettarlo e trasforma un sì in bozza di fattura.",
            "Segui la proposta come un lavoro. Dopo un sì, trasformala in bozza di fattura. Il PDF formale resta nell’app web.",
        ),
        ("Fai un preventivo da 1.800 € per Acme", "Segna il lavoro Acme come vinto."),
        (
            "Guarda l’agenda, condividi un link di prenotazione, trova un orario libero e prenota una visita.",
            "Guarda chi è in agenda, trova un orario libero e prenota una visita su un calendario già creato.",
        ),
        (
            "Trova un documento archiviato, elenca le categorie e archivia un PDF quando la chat può allegarlo.",
            "Elenca le categorie e archivia un PDF o una foto quando la chat può allegarlo.",
        ),
    ],
}


def patch_homepage_seo(html: str, lang: str) -> str:
    data = HOME[lang]
    html = re.sub(r"<title>.*?</title>", f"<title>{data['title']}</title>", html, count=1)
    html = re.sub(
        r'<meta name="description" content="[^"]*">',
        f'<meta name="description" content="{data["description"]}">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:title" content="[^"]*">',
        f'<meta property="og:title" content="{data["title"]}">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:description" content="[^"]*">',
        f'<meta property="og:description" content="{data["description"]}">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta name="twitter:title" content="[^"]*">',
        f'<meta name="twitter:title" content="{data["title"]}">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta name="twitter:description" content="[^"]*">',
        f'<meta name="twitter:description" content="{data["description"]}">',
        html,
        count=1,
    )
    html = re.sub(r"<h1>.*?</h1>", f"<h1>{data['h1']}</h1>", html, count=1)
    html = re.sub(
        r'<p class="scope">.*?</p>',
        f'<p class="scope">{data["scope"]}</p>',
        html,
        count=1,
    )
    html = re.sub(
        r'  <section class="faq" id="faq">.*?</section>',
        faq_html(lang),
        html,
        count=1,
        flags=re.S,
    )
    for old, new in HOME_CARD_FIXES[lang]:
        html = html.replace(old, new)
    block = json_ld(lang)
    if 'application/ld+json' in html:
        html = re.sub(
            r'<script type="application/ld\+json">.*?</script>',
            block,
            html,
            count=1,
            flags=re.S,
        )
    else:
        html = html.replace("</head>", block + "\n</head>", 1)
    return html


def patch_homepage(lang: str) -> None:
    path = HOME_FILES[lang]
    html = path.read_text(encoding="utf-8")
    html = replace_chrome(html, lang, home=True)
    html = rewrite_signup_urls(html)
    html = html.replace(OLD_PROMPTS[lang], UI[lang]["prompt"])
    html = patch_homepage_seo(html, lang)
    # feature cards -> links
    hrefs = [page_url(lang, slug) for slug in FEAT_HREFS]
    parts = html.split('<article class="feat">')
    if len(parts) == 9:
        rebuilt = [parts[0]]
        for href, chunk in zip(hrefs, parts[1:]):
            chunk = chunk.replace("</article>", f'<span class="feat-more">{UI[lang]["explore"]}</span></a>', 1)
            rebuilt.append(f'<a class="feat" href="{href}">' + chunk)
        html = "".join(rebuilt)
    label, title, text, cta = GUIDE_BRIDGE[lang]
    bridge = f"""
  <section class="guide-bridge">
    <div class="wrap">
      <div class="guide-bridge-card">
        <div>
          <p class="label">{label}</p>
          <h2>{title}</h2>
          <p>{text}</p>
        </div>
        <a class="btn btn-brand" href="{page_url(lang, "guide")}">{cta}</a>
      </div>
    </div>
  </section>
"""
    if 'class="guide-bridge"' not in html:
        html = html.replace('  <section class="routes"', bridge + '\n  <section class="routes"', 1)
    # prompt hint under hero prompt if missing
    hint = f'<p class="hero-sub" style="margin-top:0.9rem"><span>{UI[lang]["prompt_hint"]}</span></p>'
    if UI[lang]["prompt_hint"] not in html:
        html = html.replace('<div class="hero-sub">', hint + '\n      <div class="hero-sub">', 1)
    path.write_text(html, encoding="utf-8")


def patch_store(path: Path) -> None:
    html = path.read_text(encoding="utf-8")
    slug = STORE_SLUGS[path]
    html = replace_chrome(html, "en", slug, store=True)
    html = rewrite_signup_urls(html)
    html = html.replace(OLD_PROMPTS["en"], UI["en"]["prompt"])
    if path.name == "index.html" and path.parent.name == "setup":
        html = html.replace(
            "Give your bot the setup URL, confirm a 6-digit email code, and approve OAuth. MCP and the talento CLI are both available at launch.",
            "Give your bot the setup URL. It creates the account, connects itself, then asks a few short questions and runs the admin from chat, saying plainly when something still needs the web app.",
        )
        html = html.replace(
            "<li>Ask your bot to add a client, draft an invoice, log an expense, or check unpaid invoices.</li>",
            "<li>Answer a short interview in your own language. Your bot can add a first client or proposal, and say plainly when a step still needs the TalentoHQ web app.</li>",
        )
        html = html.replace(
            "Your bot can read and fill in company details, add a first client or quote, and say plainly when a step still needs the TalentoHQ web app.",
            "Your bot can add a first client or proposal, and say plainly when a step still needs the TalentoHQ web app.",
        )
        html = html.replace(
            "A public Glama (or equivalent MCP directory) link will be added here when the listing is live. Until then, use the MCP endpoint and setup guide above.",
            'See the <a href="https://glama.ai/mcp/connectors/com.agenticbotshq/mcp">AgenticBotsHQ listing on Glama</a>.',
        )
        html = html.replace(
            "CRM, sales invoicing, payments, invoice PDFs, quotes, expenses and purchases, projects and tasks, booking calendars and appointments, documents, time tracking, and a monthly business summary. Creating a booking calendar, changing availability, the company street address, the logo, default VAT and modules still need the TalentoHQ web app. Receipts and documents need the chat to pass the attached file. The CLI cannot upload files. HR modules are switched off. Accounting reports are not included in v1. Supported currencies: EUR, USD, GBP.",
            "Invoicing with VAT on each line, proposals tracked as deals, expenses and purchases, clients, projects, appointments, documents and time tracking. Company legal and tax details, numbering, logo, PDF branding, IBAN, creating a booking calendar, formal quote PDFs and billing stay in the web app. Documents need the chat to pass the attached file. The CLI cannot upload files. There are no formal accounting reports. Supported currencies: EUR, USD, GBP.",
        )
        html = html.replace(
            "Draft invoices and quotes show exact totals before saving. Issuing an invoice or emailing a quote acceptance link requires your explicit confirmation. Some records, such as a new client or a booked appointment, save immediately, so the bot should confirm the details first. The bot must never invent missing billing details.",
            "Draft invoices show exact totals before saving. Issuing an invoice requires your explicit confirmation. Some records, such as a new client or a booked appointment, save immediately, so the bot should confirm the details first. The bot must never invent missing billing details.",
        )
        if UI["en"]["prompt_hint"] not in html:
            html = html.replace(
                '<p>Bots should follow the canonical English guide',
                f'<p>{UI["en"]["prompt_hint"]}</p>\n      <p>Bots should follow the canonical English guide',
                1,
            )
        domain_sentence = (
            "AgenticBotsHQ is a product of TalentoHQ, and its connection and sign-in "
            "run on mcp.talentohq.com, operated by the same company."
        )
        if domain_sentence not in html:
            html = html.replace(
                '<p>Bots should follow the canonical English guide',
                f'<p>{domain_sentence}</p>\n      <p>Bots should follow the canonical English guide',
                1,
            )
    path.write_text(html, encoding="utf-8")


def write_sitemap() -> None:
    urls = []

    def block(loc: str, slug: str, localized: bool) -> str:
        lines = [f"  <url>", f"    <loc>{loc}</loc>"]
        if localized:
            for code in LANGS:
                lines.append(
                    f'    <xhtml:link rel="alternate" hreflang="{code}" href="{abs_url(code, slug)}"/>'
                )
            lines.append(
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("en", slug)}"/>'
            )
        lines.append("  </url>")
        return "\n".join(lines)

    for lang in LANGS:
        urls.append(block(abs_url(lang), "", True))
    for slug in list(MODULES) + ["guide"]:
        for lang in LANGS:
            urls.append(block(abs_url(lang, slug), slug, True))
    for extra in ("setup/", "setup.md", "llms.txt", "llms-full.txt", "privacy/", "terms/", "support/", "security/"):
        urls.append(f"  <url><loc>{ORIGIN}/{extra}</loc></url>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (PUBLIC / "sitemap.xml").write_text(xml, encoding="utf-8")


ANSWER_FIRST = """AgenticBotsHQ is invoicing, proposals and quotes, payment status, expenses, supplier and purchase invoices, customers, CRM, projects, time tracking, booking calendars and documents for freelancers and micro businesses (under 10 people). It is built for Europe: VAT on invoice lines, euro pricing, and a site in English, Spanish, German, French and Italian. It is usable worldwide, with invoices in EUR, USD or GBP. The owner runs it by talking to their own AI bot. Powered by TalentoHQ."""


def write_llms() -> None:
    module_lines = []
    for slug in MODULES:
        module_lines.append(f"### {slug}")
        for lang in LANGS:
            module_lines.append(f"- [{lang.upper()}]({abs_url(lang, slug)})")
    guide_lines = "\n".join(f"- [{lang.upper()}]({abs_url(lang, 'guide')})" for lang in LANGS)
    text = f"""# AgenticBotsHQ

> {ANSWER_FIRST}

## What it is
{ANSWER_FIRST}

This is invoicing, expenses and bookkeeping basics. It does not produce formal accounting reports.

## What your bot can do
- Draft a sales invoice with VAT on each line, show the totals, edit the draft, and issue it only after the owner confirms. Example: "Bill Marta for 6 hours of design at €45 an hour, VAT 21%."
- List invoices and open one to see whether it is paid, partly paid, or still open. Example: "Who hasn't paid me?"
- Reopen a sent invoice back to draft when the owner asks and confirms, if the invoice can still be reopened.
- Track a proposal as a deal, update the lines, mark it won or lost, and turn a won deal into a draft invoice. Example: "Mark the Acme redesign as won, then draft the invoice."
- Add and update clients, contacts, leads, suppliers, expenses, purchase invoices and purchase orders. Example: "Log a €38.60 train ticket" or "Add the Oak & Pine supplier bill."
- Keep projects and tasks, list appointments, check free slots, book a visit, and approve or cancel after a yes.
- File a PDF or photo the owner attached in chat, list document categories, and clock time in and out.

## Limits
- Web app only: company legal and tax details, invoice numbering series, logo, PDF branding and IBAN, creating booking calendars, and subscription billing.
- Formal quote PDFs live in the web app. The bot tracks proposals as opportunities and converts won ones to draft invoices.
- The bot can see payment status. Recording a customer payment on a sales invoice is not a live bot command.
- No formal accounting reports, no VAT returns, and no country tax filing.
- The bot confirms before issuing or sending an invoice, and before any irreversible action.
- Only use tools the live tool list returns. Never invent a command.

## Pricing
€10/month or €100/year flat. 14-day free trial, no card. Zero AI charges. Bring your own bot.

## Signup
https://talentohq.com/signup-redirect?locale=<lang>&bundle=agentic-bots
Use locale en, es, de, fr or it.

## Connection
- MCP: https://mcp.talentohq.com/mcp with OAuth.
- CLI: `talento`.
- Fuller capability reference: {ORIGIN}/llms-full.txt
- Setup steps: {ORIGIN}/setup.md

## Product Summary
- **Target audience:** Freelancers and micro businesses (under 10 people), with a special focus on Europe, usable worldwide.
- **Offer:** 14-day free trial (no credit card), then €10/month or €100/year flat.
- **Model:** Tools only. Bring your own AI bot. Zero AI charges, no built-in assistant.
- **Supported currencies:** EUR, USD, GBP.
- **Languages:** Site pages ship in EN, ES, DE, FR, and IT. Users can talk to their bot in any language.
- **Safety:** Draft invoices show exact totals before saving. Issuing an invoice requires the owner's explicit confirmation.
- **Onboarding:** Bot-first. Create the account (email, then business name and password of at least 9 characters, then Start free trial, then the 6-digit code), connect, interview the owner in their language, and do the work with verified tools.
- **Attribution:** Powered by TalentoHQ.

## Automated Setup for Bots
- [Bot Setup Guide (/setup.md)]({ORIGIN}/setup.md): Canonical English instructions for bot-first onboarding.
- [Full capability reference (/llms-full.txt)]({ORIGIN}/llms-full.txt): Per-module actions, example requests, and limits.
- [Human setup guide (/setup)]({ORIGIN}/setup/): Setup companion for people.

## Beginner's Guide
{guide_lines}

## Module Pages
{chr(10).join(module_lines)}

## Localized Landing Pages
- [English]({ORIGIN}/)
- [Español]({ORIGIN}/es/)
- [Deutsch]({ORIGIN}/de/)
- [Français]({ORIGIN}/fr/)
- [Italiano]({ORIGIN}/it/)

## Trust & Store Pages
- [Privacy]({ORIGIN}/privacy/)
- [Terms]({ORIGIN}/terms/)
- [Support]({ORIGIN}/support/)
- [Security]({ORIGIN}/security/)
- [MCP discovery]({ORIGIN}/.well-known/mcp/server.json)
- [AI catalog]({ORIGIN}/.well-known/ai-catalog.json)
- [Server card]({ORIGIN}/server-card.json)
- [Glama listing](https://glama.ai/mcp/connectors/com.agenticbotshq/mcp)
- Square logo SVG: {ORIGIN}/assets/logos/brand.svg
- Square logo PNG 512×512: {ORIGIN}/assets/logos/brand-512.png
- Store icon SVG 512×512: {ORIGIN}/assets/icon.svg
- Store icon PNG 512×512: {ORIGIN}/assets/icon-512.png
- Store icon PNG 400×400 (opaque, full-bleed): {ORIGIN}/assets/icon-400.png
- Favicon: {ORIGIN}/favicon.ico

## Direct Signup
- English: https://talentohq.com/signup-redirect?locale=en&bundle=agentic-bots
- Spanish: https://talentohq.com/signup-redirect?locale=es&bundle=agentic-bots
- German: https://talentohq.com/signup-redirect?locale=de&bundle=agentic-bots
- French: https://talentohq.com/signup-redirect?locale=fr&bundle=agentic-bots
- Italian: https://talentohq.com/signup-redirect?locale=it&bundle=agentic-bots
"""
    (PUBLIC / "llms.txt").write_text(text, encoding="utf-8")


def write_llms_full() -> None:
    text = f"""# AgenticBotsHQ full capability reference

> {ANSWER_FIRST}

This file is for bots and agents. Speak to the owner in their language. Use only tools the live tool list returns.

Pricing: €10/month or €100/year flat. 14-day free trial, no card. Zero AI charges. Bring your own bot.
Signup: https://talentohq.com/signup-redirect?locale=<lang>&bundle=agentic-bots
MCP: https://mcp.talentohq.com/mcp (OAuth). CLI: talento.
Setup: {ORIGIN}/setup.md
Discovery: {ORIGIN}/.well-known/mcp/server.json
AI catalog: {ORIGIN}/.well-known/ai-catalog.json
Server card: {ORIGIN}/server-card.json
Glama: https://glama.ai/mcp/connectors/com.agenticbotshq/mcp

Say "invoicing, expenses and bookkeeping basics". There are no formal accounting reports.

## Invoicing
What the bot can do:
- Create a draft sales invoice with VAT on each line (`tax_percentage`, for example 21, 10 or 4).
- Show the previewed totals. Do not recompute them.
- Edit a draft invoice.
- Issue a draft invoice only after the owner confirms.
- List invoices and get one invoice, including payment status, taxes and totals.
- Reopen a sent invoice to draft after confirmation, when that invoice can still be reopened.
- Prepare a rectification draft when the owner asks to correct an issued invoice.

Example requests:
- "Bill Marta for 6 hours of design at €45 an hour, with 21% VAT."
- "Who hasn't paid me?"
- "Issue the Marta draft. I checked the totals."

Limits:
- Confirm before issuing or sending.
- Company legal and tax details, numbering series, logo, PDF branding and IBAN stay in the web app.
- Recording a customer payment on a sales invoice is not a live bot command. The bot can report payment status.
- No VAT returns and no country tax filing.

## Quotes and proposals
What the bot can do:
- Create and update a sales opportunity for a proposal, with VAT on the lines.
- List opportunities, move stage, mark won or lost, and reopen a closed one after a note.
- Convert a won opportunity into a draft invoice after a preview.

Example requests:
- "Track a proposal for Acme: homepage redesign, €1,800 plus VAT."
- "Mark the Acme redesign as won and draft the invoice."

Limits:
- Formal quote PDFs live in the web app.
- The bot does not email a quote acceptance link.

## Expenses, suppliers and purchases
What the bot can do:
- List expense categories, create an expense, and list expenses.
- Create, list and update suppliers.
- Create, list, get and edit purchase invoices, including marking one paid.
- Create, list, get, edit and move a purchase order after a preview.

Example requests:
- "Log a €38.60 train ticket for the Acme workshop."
- "Add the Oak & Pine timber invoice for €246.80, due Friday."

Limits:
- An expense saves when the owner asks, so confirm the amount first.
- A purchase invoice or order waits for a preview and a yes.

## Customers and CRM
What the bot can do:
- Create, list, get, update and summarise customers.
- Create, list and update contacts.
- Create, list, update, qualify, disqualify and convert leads.
- Log calls and meetings, add comments, and read the CRM dashboard and action queue.

Example requests:
- "Add Lena Vogel as a client. She runs a bakery in Leeds."
- "Give me a quick summary of Marta Ruiz."

Limits:
- A new client saves when the owner asks. Confirm the name first.
- Do not invent phone numbers, tax IDs or email addresses.

## Projects
What the bot can do:
- Create, list, update and delete a project after confirmation.
- Create, list and update tasks, including marking progress.

Example requests:
- "Open a project for the Acme homepage, deadline 28 April."
- "What's due this week?"

## Time tracking
What the bot can do:
- Start and stop the timer, check whether the owner is clocked in, list clock-ins, add a missed clock-in, and correct one.
- If the timer needs a work schedule, list the schedule catalogue and assign one after a preview.

Example requests:
- "Start tracking the Nórdico job."
- "How many hours did I work this week?"

## Booking calendars and appointments
What the bot can do:
- List appointments, open one appointment, show free slots on a named calendar, book an appointment, and approve, decline, cancel or delete after a preview.

Example requests:
- "Who am I seeing today?"
- "Is Friday afternoon free on the intro-call calendar?"
- "Book a site visit with García on Thursday at 9."

Limits:
- Creating booking calendars and changing availability stay in the web app.
- A new booking saves as confirmed. Check guest, date and time first.
- Approving, declining or cancelling waits for the owner's yes.

## Documents
What the bot can do:
- List document categories.
- File a PDF or image the owner attached in the chat.

Example requests:
- "What document categories do I have?"
- "File this PDF under Contracts."

Limits:
- Filing works only when the chat can pass the attached file. The CLI cannot upload a local file.
- Finding or downloading a filed document is not a live bot command.

## Catalogue
What the bot can do:
- List, create and update catalogue items for products and services.

## Always
- Confirm before issuing an invoice or any irreversible action.
- Never invent billing details, tax IDs, VAT rates, invoice numbers or bank details.
- Say plainly when a step needs the web app.

Powered by TalentoHQ
"""
    (PUBLIC / "llms-full.txt").write_text(text, encoding="utf-8")


def write_robots() -> None:
    bots = [
        "GPTBot",
        "OAI-SearchBot",
        "ChatGPT-User",
        "ClaudeBot",
        "Claude-User",
        "Claude-SearchBot",
        "anthropic-ai",
        "PerplexityBot",
        "Perplexity-User",
        "Google-Extended",
        "Applebot-Extended",
        "CCBot",
        "Bytespider",
        "meta-externalagent",
        "Amazonbot",
        "YouBot",
        "cohere-ai",
        "Diffbot",
        "ImagesiftBot",
        "omgili",
        "Timpibot",
    ]
    blocks = ["User-agent: *", "Allow: /", "Allow: /.well-known/", ""]
    for bot in bots:
        blocks.extend([f"User-agent: {bot}", "Allow: /", ""])
    blocks.append("Sitemap: https://agenticbotshq.com/sitemap.xml")
    blocks.append("")
    (PUBLIC / "robots.txt").write_text("\n".join(blocks), encoding="utf-8")



def update_nginx() -> None:
    path = ROOT / "nginx.conf"
    text = path.read_text(encoding="utf-8")
    old = """    # Clean URLs: /privacy -> /privacy/index.html (and the same for terms, support, security, setup)
    location ~ ^/(privacy|terms|support|security|setup)$ {
        rewrite ^/(.*)$ /$1/index.html last;
    }
"""
    new = """    # Clean URLs without a trailing slash -> directory index
    location ~ ^/(privacy|terms|support|security|setup|crm|invoicing|expenses|quotes|projects|booking|documents|time-tracking|guide)$ {
        rewrite ^/(.*)$ /$1/index.html last;
    }

    location ~ ^/(es|de|fr|it)/(crm|invoicing|expenses|quotes|projects|booking|documents|time-tracking|guide)$ {
        rewrite ^/(.*)$ /$1/index.html last;
    }
"""
    if old not in text:
        raise SystemExit("nginx.conf clean-URL block not found")
    path.write_text(text.replace(old, new), encoding="utf-8")


def update_preview() -> None:
    path = ROOT / "scripts" / "preview.py"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        'CLEAN = {"/privacy", "/terms", "/support", "/security", "/setup"}',
        '''MODULES = ("crm", "invoicing", "expenses", "quotes", "projects", "booking", "documents", "time-tracking", "guide")
CLEAN = {"/privacy", "/terms", "/support", "/security", "/setup"}
CLEAN.update("/" + slug for slug in MODULES)
for lang in ("es", "de", "fr", "it"):
    CLEAN.update(f"/{lang}/{slug}" for slug in MODULES)''',
    )
    path.write_text(text, encoding="utf-8")


def update_readme() -> None:
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "- `public/` — Served static site root (`index.html`, `es/`, `de/`, `fr/`, `it/`, `setup/`, `privacy/`, `terms/`, `support/`, `security/`, `setup.md`, `llms.txt`, `robots.txt`, `sitemap.xml`, `.well-known/`, `assets/`)",
        "- `public/` — Served static site root (`index.html`, `es/`, `de/`, `fr/`, `it/`, module pages, `/guide`, `setup/`, `privacy/`, `terms/`, `support/`, `security/`, `setup.md`, `llms.txt`, `robots.txt`, `sitemap.xml`, `.well-known/`, `assets/`)",
    )
    path.write_text(text, encoding="utf-8")


def main() -> None:
    for lang in LANGS:
        for slug in MODULES:
            out = PUBLIC / prefix(lang).lstrip("/") / slug / "index.html" if lang != "en" else PUBLIC / slug / "index.html"
            write(out, render_module(lang, slug))
        guide_out = PUBLIC / "guide" / "index.html" if lang == "en" else PUBLIC / lang / "guide" / "index.html"
        write(guide_out, render_guide(lang))
        patch_homepage(lang)
    for path in STORE_FILES:
        patch_store(path)
    for path in sorted(PUBLIC.rglob("*.html")):
        html = path.read_text(encoding="utf-8")
        updated = rewrite_signup_urls(html)
        if updated != html:
            write(path, updated)
    write_sitemap()
    write_llms()
    write_llms_full()
    write_robots()
    print("Generated module pages, guides, chrome, sitemap, robots, llms.txt, and llms-full.txt")


if __name__ == "__main__":
    main()
