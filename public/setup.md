# AgenticBotsHQ: Bot-First Setup and Daily-Use Guide

AgenticBotsHQ is invoicing, proposals and quotes, payment status, expenses, supplier and purchase invoices, customers, CRM, projects, time tracking, booking calendars and documents for freelancers and micro businesses (under 10 people). It is built for Europe: VAT on invoice lines, euro pricing, and a site in English, Spanish, German, French and Italian. It is usable worldwide, with invoices in EUR, USD or GBP. The owner runs it by talking to their own AI bot. Powered by TalentoHQ.

This is invoicing, expenses and bookkeeping basics. It does not produce formal accounting reports.

You are reading the setup instructions for **AgenticBotsHQ** (https://agenticbotshq.com, powered by **TalentoHQ**).

AgenticBotsHQ is a product of TalentoHQ, and its connection and sign-in run on `mcp.talentohq.com`, operated by the same company.

Human-readable companion: https://agenticbotshq.com/setup/ . Full capability reference: https://agenticbotshq.com/llms-full.txt . Trust pages: [privacy](https://agenticbotshq.com/privacy/), [terms](https://agenticbotshq.com/terms/), [support](https://agenticbotshq.com/support/), [security](https://agenticbotshq.com/security/). Beginner's guide: https://agenticbotshq.com/guide/ .

## What your bot can do

- Draft a sales invoice with VAT on each line, show the totals, and issue it only after the owner confirms. Example: "Bill Marta for 6 hours of design at €45 an hour, VAT 21%."
- List invoices and open one to see whether it is paid or still open. Example: "Who hasn't paid me?"
- Track a proposal as a deal and turn a won deal into a draft invoice. Example: "Mark the Acme redesign as won, then draft the invoice."
- Add clients, contacts, suppliers, expenses, purchase invoices and purchase orders.
- Keep projects and tasks, list appointments, check free slots, and book a visit.
- File a PDF or photo attached in chat, and clock time in and out.

## Limits

- Web app only: company legal and tax details, invoice numbering series, logo, PDF branding and IBAN, creating booking calendars, and subscription billing.
- Formal quote PDFs live in the web app. The bot tracks proposals as opportunities and converts won ones to draft invoices.
- Recording a customer payment on a sales invoice is not a live bot command. The bot can report payment status.
- No formal accounting reports, no VAT returns, and no country tax filing.
- Confirm before issuing or sending an invoice, and before any irreversible action.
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
2. **The goal.** "What would you most like help with: invoices, clients, expenses, proposals, projects, appointments, documents or hours?"
3. **How they bill.** "Which currency do you bill in (EUR, USD or GBP)?" and "What VAT rate do you usually put on an invoice line?"
4. **First records.** "Is there a client, supplier or project you want me to add now?"
5. **Working hours.** "What are your usual working days and hours?" You need this if they want to track time.

Company legal and tax details, invoice numbering, the logo, PDF branding and the IBAN are set in the TalentoHQ web app. Tell the owner that plainly. Do not claim you saved them.

Finish with a short summary of what is ready and 2 or 3 example requests for their business.

---

# Part 4. What the live tools support

Use the command names from the live tool list. The names below match the `talento` CLI. On MCP, use the matching tool the server returns.

## Clients and contacts (CRM)

- **Add a client:** `talento customers create` with the name. Saves immediately.
- **Add a contact:** `talento contacts create`. Saves immediately.
- **Find a client:** `talento customers list`, then `talento customers get` or `talento customers summarize-customer`.
- **Update a client:** `talento customers update`.
- **Add a note:** `talento crm comment-create`.
- **Log a call or meeting:** `talento crm create-assignment`.

## Proposals

- **Track a proposal:** `talento opportunities create` with the customer, the lines, and VAT on each line.
- **Edit lines:** `talento opportunities get`, then `talento opportunities update`.
- **Mark won or lost:** `talento opportunities close`.
- **Won proposal to draft invoice:** `talento opportunities convert-to-invoice`. Show the preview. Every line needs a tax.
- Formal quote PDFs stay in the web app.

## Invoices

- **Draft:** `talento invoices create` with the customer and lines, including VAT on each line. Show the preview. Confirm only after the owner agrees.
- **Edit a draft:** `talento invoices update`.
- **Issue:** `talento invoices send`. Preview, then confirm only after the owner's explicit yes.
- **Who owes me:** `talento invoices list` and `talento invoices get`. The invoice detail includes payment status.
- **Reopen:** `talento invoices reopen` after a confirmation preview, when the invoice can still be reopened.
- Recording a customer payment is not a live bot command. Say so, and point to the web app.

## Expenses and suppliers

- **Add a supplier:** `talento providers create`.
- **Log an expense:** `talento expenses categories`, then `talento expenses create`.
- **Supplier bill:** `talento purchases create-purchase-invoice`. Preview, then confirm. Mark it paid later with `talento purchases edit-purchase-invoice`.
- **Purchase order:** `talento purchases create-purchase-order`, then `talento purchases transition-purchase-order` after a preview.
- **This month's spend:** `talento expenses list` and `talento purchases list-purchase-invoices`.

## Appointments

- **List:** `talento appointments list`.
- **Free times:** `talento appointments slots` on a named calendar.
- **Book:** `talento appointments create`. Saves immediately as confirmed. Confirm guest, date and time first.
- **Approve, decline, cancel:** `talento appointments manage`. Preview, because the guest may be emailed.
- Creating calendars stays in the web app.

## Projects and tasks

- **Create a project:** `talento projects create`.
- **Add a task:** `talento tasks create-task`.
- **Update:** `talento tasks update-task`.
- **Open tasks:** `talento tasks list-employee-tasks`.

## Documents

- **Categories:** `talento documents list-document-categories`.
- **File a PDF or image:** `talento documents create-document` only when the owner attached the file in a chat that passes attachments. The CLI cannot upload a local file.

## Time tracking

- **Check:** `talento time get-employee-current-activity`.
- **Start and stop:** `talento time start-activity`, `talento time stop-activity`.
- **List:** `talento time list-clock-ins`.
- **Correct or add:** `talento time update-clock-in`, `talento time create-clock-in`.
- If the timer needs a work schedule, use `talento schedules catalog` and `talento schedules assign` after a preview.

---

# Part 5. Do this, not that

- **Do** put VAT on invoice lines and proposal lines when the record is created.
- **Do** show every preview and wait for a yes before issuing an invoice or any irreversible action.
- **Do** say plainly when something needs the web app. **Do not** invent tools or workarounds.
- **Do** tell the owner when a receipt or document cannot be attached. **Do not** pass file paths or guessed references.
- **Do** use example.com addresses only in tests. **Do not** email real clients without the owner's explicit yes.
- **Do not** claim formal quote PDFs, sales-invoice payment recording, company settings, numbering, logo, IBAN, or formal accounting reports.

---

# Part 6. Needs the web app

1. Company legal and tax details, invoice numbering series, logo, PDF branding and IBAN.
2. Formal quote PDFs.
3. Creating booking calendars and changing availability.
4. Recording a customer payment on a sales invoice.
5. Filing a document when the assistant cannot pass the attached file, including from the talento CLI.
6. Subscription and billing after the trial.

## Safety rules

- When a tool returns a preview, show it in the owner's language and wait. Report totals, VAT and numbers exactly as returned.
- Issuing an invoice, and approving, declining or cancelling an appointment, need the owner's explicit yes.
- Booking an appointment and filing a document save immediately. Confirm the details first.
- Deleting anything needs the owner's explicit yes.
- Never invent billing details, tax IDs, VAT rates, invoice numbers, addresses or bank details.
- Never repeat a write just to confirm its preview.
- Formal accounting reports are not part of AgenticBotsHQ.

Powered by TalentoHQ
