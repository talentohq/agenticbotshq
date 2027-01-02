"""Shared chrome, URLs, and page shells for the static marketing site."""
from html import escape

LANGS = ("en", "es", "de", "fr", "it")
MODULES = (
    "crm",
    "invoicing",
    "expenses",
    "quotes",
    "projects",
    "booking",
    "documents",
    "time-tracking",
)
ORIGIN = "https://agenticbotshq.com"
OG_LOCALES = {
    "en": "en_US",
    "es": "es_ES",
    "de": "de_DE",
    "fr": "fr_FR",
    "it": "it_IT",
}

UI = {
    "en": {
        "skip": "Skip to content",
        "nav": "Main",
        "menu": "Menu",
        "modules": "Modules",
        "guide": "Guide",
        "pricing": "Pricing",
        "setup": "Setup",
        "langs": "Languages",
        "trial": "Start free trial",
        "trial_long": "Start 14-day free trial",
        "copy": "Copy for my bot",
        "copied": "Copied",
        "copy_failed": "Copy failed",
        "copy_prompt": "Copy",
        "prompt": "Set up my AgenticBotsHQ account and tailor it to my business using https://agenticbotshq.com/setup.md",
        "prompt_hint": "Your bot will create the account, then ask a few short questions and run the admin from chat.",
        "home": "/",
        "footer_blurb": "CRM, invoicing and business admin, run by your own AI bot.",
        "footer_modules": "Modules",
        "footer_learn": "Learn",
        "footer_trust": "Trust",
        "privacy": "Privacy",
        "terms": "Terms",
        "support": "Support",
        "security": "Security",
        "explore": "Explore →",
        "control_h2": "Nothing official goes out without your OK.",
        "related_h2": "Keep the rest of your admin connected.",
        "cta_h2": "Try it on your own business for 14 days.",
        "you_say": "You say",
        "bot_does": "Your bot",
        "control": "You stay in control",
        "related": "Works with",
        "guide_link": "New to AI bots? Read the beginner's guide",
        "home_label": "Home",
        "modules_label": "Modules",
        "pricing_note": "14-day free trial, no credit card. Then €10/month or €100/year. Tools only — bring your own bot.",
        "glama": "Listed on Glama",
    },
    "es": {
        "skip": "Saltar al contenido",
        "nav": "Principal",
        "menu": "Menú",
        "modules": "Módulos",
        "guide": "Guía",
        "pricing": "Precio",
        "setup": "Configuración",
        "langs": "Idioma",
        "trial": "Probar gratis",
        "trial_long": "Empezar prueba de 14 días",
        "copy": "Copiar para mi bot",
        "copied": "Copiado",
        "copy_failed": "Error al copiar",
        "copy_prompt": "Copiar",
        "prompt": "Configura mi cuenta de AgenticBotsHQ y adáptala a mi negocio usando https://agenticbotshq.com/setup.md",
        "prompt_hint": "Tu bot creará la cuenta, te hará unas preguntas breves y llevará la gestión desde el chat.",
        "home": "/es/",
        "footer_blurb": "CRM, facturación y gestión del negocio, a cargo de tu propio bot de IA.",
        "footer_modules": "Módulos",
        "footer_learn": "Aprender",
        "footer_trust": "Confianza",
        "privacy": "Privacidad",
        "terms": "Términos",
        "support": "Soporte",
        "security": "Seguridad",
        "explore": "Ver más →",
        "control_h2": "Nada oficial sale sin tu visto bueno.",
        "related_h2": "Deja el resto de la gestión conectado.",
        "cta_h2": "Pruébalo en tu propio negocio durante 14 días.",
        "you_say": "Tú dices",
        "bot_does": "Tu bot",
        "control": "Tú tienes el control",
        "related": "Encaja con",
        "guide_link": "¿Nuevo con los bots de IA? Lee la guía para empezar",
        "home_label": "Inicio",
        "modules_label": "Módulos",
        "pricing_note": "14 días de prueba, sin tarjeta. Después 10 €/mes o 100 €/año. Solo herramientas: tú traes tu bot.",
        "glama": "En Glama",
    },
    "de": {
        "skip": "Zum Inhalt springen",
        "nav": "Hauptnavigation",
        "menu": "Menü",
        "modules": "Module",
        "guide": "Leitfaden",
        "pricing": "Preise",
        "setup": "Einrichtung",
        "langs": "Sprache",
        "trial": "Kostenlos testen",
        "trial_long": "14 Tage kostenlos testen",
        "copy": "Für Bot kopieren",
        "copied": "Kopiert",
        "copy_failed": "Kopieren fehlgeschlagen",
        "copy_prompt": "Kopieren",
        "prompt": "Richte mein AgenticBotsHQ-Konto ein und passe es an mein Geschäft an – mit https://agenticbotshq.com/setup.md",
        "prompt_hint": "Ihr Bot legt das Konto an, stellt ein paar kurze Fragen und führt die Verwaltung im Chat.",
        "home": "/de/",
        "footer_blurb": "CRM, Rechnungen und Büroarbeit, gesteuert über Ihren eigenen KI-Bot.",
        "footer_modules": "Module",
        "footer_learn": "Lernen",
        "footer_trust": "Vertrauen",
        "privacy": "Datenschutz",
        "terms": "AGB",
        "support": "Support",
        "security": "Sicherheit",
        "explore": "Zum Modul →",
        "control_h2": "Nichts Offizielles geht ohne Ihr OK raus.",
        "related_h2": "Halten Sie den Rest Ihrer Verwaltung verbunden.",
        "cta_h2": "Testen Sie es 14 Tage in Ihrem eigenen Geschäft.",
        "you_say": "Sie sagen",
        "bot_does": "Ihr Bot",
        "control": "Sie behalten die Kontrolle",
        "related": "Passt zu",
        "guide_link": "Neu bei KI-Bots? Lesen Sie den Einsteigerleitfaden",
        "home_label": "Start",
        "modules_label": "Module",
        "pricing_note": "14 Tage kostenlos, ohne Kreditkarte. Danach 10 €/Monat oder 100 €/Jahr. Nur Werkzeuge — Sie bringen Ihren Bot mit.",
        "glama": "Auf Glama gelistet",
    },
    "fr": {
        "skip": "Aller au contenu",
        "nav": "Navigation principale",
        "menu": "Menu",
        "modules": "Modules",
        "guide": "Guide",
        "pricing": "Tarif",
        "setup": "Configuration",
        "langs": "Langue",
        "trial": "Essai gratuit",
        "trial_long": "Commencer l'essai de 14 jours",
        "copy": "Copier pour mon bot",
        "copied": "Copié",
        "copy_failed": "Échec de la copie",
        "copy_prompt": "Copier",
        "prompt": "Configure mon compte AgenticBotsHQ et adapte-le à mon activité avec https://agenticbotshq.com/setup.md",
        "prompt_hint": "Votre bot crée le compte, pose quelques questions courtes et gère l’admin depuis le chat.",
        "home": "/fr/",
        "footer_blurb": "CRM, facturation et gestion d'activité, pilotés par votre propre bot d'IA.",
        "footer_modules": "Modules",
        "footer_learn": "Découvrir",
        "footer_trust": "Confiance",
        "privacy": "Confidentialité",
        "terms": "Conditions",
        "support": "Support",
        "security": "Sécurité",
        "explore": "Découvrir →",
        "control_h2": "Rien d'officiel ne part sans votre accord.",
        "related_h2": "Gardez le reste de votre gestion relié.",
        "cta_h2": "Essayez-le 14 jours sur votre propre activité.",
        "you_say": "Vous dites",
        "bot_does": "Votre bot",
        "control": "Vous gardez la main",
        "related": "Fonctionne avec",
        "guide_link": "Nouveau avec les bots d'IA ? Lisez le guide débutant",
        "home_label": "Accueil",
        "modules_label": "Modules",
        "pricing_note": "Essai de 14 jours, sans carte. Puis 10 €/mois ou 100 €/an. Uniquement les outils — vous apportez votre bot.",
        "glama": "Référencé sur Glama",
    },
    "it": {
        "skip": "Vai al contenuto",
        "nav": "Navigazione principale",
        "menu": "Menu",
        "modules": "Moduli",
        "guide": "Guida",
        "pricing": "Prezzi",
        "setup": "Configurazione",
        "langs": "Lingua",
        "trial": "Prova gratuita",
        "trial_long": "Inizia la prova di 14 giorni",
        "copy": "Copia per il mio bot",
        "copied": "Copiato",
        "copy_failed": "Errore di copia",
        "copy_prompt": "Copia",
        "prompt": "Configura il mio account AgenticBotsHQ e adattalo alla mia attività usando https://agenticbotshq.com/setup.md",
        "prompt_hint": "Il tuo bot crea l'account, ti fa poche domande brevi e gestisce l’amministrazione dalla chat.",
        "home": "/it/",
        "footer_blurb": "CRM, fatturazione e gestione dell'attività, affidati al tuo bot di IA.",
        "footer_modules": "Moduli",
        "footer_learn": "Impara",
        "footer_trust": "Fiducia",
        "privacy": "Privacy",
        "terms": "Termini",
        "support": "Supporto",
        "security": "Sicurezza",
        "explore": "Scopri →",
        "control_h2": "Niente di ufficiale parte senza il tuo OK.",
        "related_h2": "Tieni collegato il resto della gestione.",
        "cta_h2": "Provalo per 14 giorni sulla tua attività.",
        "you_say": "Tu dici",
        "bot_does": "Il tuo bot",
        "control": "Il controllo resta tuo",
        "related": "Si collega a",
        "guide_link": "Nuovo con i bot di IA? Leggi la guida per principianti",
        "home_label": "Home",
        "modules_label": "Moduli",
        "pricing_note": "14 giorni di prova, senza carta. Poi 10 €/mese o 100 €/anno. Solo strumenti: il bot lo porti tu.",
        "glama": "Presente su Glama",
    },
}

