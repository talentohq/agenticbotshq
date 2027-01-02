"""Titles, FAQs, and JSON-LD for marketing pages."""
from __future__ import annotations

import json
from html import escape

from site_chrome import ORIGIN, abs_url

HOME = {
    "en": {
        "title": "Invoicing software for freelancers and small businesses in Europe | AgenticBotsHQ",
        "description": "EU VAT invoicing, proposals, expenses and bookkeeping basics for freelancers and micro businesses. Your bot drafts invoices and waits for your OK. 14-day free trial, then €10/month.",
        "h1": 'Invoicing for freelancers in <span class="hl">Europe</span>, run by talking to your bot.',
        "scope": "Built for freelancers and teams under 10 in Europe, and usable worldwide with EUR, USD and GBP.",
        "faq_label": "FAQ",
        "faq_h2": "Straight answers.",
        "faqs": [
            (
                "Does it handle EU VAT?",
                "Yes. Your bot can put VAT on each invoice line, for example 21%, 10% or 4%, and the draft shows the VAT and the total before anything is saved. It does not file VAT returns or country tax forms.",
            ),
            (
                "Can my bot create invoices?",
                "Yes. You describe the work, your bot prepares a draft invoice with the exact totals, and nothing is issued until you say yes.",
            ),
            (
                "Does it work in Spanish, German, French and Italian?",
                "Yes. This website is in English, Spanish, German, French and Italian. You can talk to your bot in those languages, or in any other language you already use.",
            ),
            (
                "What does it cost?",
                "After a 14-day free trial you pay €10 a month or €100 a year, flat. The same plan covers invoicing, expenses and bookkeeping basics, plus clients, projects, bookings, documents and hours.",
            ),
            (
                "Does it include AI credits?",
                "No. You bring your own bot. There are zero AI charges and no built-in assistant.",
            ),
            (
                "Do I need a card to start?",
                "No. The 14-day trial does not need a credit card.",
            ),
            (
                "Can my bot create quotes?",
                "Yes. Your bot creates a quote with a preview, saves the draft, and can return the quote PDF. After the quote is approved, it can send the client an acceptance link only after you confirm.",
            ),
            (
                "What can't the bot do?",
                "Company legal and tax details, invoice numbering, the logo, PDF branding and the IBAN are set in the web app. Creating a booking calendar and paying the subscription are also done in the web app. There are no VAT returns and no formal accounting reports.",
            ),
            (
                "Could my bot issue a wrong invoice?",
                "Draft invoices show the exact totals before anything is saved. Issuing always waits for your explicit confirmation. Your bot never invents billing details or tax numbers.",
            ),
        ],
    },
    "es": {
        "title": "Programa de facturación para autónomos y pymes | AgenticBotsHQ",
        "description": "Facturación con IVA en cada línea, presupuestos, gastos y lo básico de facturas y gastos para autónomos y microempresas en Europa. Tu bot prepara la factura y espera tu visto bueno. 14 días gratis, luego 10 €/mes.",
        "h1": 'Programa de facturación para <span class="hl">autónomos</span> y pymes, hablando con tu bot.',
        "scope": "Pensado para autónomos y equipos de menos de 10 en Europa, y usable en todo el mundo con EUR, USD y GBP.",
        "faq_label": "Preguntas",
        "faq_h2": "Respuestas claras.",
        "faqs": [
            (
                "¿Sirve para el IVA de la UE?",
                "Sí. Tu bot puede poner el IVA en cada línea de la factura, por ejemplo el 21 %, el 10 % o el 4 %, y el borrador muestra el IVA y el total antes de guardar nada. No presenta declaraciones de IVA ni modelos fiscales de ningún país.",
            ),
            (
                "¿Puede mi bot crear facturas?",
                "Sí. Tú describes el trabajo, tu bot prepara un borrador con los totales exactos y no se emite nada hasta que dices que sí.",
            ),
            (
                "¿Funciona en español, alemán, francés e italiano?",
                "Sí. Esta web está en español, inglés, alemán, francés e italiano. Puedes hablar con tu bot en esos idiomas, o en cualquier otro que ya uses.",
            ),
            (
                "¿Cuánto cuesta?",
                "Tras 14 días de prueba gratis pagas 10 € al mes o 100 € al año, tarifa plana. El mismo plan cubre facturación, gastos y lo básico de facturas y gastos, además de clientes, proyectos, reservas, documentos y horas.",
            ),
            (
                "¿Incluye créditos de IA?",
                "No. Traes tu propio bot. No hay cargos de IA ni un asistente integrado.",
            ),
            (
                "¿Necesito tarjeta para empezar?",
                "No. La prueba de 14 días no pide tarjeta.",
            ),
            (
                "¿Puede mi bot crear presupuestos?",
                "Sí. Tu bot crea un presupuesto con vista previa, guarda el borrador y puede devolver el PDF. Cuando el presupuesto está aprobado, puede enviar al cliente un enlace para aceptarlo solo después de que confirmes.",
            ),
            (
                "¿Qué no puede hacer el bot?",
                "Los datos legales y fiscales de la empresa, la numeración, el logo, el diseño del PDF y el IBAN se configuran en la web. Crear un calendario de reservas y pagar la suscripción también se hacen en la web. No presenta declaraciones de IVA ni hay informes contables formales.",
            ),
            (
                "¿Puede mi bot emitir una factura incorrecta?",
                "Los borradores muestran los totales exactos antes de guardar nada. Emitir siempre espera tu confirmación expresa. Tu bot nunca se inventa datos de facturación ni números fiscales.",
            ),
            (
                "¿Y VERI*FACTU?",
                "Si tu actividad está en España y tienes dudas sobre VERI*FACTU, consúltalo con tu asesor fiscal. AgenticBotsHQ ofrece herramientas de facturación y no promete el cumplimiento fiscal de ningún país.",
            ),
        ],
    },
    "de": {
        "title": "Rechnungsprogramm für Freelancer und Kleinunternehmen | AgenticBotsHQ",
        "description": "Rechnungen mit MwSt. auf jeder Zeile, Angebote, Ausgaben und die Grundlagen von Rechnungen und Ausgaben für Freelancer und Kleinstunternehmen in Europa. Ihr Bot entwirft die Rechnung und wartet auf Ihr OK. 14 Tage gratis, danach 10 €/Monat.",
        "h1": 'Rechnungsprogramm für <span class="hl">Freelancer</span> und Kleinunternehmen, im Gespräch mit Ihrem Bot.',
        "scope": "Gebaut für Freelancer und Teams unter 10 in Europa, und weltweit nutzbar mit EUR, USD und GBP.",
        "faq_label": "FAQ",
        "faq_h2": "Klare Antworten.",
        "faqs": [
            (
                "Kann es die MwSt. in der EU abbilden?",
                "Ja. Ihr Bot kann die MwSt. auf jede Rechnungszeile setzen, zum Beispiel 21 %, 10 % oder 4 %, und der Entwurf zeigt MwSt. und Summe, bevor etwas gespeichert wird. Er reicht keine MwSt.-Erklärungen und keine Steuerformulare eines Landes ein.",
            ),
            (
                "Kann mein Bot Rechnungen erstellen?",
                "Ja. Sie beschreiben die Arbeit, Ihr Bot bereitet einen Entwurf mit den genauen Summen vor, und nichts wird ausgestellt, bevor Sie Ja sagen.",
            ),
            (
                "Funktioniert es auf Spanisch, Deutsch, Französisch und Italienisch?",
                "Ja. Diese Website gibt es auf Englisch, Spanisch, Deutsch, Französisch und Italienisch. Sie können mit Ihrem Bot in diesen Sprachen sprechen, oder in jeder anderen Sprache, die Sie schon nutzen.",
            ),
            (
                "Was kostet es?",
                "Nach 14 Tagen kostenlos zahlen Sie pauschal 10 € im Monat oder 100 € im Jahr. Derselbe Plan umfasst Rechnungen, Ausgaben und die Grundlagen von Rechnungen und Ausgaben, dazu Kunden, Projekte, Termine, Dokumente und Stunden.",
            ),
            (
                "Sind KI-Guthaben enthalten?",
                "Nein. Sie bringen Ihren eigenen Bot mit. Es gibt keine KI-Gebühren und keinen eingebauten Assistenten.",
            ),
            (
                "Brauche ich eine Karte zum Start?",
                "Nein. Die 14 Tage kostenlos brauchen keine Kreditkarte.",
            ),
            (
                "Kann mein Bot Angebote erstellen?",
                "Ja. Ihr Bot erstellt ein Angebot mit Vorschau, speichert den Entwurf und kann das Angebots-PDF zurückgeben. Nach der Freigabe kann er dem Kunden einen Link zum Annehmen schicken, erst nachdem Sie bestätigt haben.",
            ),
            (
                "Was kann der Bot nicht?",
                "Rechtliche und steuerliche Firmendaten, die Nummernkreise, das Logo, das PDF-Erscheinungsbild und die IBAN werden in der Web-App gesetzt. Einen Buchungskalender anlegen und das Abo bezahlen erledigen Sie ebenfalls in der Web-App. Es gibt keine MwSt.-Erklärungen und keine formellen Buchhaltungsberichte.",
            ),
            (
                "Kann mein Bot eine falsche Rechnung ausstellen?",
                "Entwürfe zeigen die genauen Summen, bevor etwas gespeichert wird. Das Ausstellen wartet immer auf Ihre ausdrückliche Bestätigung. Ihr Bot erfindet niemals Rechnungsdaten oder Steuernummern.",
            ),
        ],
    },
    "fr": {
        "title": "Logiciel de facturation pour indépendants et TPE | AgenticBotsHQ",
        "description": "Facturation avec la TVA sur chaque ligne, devis, dépenses et bases des factures et dépenses pour indépendants et micro-entreprises en Europe. Votre bot prépare la facture et attend votre accord. 14 jours gratuits, puis 10 €/mois.",
        "h1": 'Logiciel de facturation pour <span class="hl">indépendants</span> et TPE, en parlant à votre bot.',
        "scope": "Conçu pour les indépendants et les équipes de moins de 10 personnes en Europe, et utilisable partout avec EUR, USD et GBP.",
        "faq_label": "FAQ",
        "faq_h2": "Des réponses claires.",
        "faqs": [
            (
                "Gère-t-il la TVA de l'UE ?",
                "Oui. Votre bot peut mettre la TVA sur chaque ligne de facture, par exemple 21 %, 10 % ou 4 %, et le brouillon montre la TVA et le total avant tout enregistrement. Il ne dépose pas de déclarations de TVA ni de formulaires fiscaux d'un pays.",
            ),
            (
                "Mon bot peut-il créer des factures ?",
                "Oui. Vous décrivez le travail, votre bot prépare un brouillon avec les totaux exacts, et rien n'est émis tant que vous n'avez pas dit oui.",
            ),
            (
                "Fonctionne-t-il en espagnol, allemand, français et italien ?",
                "Oui. Ce site existe en anglais, espagnol, allemand, français et italien. Vous pouvez parler à votre bot dans ces langues, ou dans toute autre langue que vous utilisez déjà.",
            ),
            (
                "Combien ça coûte ?",
                "Après 14 jours d'essai gratuit, vous payez 10 € par mois ou 100 € par an, au forfait. Le même tarif couvre la facturation, les dépenses et les bases des factures et dépenses, plus les clients, projets, rendez-vous, documents et heures.",
            ),
            (
                "Les crédits d'IA sont-ils inclus ?",
                "Non. Vous apportez votre propre bot. Il n'y a aucun frais d'IA et aucun assistant intégré.",
            ),
            (
                "Faut-il une carte pour commencer ?",
                "Non. L'essai de 14 jours ne demande pas de carte bancaire.",
            ),
            (
                "Mon bot peut-il créer des devis ?",
                "Oui. Votre bot crée un devis avec un aperçu, enregistre le brouillon et peut renvoyer le PDF du devis. Une fois le devis approuvé, il peut envoyer au client un lien pour l’accepter, seulement après votre confirmation.",
            ),
            (
                "Que ne peut pas faire le bot ?",
                "Les données légales et fiscales de l'entreprise, la numérotation, le logo, la présentation du PDF et l'IBAN se règlent dans l'appli web. Créer un agenda de réservation et payer l'abonnement se font aussi dans l'appli web. Il n'y a pas de déclarations de TVA ni de rapports comptables formels.",
            ),
            (
                "Mon bot risque-t-il d'émettre une mauvaise facture ?",
                "Les brouillons montrent les totaux exacts avant tout enregistrement. L'émission attend toujours votre accord explicite. Votre bot n'invente jamais de données de facturation ni de numéros fiscaux.",
            ),
        ],
    },
    "it": {
        "title": "Software di fatturazione per freelance e piccole imprese | AgenticBotsHQ",
        "description": "Fatturazione con IVA su ogni riga, preventivi, spese e le basi di fatture e spese per freelance e microimprese in Europa. Il bot prepara la fattura e aspetta il tuo OK. 14 giorni gratis, poi 10 €/mese.",
        "h1": 'Software di fatturazione per <span class="hl">freelance</span> e piccole imprese, parlando con il tuo bot.',
        "scope": "Pensato per freelance e team sotto le 10 persone in Europa, e usabile in tutto il mondo con EUR, USD e GBP.",
        "faq_label": "FAQ",
        "faq_h2": "Risposte chiare.",
        "faqs": [
            (
                "Gestisce l'IVA dell'UE?",
                "Sì. Il bot può mettere l'IVA su ogni riga della fattura, per esempio 21%, 10% o 4%, e la bozza mostra IVA e totale prima di salvare qualsiasi cosa. Non presenta dichiarazioni IVA né moduli fiscali di un paese.",
            ),
            (
                "Il mio bot può creare fatture?",
                "Sì. Tu descrivi il lavoro, il bot prepara una bozza con i totali esatti e non viene emesso nulla finché non dici di sì.",
            ),
            (
                "Funziona in spagnolo, tedesco, francese e italiano?",
                "Sì. Questo sito è in inglese, spagnolo, tedesco, francese e italiano. Puoi parlare con il bot in queste lingue, o in qualsiasi altra lingua che già usi.",
            ),
            (
                "Quanto costa?",
                "Dopo 14 giorni di prova gratuita paghi 10 € al mese oppure 100 € all'anno, a prezzo fisso. Lo stesso piano copre fatturazione, spese e le basi di fatture e spese, più clienti, progetti, prenotazioni, documenti e ore.",
            ),
            (
                "Include crediti IA?",
                "No. Porti il tuo bot. Non ci sono costi IA e non c'è un assistente integrato.",
            ),
            (
                "Serve una carta per iniziare?",
                "No. La prova di 14 giorni non chiede la carta.",
            ),
            (
                "Il mio bot può creare preventivi?",
                "Sì. Il bot crea un preventivo con anteprima, salva la bozza e può restituire il PDF del preventivo. Quando il preventivo è approvato, può inviare al cliente un link per accettarlo solo dopo la tua conferma.",
            ),
            (
                "Cosa non può fare il bot?",
                "I dati legali e fiscali dell'azienda, la numerazione, il logo, l'aspetto del PDF e l'IBAN si impostano nell'app web. Creare un calendario di prenotazione e pagare l'abbonamento si fanno anch'essi nell'app web. Non ci sono dichiarazioni IVA né report contabili formali.",
            ),
            (
                "Il bot potrebbe emettere una fattura errata?",
                "Le bozze mostrano i totali esatti prima di salvare qualsiasi cosa. L'emissione aspetta sempre la tua conferma esplicita. Il bot non inventa mai dati di fatturazione o numeri fiscali.",
            ),
        ],
    },
}

