# AgenticBotsHQ: Bot-First Setup and Daily-Use Guide

You are reading the setup instructions for **AgenticBotsHQ** (https://agenticbotshq.com, powered by **TalentoHQ**).

AgenticBotsHQ is a product of TalentoHQ, and its connection and sign-in run on `mcp.talentohq.com`, operated by the same company.

Human-readable companion: https://agenticbotshq.com/setup/ . Trust pages: [privacy](https://agenticbotshq.com/privacy/), [terms](https://agenticbotshq.com/terms/), [support](https://agenticbotshq.com/support/), [security](https://agenticbotshq.com/security/). Beginner's guide: https://agenticbotshq.com/guide/ .

AgenticBotsHQ is for sole traders, freelancers and micro businesses (under 10 people) who want to run their admin by talking to their AI assistant:
- CRM: clients, contacts, leads, opportunities
- Sales invoicing: drafts, issuing, unpaid lookups, credit notes
- Expenses and purchases: expenses, suppliers, supplier bills, purchase orders
- Deals and proposals: tracked as opportunities; a won deal becomes a draft invoice
- Projects and tasks
- Booking calendars and appointments
- Documents
- Time tracking

Offer: **14-day free trial, no credit card**, then **EUR 10/month or EUR 100/year flat**. Tools only: EUR 0 AI credits, EUR 0 usage charges, no built-in assistant. Supported currencies: **EUR, USD, GBP**.

The owner wants to manage everything from inside their assistant. Your job is to do the work with the tools, and to say plainly when something can only be done in the TalentoHQ web app.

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
3. **Company details.** "What is your legal business name and tax ID?", "Which currency do you bill in (EUR, USD or GBP)?", "What VAT rate do you usually charge?" and "What bank account should appear on your invoices?"
4. **First records.** "Is there a client, supplier or project you want me to add now?"
5. **Working hours.** "What are your usual working days and hours?" You need this if they want to track time (see Time tracking).

## Check the setup first

Call `get_company_settings`. It returns the legal name, tax ID, address, city, country, language, timezone, logo status, enabled modules, currency, tax rates, invoice numbering and bank accounts. Use it to see what is already filled in, and only ask for what is missing.

## What you can configure

Check the live tool list first. Settings tools need Settings permission; if one is missing, skip it and say so. Every settings write shows a preview; confirm only after the owner agrees.

| Need | Tools | Notes |
| --- | --- | --- |
| Legal name, tax ID, city, country, timezone, date format | `update_company_settings` | Account fields: `legal_name`, `id_legal`, `city`, `country_code`, `timezone`, `date_format`. Entity fields: `currency`, `entity_email`, `entity_legal_name`, `entity_id_legal`. The street `address` field failed in testing ("Could not prepare company settings update"). |
| Bank account for invoices | `create_bank_account`, `update_bank_account` | `name`, `iban`, `bic`, `kind` (`bank` or `cash`). |
| Invoice numbering | `update_invoice_numbering` | `invoice_prefix`, `invoice_number` (next number), credit note and simplified series. |
| Catalogue categories | `list_item_categories`, `create_item_category` | `create_item` needs a category. Create one such as "Services" if none exists. |
| Catalogue of services and rates | `create_item`, `list_items` | `name`, `unit_price`, `item_category_name`. |
| Deal pipeline stages | `list_opportunity_stages`, `create_opportunity_stage` | A new account may only have "Proposal". |
| Reasons for won or lost deals | `list_closing_factors`, `create_closing_factor` | Optional when none are configured. |
| Work schedule (needed for the timer) | `list_schedule_catalog`, `assign_schedule` | See Time tracking. |
| First clients, contacts, suppliers | `create_customer`, `create_contact`, `create_provider` | |
| First project and tasks | `create_project`, `create_task` | |

## What you cannot configure

- The company street address (the update fails in testing).
- The logo, unless the assistant can pass a file the owner attached in chat (`logo_attachment_ref`).
- Default VAT rates (they can be read, not changed).
- Enabled modules (read only), subdomain, Verifactu and billing.

Tell the owner these are done in the TalentoHQ web app, and do not claim you set them.

Finish with a short summary of what is ready and 2 or 3 example requests for their business.

---

# Part 4. Recipes that were tested (31 December 2026 and 1 January 2027, demo account)

Each recipe was run through the tools. "Saves immediately" means there is no preview.

## Clients and contacts (CRM)

- **Add a client:** `create_customer` with `name`, and optionally `email`, `legal_name`, `vat_number`, `country_code`, `payment_terms_days`, `preferred_payment_method` (`bank_transfer` or `credit_card`). Saves immediately.
- **Add a contact:** `create_contact` with `name`, `customer_name`, `email`, `phone`, `title`. Saves immediately.
- **Find a client:** `list_customers` with `name`. Details: `get_customer`. History: `summarize_customer`.
- **Update a client:** `edit_customer` with `find_by_name` or `customer_id`. Address fields are `address_a`, `address_b`, `city`, `post_code`, `province`, `country_code`.
- **Add a note:** `create_crm_comment` with `target_type` (`customer`, `lead`, `opportunity`, `assignment`), `target_id`, `body`.
- **Log a call or meeting:** `create_assignment` with `title`, `activity_type`, `contact_name`, `start_at`, `status`.
- **Create a deal:** `create_opportunity` with `name`, `customer_name`, `contact_name`, `expected_amount`, `expected_close_date`, and `lines` (`name`, `quantity`, `unit_price`, `tax_name`, for example `"IVA General"`). Put the VAT on each line from the start.
- **Edit deal lines:** `get_opportunity` shows each line's `opportunity_line_id`. `edit_opportunity` with `lines`: pass `id` to change a line, or `id` plus `_destroy: true` to remove it. A line without `id` is added as a new line.
- **Move a deal:** `change_opportunity_stage` with `opportunity_name`, `stage_name`. The stage must exist.
- **Mark won:** `close_opportunity` with `outcome: "won"`, `actual_amount`, `actual_amount_period` (`one_time`, `monthly`, `annual`), and `closing_factor_name` if the account has closing reasons.
- **Deal to draft invoice:** `convert_opportunity_to_invoice` with `opportunity_id`. The preview shows the full invoice totals. Every deal line needs a tax; otherwise it fails with "Missing tax on: ... (line_id N). Update them with edit_opportunity first." Set the tax on that line by ID and try again.

## Quotes

- **Create a quote:** `create_quote` with `customer_name`, `quote_lines` (`item_name`, `quantity`, `unit_price`, `tax_percentage`), optional `expires_on`, `notes`, `terms`. Or pass `opportunity_id` to prefill from a deal. Preview, then confirm. It is saved as a draft.
- **Edit a draft quote:** `get_quote` shows each `quote_line_id`. `edit_quote` with `quote_id` and `quote_lines` (pass `id` to change, `id` plus `_destroy: true` to remove).
- **Give it a number:** `transition_quote` with `action: "submit"`, then `"approve"`. Each step shows a preview.
- **Quote PDF:** `get_quote` returns a "PDF download URL (valid 15 min)". Share it with the owner promptly, because it expires.
- **Send to the client:** `send_quote_acceptance_link` with `quote_id` emails the client a public page where they can accept. Preview first, and only confirm after the owner's explicit yes.
- **Record the answer:** `transition_quote` with `"accept"` or `"decline"`.
- **Accepted quote to invoice:** `convert_quote_to_invoice` with `quote_id`. Creates a draft invoice after preview.
- **List:** `list_quotes` with `status`, `customer_name`, or `ready_to_invoice: true`.
- **Delete:** `delete_quote` for draft or rejected quotes.

## Invoices

- **Draft:** `create_invoice` with `customer_name` and `invoice_lines` (`item_name`, `quantity`, `unit_price`, `tax_percentage`). Preview shows subtotal, VAT, total and due date. Confirm with `confirm_action`.
- **Edit a draft:** `edit_invoice` with `invoice_id`. Use the ID: `find_by_customer` fails when the client has more than one draft. `get_invoice` shows each `invoice_line_id`; pass it as `id` to change a line, or with `_destroy: true` to remove it.
- **Issue:** `send_invoice` with `invoice_id`. Preview, then confirm only after the owner's explicit yes. The invoice gets its number.
- **Invoice PDF:** `get_invoice` returns a "PDF download URL (valid 15 min)" that downloads without a web login, plus a web URL that needs a login.
- **Record a payment:** `record_invoice_payment` with `invoice_number` or `invoice_id`, optional `amount` (omit for the full pending balance), `paid_on`, `bank_account_name`. Preview, then confirm. Partial payments show as "partially paid".
- **Who owes me:** `list_invoices` with `status: "sent"` and `response_format: "detailed"` shows "Payment: not paid" or "partially paid" and the due date. `list_invoices` also has `payment_status` (`paid`, `unpaid`, `overdue`), but CLI 1.0.14 rejects it; hosted MCP clients can use it. `get_business_summary` gives unpaid and overdue totals.
- **Credit note:** `create_invoice` with `invoice_kind: "rectification"`, `rectified_invoice_id`, `customer_name`, and lines with negative `quantity`. Creates an R1 draft after preview.
- **Delete a draft:** `delete_invoice` deletes an unnumbered draft after preview. Issued invoices cannot be deleted; use a credit note.

## Expenses and suppliers

- **Add a supplier:** `create_provider` with `name`, `email`, `country_code`.
- **Log an expense:** `list_expense_categories`, then `create_expense` with `name`, `generated_on`, `total`, optional `tax_amount`, `expense_category_name`. Saved as pending approval.
- **Receipt:** `attachment_refs` only works with a file attached in a chat client that supports it. A reference that cannot be found is now rejected with an error and nothing is saved. The CLI cannot upload files.
- **Delete an expense:** `delete_expense` with `expense_id` or `name`. Preview, then confirm.
- **Supplier bill:** `create_purchase_invoice` with `provider_name`, `invoice_number`, `issue_date`, `due_date`, and `lines` (`description`, `base_amount`, `tax_percentage`), or `total`. Preview, then confirm. Mark paid later with `edit_purchase_invoice` and `paid_on`.
- **This month's expenses:** `get_current_datetime`, then `list_expenses` with `start_date`, `end_date`, `scope: "all"`. Also check `list_purchase_invoices`.

## Appointments

- **Calendars:** `list_booking_calendars` lists calendar names, duration, approval mode and the public booking URL. Use `response_format: "detailed"` for the URL.
- **Free times:** `list_appointment_slots` with `calendar_name`, `start_date`, `end_date`.
- **Book:** `create_appointment` with `calendar_name`, `date`, `start_time`, `end_time`, `invitee_name`, optional `invitee_email`. Saves immediately as confirmed. `send_confirmation` defaults to false; set it true only if the owner wants the guest emailed.
- **Approve, decline, cancel:** `manage_appointment` with `action` and `appointment_id` or calendar plus guest name. Preview, because the guest is emailed. Approve only applies to pending requests.
- **List:** `list_appointments`, with `status` for pending, cancelled or declined.
- Moving an appointment: cancel it (after a yes) and book the new time.
- Creating calendars or changing availability: web app only.

## Projects and tasks

- **Create a project:** `create_project` with `name`, `start_on`, `end_on`, `status`. New projects get the lists Pending, Started, Completed, Postponed.
- **Add a task:** `create_task` with `name`, `project_name`, `assigned_employees`, `start_on`, `end_on`.
- **Assign or change:** `update_task` with `task_id`. `assigned_employees` replaces the whole list.
- **Mark done:** set `progress: 100`. Moving a task to the "Completed" list did not mark it completed in testing.
- **Open tasks:** `list_employee_tasks` with `scope: "all"`, optionally `project_name` or `project_id`.

## Documents

- **Categories:** `list_document_categories`.
- **File a PDF or image:** `create_document` with `attachment_refs`, optional `name`, `document_category_name`. Only works when the owner attached the file in a chat client that passes attachments. The CLI cannot upload a local file. Saves immediately.
- **Find a document:** `list_documents` with `name`, `document_category_name`, `start_date`, `end_date`.
- **Open or download:** `get_document` with `document_id` or `name` returns metadata and download links. Not tested with a real file, because none could be filed from the CLI.

## Time tracking

- **Check if clocked in:** `get_employee_current_activity`. The name can be omitted to check the owner.
- **Start and stop:** `start_activity` (optional `task_id`), `stop_activity`.
- If start fails with "No active work schedule found for today. Assign a schedule with assign_schedule first.", the owner has no work schedule. List options with `list_schedule_catalog`, and offer to assign one with `assign_schedule` (`employee_name`, `schedule_category_name`, `start_on`). It shows a preview. Explain that it sets their working hours from that date.
- If stop fails with "An error occurred while stopping activity" right after starting, check `get_employee_current_activity` and `list_clock_ins`: in testing the short run was lost. Tell the owner, and add the time with `create_clock_in` if they want it recorded.
- **List and weekly total:** `list_clock_ins` with `start_date`, `end_date`. The summary shows total hours.
- **Correct:** `update_clock_in` with `employee_name`, `clock_in_date`, and new `start_on`, `start_hour`, `end_on`, `end_hour`.
- **Add a missed record:** `create_clock_in` with the same time fields. It only works on days covered by a work schedule.

## Monthly overview

"How did I do this month?": call `get_business_summary` (defaults to the current month, or pass `start_date` and `end_date`). It reports issued sales with drafts separately, cash collected, unpaid and overdue invoices, quotes, supplier bills, expenses and the pipeline.

---

# Part 5. Do this, not that

- **Do** start onboarding with `get_company_settings`. **Do not** tell the owner company details can only be set in the web app, except the street address, logo and default VAT.
- **Do** put VAT on deal lines when the deal is created. If a line has no tax, **do** fix it by its line ID with `edit_opportunity`. **Do not** add a line without `id`, because that duplicates it.
- **Do** change invoice lines by their `invoice_line_id`.
- **Do** offer a real quote with `create_quote` when the owner wants a proposal document.
- **Do** mark tasks done with `progress: 100`. **Do not** rely on moving them to the "Completed" list.
- **Do** identify drafts by invoice ID. **Do not** use the client name when the client has several drafts.
- **Do** show every preview and wait for a yes. **Do not** use the CLI `-y` flag unless the owner has already agreed to that exact change.
- **Do** tell the owner when a receipt or document cannot be attached. **Do not** pass file paths or guessed references.
- **Do** check the work schedule if the timer fails. **Do not** tell the owner time tracking is broken before checking.
- **Do** share PDF links promptly; they expire after 15 minutes.
- **Do** say plainly when something needs the web app. **Do not** invent tools or workarounds.
- **Do** use example.com addresses only in tests. **Do not** email real clients without the owner's explicit yes.

---

# Part 6. Needs the web app for now

1. The company street address (the settings update fails) and the logo when the assistant cannot pass attachments.
2. Changing default VAT rates, and enabling or disabling modules.
3. Creating booking calendars and changing availability.
4. Filing documents, receipts or a logo when the assistant cannot pass attachments (including from the talento CLI).
5. Deleting clients, contacts, deals, projects or tasks.
6. Subscription and billing after the trial.

## Safety rules

- When a tool returns a preview, show it in the owner's language and wait. Report totals, VAT and numbers exactly as returned.
- Issuing an invoice, sending a quote acceptance link, and approving, declining or cancelling an appointment need the owner's explicit yes.
- Booking an appointment and filing a document save immediately. Confirm the details first.
- Deleting anything needs the owner's explicit yes.
- Never invent billing details, tax IDs, VAT rates, invoice numbers, addresses or bank details.
- Never repeat a write just to confirm its preview.
- HR and people-management features and accounting reports are not part of AgenticBotsHQ.

Powered by TalentoHQ