MODULE_NAV = {
    "en": {
        "crm": ("CRM", "Clients, contacts and follow-ups"),
        "invoicing": ("Invoicing", "Drafts, VAT lines and who still owes you"),
        "expenses": ("Expenses", "Receipts, bills and suppliers"),
        "quotes": ("Quotes", "Proposals tracked until a yes becomes a draft invoice"),
        "projects": ("Projects", "Tasks, deadlines and open work"),
        "booking": ("Booking", "Appointments and free times"),
        "documents": ("Documents", "File a PDF or photo from chat"),
        "time-tracking": ("Time tracking", "Clock-ins and worked hours"),
    },
    "es": {
        "crm": ("CRM", "Clientes, contactos y seguimientos"),
        "invoicing": ("Facturación", "Borradores, IVA en cada línea y quién te debe"),
        "expenses": ("Gastos", "Tickets, facturas y proveedores"),
        "quotes": ("Presupuestos", "Propuestas seguidas hasta que un sí pasa a factura"),
        "projects": ("Proyectos", "Tareas, plazos y trabajo abierto"),
        "booking": ("Reservas", "Citas y huecos libres"),
        "documents": ("Documentos", "Archivar un PDF o una foto desde el chat"),
        "time-tracking": ("Control horario", "Fichajes y horas trabajadas"),
    },
    "de": {
        "crm": ("CRM", "Kunden, Kontakte und Nachfassen"),
        "invoicing": ("Rechnungen", "Entwürfe, MwSt.-Zeilen und offene Beträge"),
        "expenses": ("Ausgaben", "Belege, Rechnungen und Lieferanten"),
        "quotes": ("Angebote", "Angebote führen, bis ein Ja zum Entwurf wird"),
        "projects": ("Projekte", "Aufgaben, Fristen und offene Arbeit"),
        "booking": ("Buchungen", "Termine und freie Zeiten"),
        "documents": ("Dokumente", "Ein PDF oder Foto aus dem Chat ablegen"),
        "time-tracking": ("Zeiterfassung", "Einstempeln und Arbeitsstunden"),
    },
    "fr": {
        "crm": ("CRM", "Clients, contacts et relances"),
        "invoicing": ("Facturation", "Brouillons, TVA par ligne et impayés"),
        "expenses": ("Dépenses", "Justificatifs, factures et fournisseurs"),
        "quotes": ("Devis", "Propositions suivies jusqu’au brouillon de facture"),
        "projects": ("Projets", "Tâches, échéances et travail ouvert"),
        "booking": ("Réservations", "Rendez-vous et créneaux libres"),
        "documents": ("Documents", "Classer un PDF ou une photo depuis le chat"),
        "time-tracking": ("Suivi du temps", "Pointages et heures travaillées"),
    },
    "it": {
        "crm": ("CRM", "Clienti, contatti e follow-up"),
        "invoicing": ("Fatturazione", "Bozze, IVA su ogni riga e chi ti deve"),
        "expenses": ("Spese", "Ricevute, fatture e fornitori"),
        "quotes": ("Preventivi", "Proposte seguite fino alla bozza di fattura"),
        "projects": ("Progetti", "Attività, scadenze e lavoro aperto"),
        "booking": ("Prenotazioni", "Appuntamenti e orari liberi"),
        "documents": ("Documenti", "Archiviare un PDF o una foto dalla chat"),
        "time-tracking": ("Registrazione ore", "Timbrature e ore lavorate"),
    },
}