FEATURES = {
    "en": [
        "VAT on each invoice line",
        "Draft invoices, then issue only after the owner confirms",
        "Record full or partial payments on issued invoices",
        "Invoice PDFs",
        "Quotes with a preview, quote PDF, and an acceptance link after the owner confirms",
        "Monthly summary of sales, payments, unpaid invoices, quotes and expenses",
        "Expenses, suppliers, purchase invoices and purchase orders",
        "Clients, contacts, leads and follow-ups",
        "Projects and tasks",
        "Booking calendars, booking links and appointments",
        "Find a filed document, and file a PDF or photo attached in chat",
        "Time tracking",
        "EUR, USD and GBP",
        "Website in English, Spanish, German, French and Italian",
    ],
    "es": [
        "IVA en cada línea de factura",
        "Borradores de factura, y emisión solo cuando confirmas",
        "Registrar cobros completos o parciales de facturas emitidas",
        "PDF de factura",
        "Presupuestos con vista previa, PDF y enlace de aceptación después de que confirmes",
        "Resumen mensual de ventas, cobros, impagos, presupuestos y gastos",
        "Gastos, proveedores, facturas de compra y pedidos",
        "Clientes, contactos, posibles clientes y seguimientos",
        "Proyectos y tareas",
        "Calendarios de reserva, enlaces y citas",
        "Buscar un documento archivado y archivar un PDF o una foto adjunta en el chat",
        "Control horario",
        "EUR, USD y GBP",
        "Web en español, inglés, alemán, francés e italiano",
    ],
    "de": [
        "MwSt. auf jeder Rechnungszeile",
        "Rechnungsentwürfe, Ausstellung erst nach Ihrer Bestätigung",
        "Volle oder teilweise Zahlungen auf ausgestellte Rechnungen erfassen",
        "Rechnungs-PDFs",
        "Angebote mit Vorschau, Angebots-PDF und Annahmelink nach Ihrer Bestätigung",
        "Monatsübersicht über Umsatz, Zahlungen, offene Rechnungen, Angebote und Ausgaben",
        "Ausgaben, Lieferanten, Eingangsrechnungen und Bestellungen",
        "Kunden, Kontakte, Interessenten und Nachfassen",
        "Projekte und Aufgaben",
        "Buchungskalender, Buchungslinks und Termine",
        "Ein abgelegtes Dokument finden und ein im Chat angehängtes PDF oder Foto ablegen",
        "Zeiterfassung",
        "EUR, USD und GBP",
        "Website auf Englisch, Spanisch, Deutsch, Französisch und Italienisch",
    ],
    "fr": [
        "TVA sur chaque ligne de facture",
        "Brouillons de facture, émission seulement après votre accord",
        "Enregistrer un paiement total ou partiel sur une facture émise",
        "PDF de facture",
        "Devis avec aperçu, PDF du devis et lien d'acceptation après votre confirmation",
        "Résumé mensuel des ventes, paiements, impayés, devis et dépenses",
        "Dépenses, fournisseurs, factures d'achat et commandes",
        "Clients, contacts, prospects et relances",
        "Projets et tâches",
        "Agendas de réservation, liens et rendez-vous",
        "Retrouver un document classé et classer un PDF ou une photo jointe dans le chat",
        "Suivi du temps",
        "EUR, USD et GBP",
        "Site en anglais, espagnol, allemand, français et italien",
    ],
    "it": [
        "IVA su ogni riga di fattura",
        "Bozze di fattura, emissione solo dopo la tua conferma",
        "Registrare pagamenti interi o parziali sulle fatture emesse",
        "PDF di fattura",
        "Preventivi con anteprima, PDF del preventivo e link di accettazione dopo la tua conferma",
        "Riepilogo mensile di vendite, incassi, insoluti, preventivi e spese",
        "Spese, fornitori, fatture di acquisto e ordini",
        "Clienti, contatti, lead e follow-up",
        "Progetti e attività",
        "Calendari di prenotazione, link e appuntamenti",
        "Trovare un documento archiviato e archiviare un PDF o una foto allegata in chat",
        "Registrazione ore",
        "EUR, USD e GBP",
        "Sito in inglese, spagnolo, tedesco, francese e italiano",
    ],
}

