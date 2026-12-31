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
2. **The goal.** "What would you most like help with: invoices, clients, expenses, proposals, projects, appointments, documents or hours?"
3. **Money details.** "Which currency do you bill in (EUR, USD or GBP)?" and "What VAT rate do you usually charge?" Note the answers. You cannot change company currency or default VAT with the tools.
4. **First records.** "Is there a client, supplier or project you want me to add now?"
5. **Working hours.** "What are your usual working days and hours?" You need this if they want to track time (see Time tracking).

## What you can configure

Check the live tool list first. Settings tools need Settings permission; if one is missing, skip it and say so.

| Need | Tools | Notes |
| --- | --- | --- |
| Deal pipeline stages | `list_opportunity_stages`, `create_opportunity_stage` | A new account may only have "Proposal". Add stages such as "Negotiation" only if the owner wants them. |
| Reasons for won or lost deals | `list_closing_factors`, `create_closing_factor` | **Required** to mark a deal won or lost. If none exist, create one or two with the owner, for example "Client accepted the proposal" and "Price too high". |
| Client categories and lead sources | `create_customer_category`, `create_lead_source` | Only if useful for this business. |
| Work schedule (needed for the timer) | `list_schedule_catalog`, `assign_schedule` | See Time tracking. |
| First clients, contacts, suppliers | `create_customer`, `create_contact`, `create_provider` | |
| First project and tasks | `create_project`, `create_task` | |
| Catalogue of services and rates | `create_item`, `list_items` | `create_item` requires `name` and `unit_price`. It also needs an item category (`item_category_name` or `item_category_id`). If the account has none, there is no tool to create or list one; skip the catalogue and type lines directly on invoices and deals. |

## What you cannot configure

Company legal name and tax ID, currency, default VAT, invoice numbering, logo, bank details and enabled modules cannot be read or changed with the tools. There is no tool that shows company settings. Tell the owner these are set in the TalentoHQ web app, and do not claim you set them.

Finish with a short summary of what is ready and 2 or 3 example requests for their business.

---

# Part 4. Recipes that were tested (31 December 2026, demo account)

Each recipe was run through the tools. "Saves immediately" means there is no preview. The 31 December test used the talento CLI. File upload from that CLI was not possible.

## Clients and contacts (CRM)

- **Add a client:** `create_customer` with `name`, and optionally `email`, `legal_name`, `vat_number`, `country_code`, `payment_terms_days`, `preferred_payment_method` (`bank_transfer` or `credit_card`). Saves immediately.
- **Add a contact:** `create_contact` with `name`, `customer_name`, `email`, `phone`, `title`. Saves immediately.
- **Find a client:** `list_customers` with `name`. Details: `get_customer`. History: `summarize_customer`.
- **Update a client:** `edit_customer` with `find_by_name` or `customer_id`. Put the postal address in the `address` object, with `address_a`, `address_b`, `city`, `post_code`, `province` and `country_code`. `country_code` can also be sent at the top level.
- **Add a note:** `create_crm_comment` with `target_type` (`customer`, `lead`, `opportunity`, `assignment`), `target_id`, `body`.
- **Log a call or meeting:** `create_assignment` with `title`, `activity_type`, `contact_name`, `start_at`, `status`. Check the category in the result; it may default to "Email".
- **Create a deal:** `create_opportunity` with `name`, `customer_name`, `contact_name`, `expected_amount`, `expected_close_date`, and `lines` (`name`, `quantity`, `unit_price`, `tax_name`, for example `"IVA General"`). **Put the VAT on each line from the start.**
- **Move a deal:** `change_opportunity_stage` with `opportunity_name`, `stage_name`. The stage must exist.
- **Mark won:** `close_opportunity` with `outcome: "won"`, `actual_amount`, `actual_amount_period` (`one_time`, `monthly`, `annual`), `closing_factor_name`.
- **Deal to draft invoice:** `convert_opportunity_to_invoice` with `opportunity_id`. Preview, then `confirm_action`. Every deal line needs a tax, otherwise confirming fails with "Select tax on every opportunity line before creating an invoice".

## Invoices

- **Draft:** `create_invoice` with `customer_name` and `invoice_lines` (`item_name`, `quantity`, `unit_price`, `tax_percentage`). Preview shows subtotal, VAT, total and due date. Confirm with `confirm_action`.
- **Edit a draft:** `edit_invoice` with `invoice_id`. Use the ID: `find_by_customer` fails when the client has more than one draft. You can change notes, dates, discounts and add lines. You cannot reliably change or remove an existing line, because line IDs are not returned; a line without `id` is added as a new line.
- **Issue:** `send_invoice` with `invoice_id`. Preview, then confirm only after the owner's explicit yes. The invoice gets its number.
- **Look up:** `list_invoices` with `status`, `company`, `start_date`, `end_date`, and `response_format: "detailed"` to see payment status and due dates. `get_invoice` with `invoice_id` or `invoice_number`.
- **Who owes me:** `list_invoices` with `status: "sent"` and `response_format: "detailed"`, then pick those with "Payment: not paid". Compare due dates with today (`get_current_datetime`) to find overdue ones.
- **Credit note:** `create_invoice` with `invoice_kind: "rectification"`, `rectified_invoice_id`, `customer_name`, and lines with negative `quantity`. Creates an R1 draft after preview.
- **Record a payment on a sales invoice:** not possible with the tools.
- **Invoice PDF:** not available through the tools.

## Expenses and suppliers