def prefix(lang):
    return "" if lang == "en" else f"/{lang}"


def page_url(lang, slug=""):
    base = prefix(lang)
    if not slug:
        return f"{base}/" if base else "/"
    return f"{base}/{slug}/"


def abs_url(lang, slug=""):
    path = page_url(lang, slug)
    return ORIGIN + (path if path != "/" else "/")


def signup(lang):
    return f"https://talentohq.com/signup-redirect?locale={lang}&bundle=agentic-bots"


def signup_href(lang):
    return escape(signup(lang), quote=True)


def lang_switch_urls(lang, slug, store=False):
    items = []
    for code in LANGS:
        if store:
            href = page_url(code)
        else:
            href = page_url(code, slug)
        current = ' aria-current="page"' if code == lang else ""
        items.append(f'<li><a href="{href}"{current} hreflang="{code}">{code.upper()}</a></li>')
    return "\n            ".join(items)


def hreflang_tags(slug, store=False):
    if store:
        return (
            f'<link rel="alternate" hreflang="en" href="{ORIGIN}{page_url("en", slug)}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{page_url("en", slug)}">'
        )
    lines = []
    for code in LANGS:
        lines.append(f'<link rel="alternate" hreflang="{code}" href="{abs_url(code, slug)}">')
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{abs_url("en", slug)}">')
    return "\n".join(lines)