APP_BLURB = {
    "en": "Invoicing, proposals, expenses and bookkeeping basics for freelancers and micro businesses, built for Europe and usable worldwide.",
    "es": "Facturación, propuestas, gastos y lo básico de facturas y gastos para autónomos y microempresas, pensado para Europa y usable en todo el mundo.",
    "de": "Rechnungen, Angebote, Ausgaben und die Grundlagen von Rechnungen und Ausgaben für Freelancer und Kleinstunternehmen, gebaut für Europa und weltweit nutzbar.",
    "fr": "Facturation, propositions, dépenses et bases des factures et dépenses pour indépendants et micro-entreprises, conçu pour l'Europe et utilisable partout.",
    "it": "Fatturazione, proposte, spese e le basi di fatture e spese per freelance e microimprese, pensato per l'Europa e usabile in tutto il mondo.",
}


def faq_html(lang: str) -> str:
    data = HOME[lang]
    items = []
    for question, answer in data["faqs"]:
        items.append(
            f"""      <details>
        <summary>{escape(question)}</summary>
        <p>{escape(answer)}</p>
      </details>"""
        )
    return f"""  <section class="faq" id="faq">
    <div class="wrap">
      <div class="sec-head">
        <p class="label">{escape(data["faq_label"])}</p>
        <h2>{escape(data["faq_h2"])}</h2>
      </div>
{chr(10).join(items)}
    </div>
  </section>"""


