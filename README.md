# AgenticBotsHQ

Static marketing site for **agenticbotshq.com** (EN, ES, DE, FR, IT), plus bot onboarding and discovery files (`/setup.md`, `/llms.txt`, `/robots.txt`, `/sitemap.xml`). Deployed with **Kamal 2** using Nginx inside a Docker container and pushed to **GitHub Container Registry** (`ghcr.io/talentohq/agenticbotshq`).

## Structure

- `public/` — Served static site root (`index.html`, `es/`, `de/`, `fr/`, `it/`, module pages, `/guide`, `setup/`, `privacy/`, `terms/`, `support/`, `security/`, `setup.md`, `llms.txt`, `llms-full.txt`, `robots.txt`, `sitemap.xml`, `.well-known/`, `assets/`)
- `nginx.conf` & `security-headers.conf` — Nginx config with `/up` healthcheck, `www.` → apex redirect, clean URLs (`/privacy` → `/privacy/index.html`), `/.well-known/` serving, relative directory redirects, gzip, cache headers, security headers, and `text/markdown; charset=utf-8` for `/setup.md`
- `Dockerfile` & `.dockerignore` — Minimal `nginx:1.27-alpine` image (allowlist `.dockerignore` keeps `config/`, `.kamal/`, and `.git/` out of the image)
- `config/deploy.yml` & `.kamal/secrets` — Kamal 2 configuration for `agenticbotshq.com` with automatic SSL

## Local Preview

```bash
python3 -m http.server 8000 --directory public
```

Clean URLs such as `/privacy` are rewritten by `nginx.conf` in production. For a local preview that matches that behavior:

```bash
python3 scripts/preview.py
```

Or test the exact production container:

```bash
docker build -t agenticbotshq:local .
docker run --rm -p 127.0.0.1:8080:80 agenticbotshq:local
```

## Deploy with Kamal 2

1. Update `YOUR_SERVER_IP` in `config/deploy.yml` (and `builder.arch` / `registry.username` if needed).
2. Ensure DNS records for `agenticbotshq.com` and `www.agenticbotshq.com` point to your server IP.
3. Export a GitHub Personal Access Token with `write:packages` and `read:packages` scopes:
   ```bash
   export KAMAL_REGISTRY_PASSWORD=ghp_...
   ```
4. Run first-time server bootstrap:
   ```bash
   kamal setup
   ```
5. For subsequent releases:
   ```bash
   kamal deploy
   ```
