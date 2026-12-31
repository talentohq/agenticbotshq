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
    return f"""{head(lang, slug, data["title"], data["description"])}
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
    return f"""{head(lang, "guide", data["title"], data["description"])}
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


def patch_homepage(lang: str) -> None:
    path = HOME_FILES[lang]
    html = path.read_text(encoding="utf-8")
    html = replace_chrome(html, lang, home=True)
    html = rewrite_signup_urls(html)
    html = html.replace(OLD_PROMPTS[lang], UI[lang]["prompt"])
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
            "<li>Answer a short interview in your own language. Your bot then adds a first client, supplier or project if you want, and tells you which settings still need the TalentoHQ web app.</li>",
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
    for extra in ("setup/", "setup.md", "llms.txt", "privacy/", "terms/", "support/", "security/"):
        urls.append(f"  <url><loc>{ORIGIN}/{extra}</loc></url>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (PUBLIC / "sitemap.xml").write_text(xml, encoding="utf-8")


def write_llms() -> None:
    module_lines = []
    for slug in MODULES:
        module_lines.append(f"### {slug}")
        for lang in LANGS:
            module_lines.append(f"- [{lang.upper()}]({abs_url(lang, slug)})")
    guide_lines = "\n".join(f"- [{lang.upper()}]({abs_url(lang, 'guide')})" for lang in LANGS)
    text = f"""# AgenticBotsHQ

> CRM, invoicing, expenses, quotes, projects, booking calendars, documents, and time tracking — managed by your own AI bot in any language. Powered by TalentoHQ.

## Product Summary
- **Target audience:** Sole traders, freelancers, and micro businesses (<10 people) worldwide who already use an AI bot.
- **Offer:** 14-day free trial (no credit card), then €10/month or €100/year flat.
- **Model:** Tools only — bring your own AI bot. €0 AI credits, €0 usage charges, no built-in assistant.
- **Supported currencies:** EUR, USD, GBP.
- **Languages:** Site pages ship in EN, ES, DE, FR, and IT; users can talk to their bot in any language worldwide.
- **v1 scope:** CRM, sales invoicing (draft, issue, unpaid lookups), expenses and purchases, proposals tracked as deals, projects and tasks, appointments on existing calendars, document categories and filing when the chat can attach a file, and time tracking. HR modules are switched off; accounting reports are not in v1.
- **Safety:** Draft invoices preview exact server-calculated totals before saving, and issuing requires explicit owner confirmation. Many CRM, project, task and expense records save as soon as the owner asks. Sales invoice payments, invoice PDFs, quote PDFs, booking calendars, company settings and opening filed documents stay in the TalentoHQ web app.
- **Onboarding:** Bot-first. Create the account (email, then business name and password of at least 9 characters, then Start free trial, then the 6-digit code), connect, interview the owner in their language, and do the work with verified tools. Say plainly when something still needs the TalentoHQ web app.
- **Attribution:** Powered by TalentoHQ.

## Automated Setup for Bots
- [Bot Setup Guide (/setup.md)]({ORIGIN}/setup.md): Canonical English instructions for bot-first onboarding: signup in order (email, business name and password, Start free trial, 6-digit code), MCP or CLI connection, tool discovery, guided interview, daily recipes for CRM, invoices, expenses, deals, appointments, projects, documents and time tracking, and a web-app checklist for company legal details, currency/VAT/invoice series, logo and bank details, invoice payments and PDFs, quote documents, public booking calendars, file limits, and subscription billing.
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
    print("Generated module pages, guides, chrome, sitemap, and llms.txt")


if __name__ == "__main__":
    main()
