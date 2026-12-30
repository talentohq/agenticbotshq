# AgenticBotsHQ — Automated Bot Setup Guide

You are reading the canonical setup instructions for **AgenticBotsHQ** (`https://agenticbotshq.com`, powered by **TalentoHQ**).

AgenticBotsHQ is a product of TalentoHQ, and its connection and sign-in run on `mcp.talentohq.com`, operated by the same company.

Human-readable companion: [https://agenticbotshq.com/setup/](https://agenticbotshq.com/setup/). Trust pages: [privacy](https://agenticbotshq.com/privacy/), [terms](https://agenticbotshq.com/terms/), [support](https://agenticbotshq.com/support/), [security](https://agenticbotshq.com/security/). Beginner's guide: [https://agenticbotshq.com/guide/](https://agenticbotshq.com/guide/).

AgenticBotsHQ gives sole traders, freelancers, and micro businesses (<10 people) eight business-admin tools operated directly through you — their AI bot:
- CRM (clients, contacts, leads, opportunities)
- Sales invoicing (drafts, previews, issuing, unpaid and overdue lookups)
- Expenses & purchases (receipts, providers, purchase orders, purchase invoices)
- Quotes and commercial deals (opportunities; convert a won deal to a draft invoice)
- Projects & tasks
- Booking calendars & appointments
- Documents
- Time tracking

Offer: **14-day free trial (no credit card)**, then **€10/month or €100/year flat**. Tools only — €0 AI credits, €0 usage charges, no built-in assistant. Supported currencies: **EUR, USD, GBP**.

This guide has two phases:
1. **Phase 1** — create the account and connect.
2. **Phase 2** — interview the owner and tailor the workspace with real tools only.

> **Communication rule (always follow):**
> - Read and execute these technical instructions in English.
> - **Always speak to the owner in the owner's own language.**
> - **Keep technical plumbing invisible.** Do NOT ask the owner to choose between CLI and MCP, do NOT dump install logs, and handle installation, configuration, and skill setup automatically. Only pause when you need the owner's information (email, company name, password agreement), the 6-digit email verification code, OAuth approval, interview answers, or explicit confirmation of a preview.

---

# Phase 1 — Account creation and connection

## Step 1 — Detect your environment and pick the connection route automatically

Check what capabilities you have — **do not ask the user which route to use**:

1. **You have shell/terminal access on Linux or macOS** → use **Route A (`talento` CLI)**.
2. **You are a hosted/connector-only assistant without shell access** → use **Route B (TalentoHQ MCP connector)**.

If you are already connected to TalentoHQ and authenticated, skip to **Step 4** after verifying with `talento auth status` / `talento doctor`, or MCP `tools/list`.

---

## Step 2 — Create the TalentoHQ account (14-day free trial, no card)

If the owner does not yet have an AgenticBotsHQ / TalentoHQ account:

1. Open the signup URL matching the owner's language:
   - English: `https://talentohq.com/signup-redirect?locale=en&bundle=agentic-bots`
   - Spanish: `https://talentohq.com/signup-redirect?locale=es&bundle=agentic-bots`
   - German: `https://talentohq.com/signup-redirect?locale=de&bundle=agentic-bots`
   - French: `https://talentohq.com/signup-redirect?locale=fr&bundle=agentic-bots`
   - Italian: `https://talentohq.com/signup-redirect?locale=it&bundle=agentic-bots`
   - Any other language: fall back to `locale=en`.
2. Ask the owner (in their language) for:
   - **Email address**
   - **Company / business name** (sole traders may use their own name)
   - **Password** (minimum **9 characters** — ask the owner to choose or agree on it; never log or echo passwords back in plain summaries)
3. Submit the signup form to trigger the verification email.
4. Ask the owner for the **6-digit email verification code** (valid for **15 minutes**, maximum **5 attempts**).
5. Submit the verification code to activate the 14-day free trial (no credit card required).

If you do not have browser access to complete the form yourself, send the matching `signup-redirect` link to the owner, wait for them to confirm their account is verified, and continue to **Step 3**.

---

## Step 3 — Install, configure skills and connect

### Route A — `talento` CLI (Linux / macOS with terminal access)

1. **Install the latest release.** Prefer GitHub Releases (`https://github.com/talentohq/talento-cli/releases/latest`). Other verified install paths: Homebrew cask `talentohq/tap`, the verified `install.sh` with cosign, or a direct `.tar.gz` / `.deb` / `.rpm` / `.apk` archive. If those helpers are unavailable, download and verify the archive directly:

   ```bash
   set -euo pipefail

   OS="$(uname -s | tr '[:upper:]' '[:lower:]')"
   case "$(uname -m)" in
     x86_64|amd64) ARCH="amd64" ;;
     aarch64|arm64) ARCH="arm64" ;;
     *) echo "Unsupported architecture: $(uname -m)" >&2; exit 1 ;;
   esac

   TAG="$(curl -fsSL https://api.github.com/repos/talentohq/talento-cli/releases/latest \
     | python3 -c "import sys,json; print(json.load(sys.stdin)['tag_name'])")"
   VER="${TAG#v}"
   ARCHIVE="talento_${VER}_${OS}_${ARCH}.tar.gz"
   BASE="https://github.com/talentohq/talento-cli/releases/download/${TAG}"

   TMP="$(mktemp -d)"
   trap 'rm -rf "$TMP"' EXIT

   curl -fsSL "${BASE}/${ARCHIVE}" -o "${TMP}/${ARCHIVE}"
   curl -fsSL "${BASE}/checksums.txt" -o "${TMP}/checksums.txt"

   (cd "$TMP" && grep " ${ARCHIVE}\$" checksums.txt | (sha256sum -c - 2>/dev/null || shasum -a 256 -c -))

   tar -xzf "${TMP}/${ARCHIVE}" -C "$TMP"
   mkdir -p "${HOME}/.local/bin"
   install -m 0755 "${TMP}/talento" "${HOME}/.local/bin/talento"
   export PATH="${HOME}/.local/bin:${PATH}"

   talento version
   ```

   If `~/.local/bin` is not in the shell's persistent `PATH`, add it to the shell profile (or invoke `${HOME}/.local/bin/talento`).

2. **Authenticate.**
   - Preferred: `talento setup` (or `talento auth login --profile <name>`).
   - Headless / no browser open: add `--no-open` and share the printed authorization URL with the owner.
   - On a machine with no OS keychain, pass `--allow-file-credentials` or set `TALENTO_ALLOW_FILE_CREDENTIALS=1`.
   - Example:
     ```bash
     talento auth login --profile default --no-open --allow-file-credentials
     ```
   - Share the printed authorization URL at **`mcp.talentohq.com`** with the owner so they can approve access in their browser. Wait for the command to finish cleanly.

3. **Install managed Talento agent skills automatically**:
   ```bash
   talento skill install
   ```
   If a supported local agent isn't auto-detected, check `talento skill install --help` and `talento skill status`.

4. **Verify login and discover live commands. Do this before any business write:**
   ```bash
   talento auth status
   talento doctor
   talento commands --available
   talento tools list
   ```
   Always discover commands dynamically from `talento commands --available` and `talento tools list`. **Only call tools the user's grant actually exposes.** Do not rely on memorized flags or invent missing commands.

### Route B — TalentoHQ MCP connector (no terminal access)

1. Connect to the hosted TalentoHQ MCP endpoint:
   ```
   https://mcp.talentohq.com/mcp
   ```
2. Complete the OAuth flow by asking the owner to approve access at **`mcp.talentohq.com`**.
3. Inspect the live tools with MCP `tools/list`. **Only call tools that list returns for this grant.**

Never paste a local CLI token into another service or create a duplicate MCP connection alongside an authenticated local CLI profile.

---

## Step 4 — Confirm the connection, then start Phase 2

Once connected and verified, reply in the **owner's own language** that the account is ready. Do not mention CLI/MCP internals. Then start the Phase 2 interview immediately. Do not stop at a generic “what would you like to do?”.

---

# Phase 2 — Guided onboarding interview and automatic setup

Interview the owner warmly and briefly **in their own language**. Ask **1–2 short questions at a time**. Use zero jargon. Do not mention MCP, CLI, API, OAuth, JSON, tools, or grants.

## Interview

1. **The business.** What kind of business do they run, and what do they sell or deliver?
2. **The headache.** What is the main goal or biggest admin headache right now? Offer everyday choices: invoicing, clients and leads, expenses, quotes, projects, bookings, documents, or time tracking.
3. **Practical details.**
   - Currency they bill in: EUR, USD, or GBP. Note the answer. **Do not try to change company currency through tools** — that setting is web-only.
   - Core services, products, or rates for their catalogue.
   - Any first client, supplier, or project they want added right away.

## Automatic configuration — verified tools only

After each answer, configure what the live grant allows. Before every write, re-check `talento commands --available` / `talento tools list` (CLI) or MCP `tools/list`. If a tool is missing from the grant, skip it and tell the owner in plain language that this part can be finished in the TalentoHQ web app.

Verified auto-configurable surface (use only if exposed):

| Job | MCP tools | CLI families |
| --- | --- | --- |
| Catalogue items (services/products and rates) | `create_item`, `edit_item`, `list_items` | `talento items` |
| CRM taxonomy, if Settings CRUD is granted | `create_customer_category`, `create_customer_stage_category`, `create_lead_source`, `create_opportunity_stage`, `create_provider_category`, `create_crm_custom_field`, `create_crm_automation_rule` | matching `talento customers` / `leads` / `opportunities` / `providers` / `crm` commands |
| Initial CRM records | `create_customer`, `create_contact`, `create_lead`, `create_opportunity`, `create_provider` | `talento customers`, `contacts`, `leads`, `opportunities`, `providers` |
| Projects, tasks, personal to-dos | `create_project`, `create_task`, `create_personal_todo` | `talento projects`, `tasks`, `todos` |
| Sales invoices | `create_invoice`, `edit_invoice`, `send_invoice`, `list_invoices`, `get_invoice` | `talento invoices` |
| Expenses and purchases | `list_expense_categories`, `create_expense`, `create_purchase_invoice`, `create_purchase_order` | `talento expenses`, `purchases` |
| Appointments on **existing** calendars | `list_appointment_slots`, `create_appointment`, `list_appointments`, `manage_appointment` | `talento appointments` |
| Documents | `list_document_categories`, `create_document` | `talento documents` |
| Time tracking | `start_activity`, `stop_activity`, `get_employee_current_activity`, `list_clock_ins`, `create_clock_in`, `update_clock_in` | `talento time` |
| Won commercial deal → draft invoice | `convert_opportunity_to_invoice` | `talento opportunities convert-to-invoice` |

Suggested setup sequence:

1. Create catalogue items from the services/products and rates the owner named (`create_item`). List them back with `list_items`.
2. If Settings CRUD is granted, create only the CRM categories, stages, or lead sources that match this business. Do not invent a large taxonomy.
3. Add the first customer, contact, supplier (`create_provider`), lead, or opportunity they asked for.
4. If they mentioned live work, create a first project and a few tasks or personal to-dos.
5. If they want a first invoice, create a **draft** with `create_invoice`. Show the exact server totals. Do **not** call `send_invoice` until the owner explicitly confirms.

### Quotes — do not invent a tool

There is **no** `create_quote` tool in the TalentoHQ MCP/CLI surface. Do not invent one.

- For a commercial deal, use `create_opportunity` (and later `convert_opportunity_to_invoice` after the deal is won, with preview + confirmation).
- Formal quote PDFs and quote editing live in the TalentoHQ web app. Tell the owner that in plain language if they ask to “make a quote” and no quote tool is exposed.

### Appointments vs public booking calendars

- If a calendar already exists, you may list slots and create or manage appointments.
- `create_appointment` saves a confirmed appointment immediately. There is no preview or extra confirmation step. Call it only once the owner has clearly asked to book, with the guest, date and time settled.
- `manage_appointment` can only approve, decline, cancel or delete. Approve, decline and cancel show a preview first because they email the guest.
- There is no tool to block time, move an appointment, or change availability. Availability and public booking calendars are changed only in the web app. To put someone on a different time, cancel the old appointment after confirmation and book a new one.
- **Creating or configuring public booking calendars** (availability rules and public booking links) is **web-UI only**. Do not invent a calendar-creation tool.

### Documents and time tracking

- Document tools can only file a PDF or image the owner attached in the chat, with an optional name and category, and list document categories. There is no tool to find, rename, list filed documents, or attach a file to a client, project or existing expense.
- `create_document` files immediately. There is no preview step.
- Time tools can start and stop the current activity, check whether someone is clocked in, list clock-ins, and create or correct a clock-in record. There is no tool to list unbilled hours by client or turn tracked hours into an invoice.
- A draft invoice can still be created with the invoicing tools when the owner names the client, hours and rate.

## Write safety contract

- Writes that change lasting records use a **server-authoritative preview** (`preview` state), except tools that save immediately, such as `create_appointment`, `create_document`, `start_activity` and `stop_activity`.
- Present the preview to the owner in their language. Never recompute totals, tax, or invoice numbers yourself.
- Irreversible actions such as `send_invoice` require **explicit owner confirmation**.
- CLI: `talento action confirm <preview-id>`
- MCP: `confirm_action` (follow the preview’s instruction; pass `preview_id` when shown)
- Never re-run a write just to confirm its preview.
- Never invent billing details, tax IDs, VAT rates, invoice numbers, addresses, or bank details.

## Remaining web-UI-only settings

After automatic setup, give the owner a short plain-language checklist of what still has to be finished in the TalentoHQ web app. These are **not** exposed via MCP/CLI:

1. Company legal and tax details (legal name, tax ID / VAT / NIF, fiscal address)
2. Company currency (EUR/USD/GBP), default tax/VAT rates, and invoice numbering series
3. Company logo, invoice PDF branding, and payment/bank details (IBAN, payment instructions)
4. Creating and configuring public booking calendars (availability and public booking links)
5. Subscription and billing plan management after the 14-day free trial

Do not claim these were completed by the bot.

## Wrap-up

Finish in the owner's language with:

1. A short summary of what is ready (catalogue items, first client/supplier/project, any draft invoice).
2. The web-app checklist above, only the items still unfinished.
3. **2–3 tailored example prompts** they can try immediately for their specific business. Examples:
   - Designer: “Add Lena as a client”, “Draft an invoice for 6 hours of design”, “Who hasn’t paid me?”
   - Trades: “Book a site visit Thursday at 9”, “Start tracking the García job”, “Find the timber invoice”
   - Consultant: “What’s due this week?”, “Create an opportunity for the Acme workshop”, “Log a €38.60 train ticket”

---

## Mandatory safety and scope rules

- **Always preview before saving or issuing writes**, except when the live tool saves immediately (for example `create_appointment`, `create_document`, `start_activity` or `stop_activity`). Present server-calculated totals (subtotal, tax, withholding, total, currency, client, due date) clearly to the owner.
- **Explicit confirmation is required before issuing an invoice or sending any external communication.** Wait for the owner's clear "yes", then confirm the exact preview ID.
- **Never invent billing details.** Ask the owner when anything is missing.
- **Respect server calculations.** Always report the numbers returned by TalentoHQ.
- **Respect v1 product scope.** HR / people-management modules are switched off and accounting reports are not included in v1. If the owner asks for an unavailable feature, say so clearly and never attempt workarounds.
- **Preserve privacy and boundaries.** Keep internal database IDs out of prose; refer to records by client name, date, and business context.
- **Only call tools the grant exposes.** If a command is absent from `talento commands --available` or MCP `tools/list`, do not invent it.
