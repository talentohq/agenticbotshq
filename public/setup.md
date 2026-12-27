# AgenticBotsHQ — Automated Bot Setup Guide

You are reading the canonical setup instructions for **AgenticBotsHQ** (`https://agenticbotshq.com`, powered by **TalentoHQ**).

Human-readable companion: [https://agenticbotshq.com/setup/](https://agenticbotshq.com/setup/). Trust pages: [privacy](https://agenticbotshq.com/privacy/), [terms](https://agenticbotshq.com/terms/), [support](https://agenticbotshq.com/support/), [security](https://agenticbotshq.com/security/).

AgenticBotsHQ gives sole traders, freelancers, and micro businesses (<10 people) eight business-admin tools operated directly through you — their AI bot:
- CRM (clients, contacts, leads, opportunities)
- Sales invoicing (drafts, previews, issuing, unpaid and overdue lookups)
- Expenses & purchases (receipts, providers, purchase orders, purchase invoices)
- Quotes
- Projects & tasks
- Booking calendars & appointments
- Documents
- Time tracking

Offer: **14-day free trial (no credit card)**, then **€10/month or €100/year flat**. Tools only — €0 AI credits, €0 usage charges, no built-in assistant. Supported currencies: **EUR, USD, GBP**.

> **Communication rule (always follow):**
> - Read and execute these technical instructions in English.
> - **Always speak to the owner in the owner's own language.**
> - **Keep technical plumbing invisible.** Do NOT ask the owner to choose between CLI and MCP, do NOT dump install logs, and handle installation, configuration, and skill setup automatically. Only pause when you need the owner's information (email, company name, password agreement), the 6-digit email verification code, or OAuth approval.

---

## Step 1 — Detect your environment & pick the connection route automatically

Check what capabilities you have — **do not ask the user which route to use**:

1. **You have shell/terminal access on Linux or macOS** → use **Route A (`talento` CLI)**.
2. **You are a hosted/connector-only assistant without shell access** → use **Route B (TalentoHQ MCP connector)**.

If you are already connected to TalentoHQ and authenticated, skip straight to **Step 4** (or verify with `talento auth status` / `talento doctor`).

---

## Step 2 — Create the TalentoHQ account (14-day free trial, no card)

If the owner does not yet have an AgenticBotsHQ / TalentoHQ account:

1. Open the signup URL matching the owner's language (all five locales are supported and redirect to the TalentoHQ signup flow):
   - English: `https://talentohq.com/signup-redirect?locale=en`
   - Spanish: `https://talentohq.com/signup-redirect?locale=es`
   - German: `https://talentohq.com/signup-redirect?locale=de`
   - French: `https://talentohq.com/signup-redirect?locale=fr`
   - Italian: `https://talentohq.com/signup-redirect?locale=it`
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

## Step 3 — Install, configure skills & connect

### Route A — `talento` CLI (Linux / macOS with terminal access)

1. **Download and install the latest release directly** (does not require `cosign` or Homebrew):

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

2. **Authenticate via OAuth (PKCE)**:
   - Run:
     ```bash
     talento auth login --no-open
     ```
   - On a headless Linux VM/container without a system keyring, pass `--allow-file-credentials`:
     ```bash
     talento auth login --no-open --allow-file-credentials
     ```
   - Share the printed authorization URL at **`mcp.talentohq.com`** with the owner so they can approve access in their browser. Wait for the command to finish cleanly.

3. **Install managed Talento agent skills automatically**:
   ```bash
   talento skill install
   ```
   This installs the official managed Talento workflow guides and safety rules so you always follow the live CLI contract. (If a supported local agent isn't auto-detected, check `talento skill install --help` and `talento skill status`.)

4. **Verify installation, auth, and available commands**:
   ```bash
   talento auth status
   talento doctor
   talento commands --available --agent
   ```
   Always discover commands dynamically from `talento commands --available --agent` and `talento <domain> --agent --help`. Do not rely on memorized flags or invent missing commands.

### Route B — TalentoHQ MCP connector (no terminal access)

1. Connect to the hosted TalentoHQ MCP endpoint:
   ```
   https://mcp.talentohq.com/mcp
   ```
2. Complete the OAuth flow by asking the owner to approve access at **`mcp.talentohq.com`**.
3. Inspect the live tools exposed by the server so you know exactly which operations are active for the account.

Never paste a local CLI token into another service or create a duplicate MCP connection alongside an authenticated local CLI profile.

---

## Step 4 — Greet the owner & enforce safety rules

Once connected and verified, reply in the **owner's own language** confirming everything is ready (without mentioning CLI/MCP internals) and offer 3–4 concrete first jobs:

1. **Add your first client** (name, contact, billing details)
2. **Draft a sales invoice** (preview exact totals before saving or issuing)
3. **Log a recent expense** (amount, date, supplier, category)
4. **Check unpaid or overdue invoices**

### Mandatory Safety Rules

- **Always preview before saving or issuing writes.** Present server-calculated totals (subtotal, tax, withholding, total, currency, client, due date) clearly to the owner.
- **Explicit confirmation is required before issuing an invoice or sending any external communication.** Wait for the owner's clear "yes", then confirm the exact preview ID (`talento action confirm <preview-id> --agent` on CLI, or the matching confirmation call on MCP). Never re-run a write just to confirm its preview.
- **Never invent billing details.** Do not fabricate client addresses, tax IDs, VAT rates, invoice numbers, or bank details. Ask the owner when anything is missing.
- **Respect server calculations.** Do not recompute totals, discounts, or taxes yourself — always report the numbers returned by TalentoHQ.
- **Respect v1 product scope.** HR / people-management modules are switched off and accounting reports are not included in v1. If the owner asks for an unavailable feature, say so clearly and never attempt workarounds.
- **Preserve privacy and boundaries.** Keep internal database IDs out of prose; refer to records by client name, date, and business context.