def head(lang, slug, title, description, store=False, json_ld=""):
    canonical = ORIGIN + page_url("en" if store else lang, slug if not store else slug)
    if store:
        canonical = ORIGIN + page_url("en", slug)
    else:
        canonical = abs_url(lang, slug)
    locale = OG_LOCALES["en" if store else lang]
    html_lang = "en" if store else lang
    return f"""<!doctype html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}">
{hreflang_tags("" if store else slug, store=store) if not store else hreflang_tags(slug, store=True)}
<link rel="alternate" type="text/markdown" href="/setup.md" title="Automated bot setup guide">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AgenticBotsHQ">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{ORIGIN}/assets/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@agenticbotshq">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(description)}">
<meta name="twitter:image" content="{ORIGIN}/assets/og-card.png">
<link rel="stylesheet" href="/assets/styles.css">
<script src="/assets/app.js" defer></script>
{json_ld}
</head>"""


def header(lang, slug="", store=False, home=False):
    ui = UI[lang if not store else "en"]
    chrome_lang = "en" if store else lang
    ui = UI[chrome_lang]
    home_href = UI[chrome_lang]["home"]
    pricing_href = f"{home_href}#pricing" if not home else "#pricing"
    current_mod = slug if slug in MODULES else ""
    drop_items = []
    for key in MODULES:
        name, blurb = MODULE_NAV[chrome_lang][key]
        current = ' aria-current="page"' if key == current_mod else ""
        drop_items.append(
            f'<li><a href="{page_url(chrome_lang, key)}"{current}><b>{escape(name)}</b><span>{escape(blurb)}</span></a></li>'
        )
    langs = lang_switch_urls(chrome_lang, slug, store=store)
    return f"""<a class="skip-link" href="#main">{ui["skip"]}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{home_href}"><span class="mark" aria-hidden="true"></span>AgenticBotsHQ</a>
    <nav class="site-nav" aria-label="{ui["nav"]}">
      <button class="menu-button" type="button" popovertarget="site-menu" popovertargetaction="toggle" aria-controls="site-menu">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
        <span>{ui["menu"]}</span>
      </button>
      <div id="site-menu" class="site-menu" popover="auto">
        <ul class="nav-links">
          <li class="nav-drop">
            <button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="modules-menu">{ui["modules"]}
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
            </button>
            <ul id="modules-menu" class="nav-drop-panel">
              {"".join(drop_items)}
            </ul>
          </li>
          <li><a href="{page_url(chrome_lang, "guide")}">{ui["guide"]}</a></li>
          <li><a href="{pricing_href}">{ui["pricing"]}</a></li>
          <li><a href="/setup/">{ui["setup"]}</a></li>
        </ul>
        <div class="menu-meta">
          <ul class="langs" aria-label="{ui["langs"]}">
            {langs}
          </ul>
          <a class="btn btn-brand btn-sm menu-cta" href="{signup_href(chrome_lang)}">{ui["trial"]}</a>
        </div>
      </div>
      <div class="header-langs"><ul class="langs" aria-label="{ui["langs"]}">
            {langs}
          </ul></div>
      <a class="btn btn-brand btn-sm header-cta" href="{signup_href(chrome_lang)}">{ui["trial"]}</a>
    </nav>
  </div>
</header>"""