- **Add a supplier:** `create_provider` with `name`, `email`, `country_code`.
- **Log an expense:** `list_expense_categories`, then `create_expense` with `name`, `generated_on`, `total`, optional `tax_amount`, `expense_category_name`. Saved as pending approval.
- **Receipt:** `create_expense` accepts `attachment_refs`. Those refs only work when the host chat passes the attached file to the MCP tool. The 31 December test ran from the CLI and could not upload a file, so do not claim that receipt upload works from the CLI. Do not claim that an MCP chat host can attach a receipt either: that path was not verified in this test. If the file cannot be passed, say so. Do not pass a made-up reference, because the expense is saved without the file and without an error.
- **Supplier bill:** `create_purchase_invoice` with `provider_name`, `invoice_number`, `issue_date`, `due_date`, and `lines` (`description`, `base_amount`, `tax_percentage`), or `total`. Preview, then confirm. Mark paid later with `edit_purchase_invoice` and `paid_on`. `attachment_refs` on a supplier bill follows the same file rule as receipts: from the CLI it was not verified, and a made-up reference was ignored.
- **This month's expenses:** `get_current_datetime`, then `list_expenses` with `start_date`, `end_date`, `scope: "all"`. Also check `list_purchase_invoices`.

## Proposals and quotes

There is no tool that creates a quote or proposal document. Track the proposal as a deal (`create_opportunity`), and when the client accepts, mark it won and offer to convert it to a draft invoice. If the owner wants a formatted quote document, say that quote documents are made in the TalentoHQ web app.

## Appointments

- **Free times:** `list_appointment_slots` with `calendar_name`, `start_date`, `end_date`. There is no tool that lists calendars; if you do not know the name, ask the owner.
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
- **Open tasks:** `list_employee_tasks` with `scope: "all"`. There is no project filter.

## Documents

- **Categories:** `list_document_categories`.
- **File a PDF or image:** `create_document` with `attachment_refs`, optional `name`, `document_category_name`. From the CLI, the 31 December test could not file a document: the call failed because the referenced chat document could not be found, and the CLI cannot pass a local file. On an MCP chat host, filing can work only when the host chat passes the file to the MCP tool. That host path was not verified in the CLI test, so do not claim it works unless the host actually provided a usable attachment ref. When a valid ref is accepted, filing saves immediately.
- **Find or download a filed document:** not possible with the tools.

## Time tracking

- **Check if clocked in:** `get_employee_current_activity` with `employee_name`. Without a name it returns "Employee not found".
- **Start and stop:** `start_activity` (optional `task_id`), `stop_activity`.
- If start fails with "No active schedule found for today", the owner has no work schedule. Check with `get_employee_schedule`, list options with `list_schedule_catalog`, and offer to assign one with `assign_schedule` (`employee_name`, `schedule_category_name`, `start_on`). It shows a preview. Explain that it sets their working hours from that date.
- **List and weekly total:** `list_clock_ins` with `start_date`, `end_date`. The summary shows total hours.
- **Correct:** `update_clock_in` with `employee_name`, `clock_in_date`, and new `start_on`, `start_hour`, `end_on`, `end_hour`.
- **Add a missed record:** `create_clock_in` with `start_on`, `start_hour`, `end_on`, `end_hour`, and `employee_name` when needed. It only works on days covered by a work schedule.

## Monthly overview

"How did I do this month?": `get_current_datetime`, then `list_invoices` for the month (detailed), `list_expenses`, `list_purchase_invoices`, and `get_crm_dashboard` with `section: "pipeline"`. Report issued invoices as sales, not the total of all invoices, because that total includes drafts. There is no single report tool.

---

# Part 5. Do this, not that

- **Do** put VAT on deal lines when the deal is created. **Do not** try to add it later: the lines get duplicated and cannot be removed.
- **Do** mark tasks done with `progress: 100`. **Do not** rely on moving them to the "Completed" list.
- **Do** identify drafts by invoice ID. **Do not** use the client name when the client has several drafts.
- **Do** check `list_closing_factors` before marking a deal won. **Do not** invent a reason; create one with the owner if none exist.
- **Do** show every preview and wait for a yes. **Do not** use the CLI `-y` flag unless the owner has already agreed to that exact change.
- **Do** tell the owner when a receipt or document cannot be attached. **Do not** pass file paths or guessed references. From the CLI, file upload was not possible in the 31 December test. On an MCP chat host, only use `attachment_refs` when the host actually passed the file to the tool.
- **Do** check the work schedule if the timer fails. **Do not** tell the owner time tracking is broken before checking.
- **Do** say plainly when something needs the web app. **Do not** invent tools or workarounds.
- **Do** use example.com addresses only in tests. **Do not** email real clients without the owner's explicit yes.

---

# Part 6. Needs the web app for now

1. Company legal and tax details, currency, default VAT, invoice numbering, logo and bank details.
2. Recording a payment on a sales invoice.
3. Getting or downloading an invoice PDF.
4. Quote and proposal documents.
5. Creating booking calendars, changing availability and getting booking links.
6. Finding, opening or downloading filed documents. Attaching files from the CLI. Attaching files when an MCP chat host cannot pass the file to the tool.
7. Creating catalogue item categories.
8. Deleting expenses, clients, deals, draft invoices or tasks.
9. Subscription and billing after the trial.

## Safety rules

- When a tool returns a preview, show it in the owner's language and wait. Report totals, VAT and numbers exactly as returned.
- Issuing an invoice and approving, declining or cancelling an appointment need the owner's explicit yes.
- Booking an appointment and filing a document save immediately. Confirm the details first. Filing still needs a real attachment ref from the host chat.
- Never invent billing details, tax IDs, VAT rates, invoice numbers, addresses or bank details.
- Never repeat a write just to confirm its preview.
- HR and people-management features and accounting reports are not part of AgenticBotsHQ.

Powered by TalentoHQ
