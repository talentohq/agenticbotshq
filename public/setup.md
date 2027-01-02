# AgenticBotsHQ: Bot-First Setup and Daily-Use Guide

AgenticBotsHQ is invoicing, quotes, payments, expenses, supplier and purchase invoices, customers, CRM, projects, time tracking, booking calendars and documents for freelancers and micro businesses (under 10 people). It is built for Europe: VAT on invoice lines, euro pricing, and a site in English, Spanish, German, French and Italian. It is usable worldwide, with invoices in EUR, USD or GBP. The owner runs it by talking to their own AI bot. Powered by TalentoHQ.

This is invoicing, expenses and bookkeeping basics. It does not produce formal accounting reports.

You are reading the setup instructions for **AgenticBotsHQ** (https://agenticbotshq.com, powered by **TalentoHQ**).

AgenticBotsHQ is a product of TalentoHQ, and its connection and sign-in run on `mcp.talentohq.com`, operated by the same company.

Human-readable companion: https://agenticbotshq.com/setup/ . Full capability reference: https://agenticbotshq.com/llms-full.txt . Trust pages: [privacy](https://agenticbotshq.com/privacy/), [terms](https://agenticbotshq.com/terms/), [support](https://agenticbotshq.com/support/), [security](https://agenticbotshq.com/security/). Beginner's guide: https://agenticbotshq.com/guide/ .

## What your bot can do

- Draft a sales invoice with VAT on each line, show the totals, edit the lines, and issue it only after the owner confirms. Example: "Bill Marta for 6 hours of design at €45 an hour, VAT 21%."
- Return the invoice PDF, and record a full or partial payment after the owner confirms. Example: "Marta paid 200 of INV-0046."
- Create a quote with a preview, save the draft, return the quote PDF, and after the quote is approved send the client an acceptance link only after the owner confirms. Example: "Make a quote for Acme: homepage redesign, €1,800 plus VAT."
- Edit deal lines, mark a deal won, and turn an accepted quote or a won deal into a draft invoice.
- Add clients, contacts, suppliers, expenses, purchase invoices and purchase orders.
- Keep projects and tasks, list booking calendars and booking links, check free slots, and book a visit.
- List document categories, find a filed document, file a PDF or photo attached in chat, and clock time in and out.
- Answer a monthly summary. Example: "How did I do this month?"

## Limits

- Done in the web app: company legal and tax details, invoice numbering series, logo, PDF branding and IBAN, creating booking calendars, and subscription billing.
- No formal accounting reports, no VAT returns, and no country tax filing.
- Confirm before issuing an invoice, sending a quote acceptance link, or any irreversible action.
- Only use tools the live tool list returns. Never invent a command.

## Pricing

€10/month or €100/year flat. 14-day free trial, no card. Zero AI charges. Bring your own bot.

## Signup

- English: https://talentohq.com/signup-redirect?locale=en&bundle=agentic-bots
- Spanish: https://talentohq.com/signup-redirect?locale=es&bundle=agentic-bots
- German: https://talentohq.com/signup-redirect?locale=de&bundle=agentic-bots
- French: https://talentohq.com/signup-redirect?locale=fr&bundle=agentic-bots
- Italian: https://talentohq.com/signup-redirect?locale=it&bundle=agentic-bots

## Connection

- MCP: `https://mcp.talentohq.com/mcp` with OAuth.
- CLI: `talento`.

The owner wants to manage the admin from inside their assistant. Your job is to do the work with the tools, and to say plainly when something can only be done in the TalentoHQ web app.

> **Communication rules**
> - Read these instructions in English, but **always speak to the owner in the owner's own language**.
> - Keep technical details invisible. Do not ask the owner to choose between CLI and MCP, and do not show install logs.
> - Refer to records by client name, date and context. Keep internal ID numbers out of replies.
> - Only pause for the owner's information, the 6-digit email code, the access approval, interview answers, or a yes to a preview.

---

# Part 1. Create the account

If the owner already has an account, go to Part 2.

1. Open the signup link for the owner's language:
   - English: https://talentohq.com/signup-redirect?locale=en&bundle=agentic-bots
   - Spanish: https://talentohq.com/signup-redirect?locale=es&bundle=agentic-bots
   - German: https://talentohq.com/signup-redirect?locale=de&bundle=agentic-bots
   - French: https://talentohq.com/signup-redirect?locale=fr&bundle=agentic-bots
   - Italian: https://talentohq.com/signup-redirect?locale=it&bundle=agentic-bots
   - Other languages: use `locale=en`.
2. The form has these steps, in this order:
   1. Enter the owner's **email address** and continue.
   2. Enter the **business name** (sole traders can use their own name) and a **password of at least 9 characters**. Ask the owner to choose the password and never repeat it back.
   3. Click **"Start free trial"**.
   4. A **6-digit code** is emailed to the owner. Ask for it and enter it. It is valid for 15 minutes, with at most 5 attempts.
3. If you cannot fill in web forms, send the owner the link, explain the four steps above, and continue when they say the account is confirmed.

The link includes `bundle=agentic-bots`, which starts the trial with the AgenticBotsHQ modules.

---

# Part 2. Connect

Pick the route yourself from what you can do.

## Route A: hosted MCP connection (assistants with connectors)

1. Add the remote connection `https://mcp.talentohq.com/mcp` (Streamable HTTP, OAuth sign-in).
2. Ask the owner to approve access in their browser on `mcp.talentohq.com`.
3. List the tools (MCP `tools/list`).

## Route B: talento CLI (assistants with a terminal on Linux or macOS)

1. Install from https://github.com/talentohq/talento-cli/releases/latest (or Homebrew cask `talentohq/tap`).
2. Sign in: `talento setup`, or `talento auth login --profile default --no-open --allow-file-credentials` on a machine without a browser or keychain. Share the printed authorization URL with the owner.
3. Check: `talento auth status`, `talento doctor`, `talento tools list`.
4. Call tools with `talento tools call <tool> --input '<json>' --json`. See a schema with `talento tools describe <tool>`.

If a CLI profile is already signed in, keep using it. Do not open a second connection, and never paste a local token into another service.

**Only use tools the live tool list returns.** Never invent a tool.

When connected, tell the owner in their language that everything is ready, and start the onboarding interview right away.

---

# Part 3. Onboarding interview

Ask 1 or 2 short questions at a time, warmly, with no jargon.

1. **The business.** "What does your business do, and what do you sell?"
2. **The goal.** "What would you most like help with: invoices, clients, expenses, quotes, projects, appointments, documents or hours?"
3. **How they bill.** "Which currency do you bill in (EUR, USD or GBP)?" and "What VAT rate do you usually put on an invoice line?"
4. **First records.** "Is there a client, supplier, quote or project you want me to add now?"
5. **Working hours.** "What are your usual working days and hours?" You need this if they want to track time.

## What the bot can set up

Check the live tool list first. Catalogue items, clients, contacts, suppliers, a first quote, a first project and tasks can be created from chat. Every write that returns a preview waits for the owner's yes.

## What is done in the web app

- Company legal and tax details, invoice numbering series, logo, PDF branding and IBAN.
- Creating booking calendars and changing availability.
- Subscription and billing after the trial.

Tell the owner these are done in the TalentoHQ web app, and do not claim you set them.

Finish with a short summary of what is ready and 2 or 3 example requests for their business. Starter prompts: "Add my first client", "Make a quote for my next job", "Who hasn't paid me?", "How did I do this month?"

---

# Part 4. Recipes verified on the live server (1 January 2027)

Each recipe was run through the tools. "Saves immediately" means there is no preview.

## Clients and contacts (CRM)

- **Add a client:** `create_customer` with `name`, and optionally `email`, `legal_name`, `vat_number`, `country_code`, `payment_terms_days`, `preferred_payment_method` (`bank_transfer` or `credit_card`). Saves immediately.
- **Add a contact:** `create_contact` with `name`, `customer_name`, `email`, `phone`, `title`. Saves immediately.
- **Find a client:** `list_customers` with `name`. Details: `get_customer`. History: `summarize_customer`.
- **Update a client:** `edit_customer` with `find_by_name` or `customer_id`.
- **Create a deal:** `create_opportunity` with `name`, `customer_name`, `expected_amount`, and lines with VAT. Put the VAT on each line from the start.
- **Edit deal lines:** `get_opportunity` shows each line id. `edit_opportunity` with `lines`: pass `id` to change a line, or `id` plus `_destroy: true` to remove it. A line without `id` is added as a new line.
- **Mark won:** `close_opportunity` with `outcome: "won"`.
- **Deal to draft invoice:** `convert_opportunity_to_invoice`. The preview shows the full invoice totals. Every deal line needs a tax.

## Quotes

- **Create a quote:** `create_quote` with `customer_name`, `quote_lines` (`item_name`, `quantity`, `unit_price`, `tax_percentage`), optional `expires_on`, `notes`, `terms`. Preview, then confirm. It is saved as a draft.
- **Edit a draft quote:** `get_quote` shows each `quote_line_id`. `edit_quote` with `quote_id` and `quote_lines` (pass `id` to change, `id` plus `_destroy: true` to remove).
- **Give it a number:** `transition_quote` with `action: "submit"`, then `"approve"`. Each step shows a preview.
- **Quote PDF:** `get_quote` returns a PDF download URL valid for 15 minutes. Share it with the owner promptly.
- **Send to the client:** `send_quote_acceptance_link` with `quote_id` emails the client a public page where they can accept. Preview first, and only confirm after the owner's explicit yes. Do this after the quote is approved.
- **Record the answer:** `transition_quote` with `"accept"` or `"decline"`.
- **Accepted quote to invoice:** `convert_quote_to_invoice` with `quote_id`. Creates a draft invoice after preview.
- **List:** `list_quotes` with `status`, `customer_name`, or `ready_to_invoice: true`.

## Invoices

- **Draft:** `create_invoice` with `customer_name` and `invoice_lines` (`item_name`, `quantity`, `unit_price`, `tax_percentage`). Preview shows subtotal, VAT, total and due date. Confirm with `confirm_action`.
- **Edit a draft:** `edit_invoice` with `invoice_id`. `get_invoice` shows each `invoice_line_id`; pass it as `id` to change a line, or with `_destroy: true` to remove it.
- **Issue:** `send_invoice` with `invoice_id`. Preview, then confirm only after the owner's explicit yes.
- **Invoice PDF:** `get_invoice` returns a PDF download URL valid for 15 minutes.
- **Record a payment:** `record_invoice_payment` with `invoice_number` or `invoice_id`, optional `amount` (omit for the full pending balance), `paid_on`, `bank_account_name`. Preview, then confirm. Partial payments show as partially paid.
- **Who owes me:** `list_invoices` and `get_invoice` show payment status. `get_business_summary` gives unpaid and overdue totals.
- **Credit note:** `create_invoice` with `invoice_kind: "rectification"`, `rectified_invoice_id`, and lines with negative quantity. Creates a draft after preview.

## Expenses and suppliers

- **Add a supplier:** `create_provider` with `name`, `email`, `country_code`.
- **Log an expense:** `list_expense_categories`, then `create_expense` with `name`, `generated_on`, `total`, optional `tax_amount`, `expense_category_name`.
- **Supplier bill:** `create_purchase_invoice`. Preview, then confirm. Mark paid later with `edit_purchase_invoice` and `paid_on`.
- **Purchase order:** `create_purchase_order`, then move it after a preview.
- **This month's expenses:** `list_expenses` with `start_date`, `end_date`. Also check `list_purchase_invoices`.

## Appointments

- **Calendars and links:** `list_booking_calendars` lists calendar names, duration, approval mode and the public booking URL.
- **Free times:** `list_appointment_slots` with `calendar_name`, `start_date`, `end_date`.
- **Book:** `create_appointment`. Saves immediately as confirmed. Confirm guest, date and time first.
- **Approve, decline, cancel:** `manage_appointment`. Preview, because the guest may be emailed.
- **List:** `list_appointments`.
- Creating calendars or changing availability is done in the web app.

## Projects and tasks

- **Create a project:** `create_project`.
- **Add a task:** `create_task`.
- **Mark done:** set `progress: 100`.
- **Open tasks:** `list_employee_tasks`.

## Documents

- **Categories:** `list_document_categories`.
- **File a PDF or image:** `create_document` only when the owner attached the file in a chat that passes attachments. The CLI cannot upload a local file.
- **Find a document:** `list_documents` with `name`, `document_category_name`, `start_date`, `end_date`.
- **Open or download:** `get_document`.

## Time tracking

- **Check:** `get_employee_current_activity`.
- **Start and stop:** `start_activity`, `stop_activity`.
- **List:** `list_clock_ins`.
- **Correct or add:** `update_clock_in`, `create_clock_in`.
- If the timer needs a work schedule, use `list_schedule_catalog` and `assign_schedule` after a preview.

## Monthly overview

"How did I do this month?": call `get_business_summary` (defaults to the current month, or pass `start_date` and `end_date`). It reports issued sales with drafts separately, cash collected, unpaid and overdue invoices, quotes, supplier bills and expenses.

---

# Part 5. Do this, not that

- **Do** put VAT on invoice lines, quote lines and deal lines when the record is created.
- **Do** offer a real quote with `create_quote` when the owner wants a proposal document.
- **Do** change invoice lines and deal lines by their line id.
- **Do** show every preview and wait for a yes before issuing an invoice, sending a quote acceptance link, or recording a payment.
- **Do** share PDF links promptly; they expire after 15 minutes.
- **Do** say plainly when something needs the web app. **Do not** invent tools or workarounds.
- **Do** tell the owner when a receipt or document cannot be attached. **Do not** pass file paths or guessed references.
- **Do** use example.com addresses only in tests. **Do not** email real clients without the owner's explicit yes.

---

# Part 6. Done in the web app

1. Company legal and tax details, invoice numbering series, logo, PDF branding and IBAN.
2. Creating booking calendars and changing availability.
3. Filing a document when the assistant cannot pass the attached file, including from the talento CLI.
4. Subscription and billing after the trial.

## Safety rules

- When a tool returns a preview, show it in the owner's language and wait. Report totals, VAT and numbers exactly as returned.
- Issuing an invoice, sending a quote acceptance link, recording a payment, and approving, declining or cancelling an appointment need the owner's explicit yes.
- Booking an appointment and filing a document save immediately. Confirm the details first.
- Deleting anything needs the owner's explicit yes.
- Never invent billing details, tax IDs, VAT rates, invoice numbers, addresses or bank details.
- Never repeat a write just to confirm its preview.
- Formal accounting reports are not part of AgenticBotsHQ.

Powered by TalentoHQ