def footer(lang, slug="", store=False):
    chrome_lang = "en" if store else lang
    ui = UI[chrome_lang]
    home_href = ui["home"]
    module_links = "\n          ".join(
        f'<li><a href="{page_url(chrome_lang, key)}">{escape(MODULE_NAV[chrome_lang][key][0])}</a></li>'
        for key in MODULES
    )
    langs = lang_switch_urls(chrome_lang, slug, store=store)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-cols">
        <div class="footer-brand">
          <a class="brand" href="{home_href}"><span class="mark" aria-hidden="true"></span>AgenticBotsHQ</a>
          <p>{ui["footer_blurb"]}</p>
        </div>
        <nav class="footer-col" aria-label="{ui["footer_modules"]}">
          <h2>{ui["footer_modules"]}</h2>
          <ul>
          {module_links}
          </ul>
        </nav>
        <nav class="footer-col" aria-label="{ui["footer_learn"]}">
          <h2>{ui["footer_learn"]}</h2>
          <ul>
            <li><a href="{page_url(chrome_lang, "guide")}">{ui["guide"]}</a></li>
            <li><a href="/setup/">{ui["setup"]}</a></li>
            <li><a href="/setup.md">/setup.md</a></li>
            <li><a href="/llms.txt">/llms.txt</a></li>
            <li><a href="/llms-full.txt">/llms-full.txt</a></li>
          </ul>
        </nav>
        <nav class="footer-col" aria-label="{ui["footer_trust"]}">
          <h2>{ui["footer_trust"]}</h2>
          <ul>
            <li><a href="/privacy/">{ui["privacy"]}</a></li>
            <li><a href="/terms/">{ui["terms"]}</a></li>
            <li><a href="/support/">{ui["support"]}</a></li>
            <li><a href="/security/">{ui["security"]}</a></li>
          </ul>
        </nav>
      </div>
    </div>
    <div class="footer-bottom">
      <ul class="footer-langs" aria-label="{ui["langs"]}">
            {langs}
          </ul>
      <span class="footer-meta">
        <a class="glama-link" href="https://glama.ai/mcp/connectors/com.agenticbotshq/mcp">{ui["glama"]}</a>
        <span class="powered">Powered by <b>TalentoHQ</b></span>
      </span>
    </div>
  </div>
</footer>"""


def prompt_block(lang, prompt_id):
    ui = UI[lang]
    return f"""<div class="prompt">
          <span class="icon-spark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 2l2.1 6.4L20.5 10.5l-6.4 2.1L12 19l-2.1-6.4L3.5 10.5l6.4-2.1L12 2z"/></svg></span>
          <code id="{prompt_id}">{escape(ui["prompt"])}</code>
          <span class="copy">
            <button type="button" class="copy-button" command="--copy" commandfor="{prompt_id}" data-copied-label="{ui["copied"]}" data-failed-label="{ui["copy_failed"]}">{ui["copy"]}</button>
            <span class="tip" role="status"></span>
          </span>
        </div>"""