def json_ld(lang: str, slug: str = "") -> str:
    url = abs_url(lang, slug)
    faqs = HOME[lang]["faqs"]
    graph = [
        {
            "@type": "SoftwareApplication",
            "name": "AgenticBotsHQ",
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Web",
            "url": url,
            "inLanguage": lang,
            "description": APP_BLURB[lang],
            "featureList": FEATURES[lang],
            "areaServed": [
                {"@type": "Place", "name": "Europe"},
                {"@type": "Place", "name": "Worldwide"},
            ],
            "brand": {"@type": "Brand", "name": "TalentoHQ"},
            "publisher": {
                "@type": "Organization",
                "name": "TalentoHQ",
                "url": "https://talentohq.com",
            },
            "offers": [
                {
                    "@type": "Offer",
                    "price": "10",
                    "priceCurrency": "EUR",
                    "description": "€10/month after a 14-day free trial. No credit card required.",
                    "url": url,
                },
                {
                    "@type": "Offer",
                    "price": "100",
                    "priceCurrency": "EUR",
                    "description": "€100/year after a 14-day free trial. No credit card required.",
                    "url": url,
                },
            ],
        },
        {
            "@type": "FAQPage",
            "url": url,
            "inLanguage": lang,
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": question,
                    "acceptedAnswer": {"@type": "Answer", "text": answer},
                }
                for question, answer in faqs
            ],
        },
    ]
    payload = {"@context": "https://schema.org", "@graph": graph}
    dumped = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return f'<script type="application/ld+json">{dumped}</script>'
