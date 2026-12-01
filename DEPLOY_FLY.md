# Deploying Grind on Fly.io

Grind runs on one always-on Fly machine in `iad` (`shared-cpu-1x`, 512 MB RAM plus 1 GB swap). The database stays on Neon Postgres. This replaces the Render free service, which slept when idle and could be suspended at its bandwidth cap.

What is in the repo:

| File | Purpose |
| --- | --- |
| `Dockerfile` | Production image: Python 3.12, gunicorn with 2 workers on `$PORT` (8080). |
| `fly.toml` | App config: region, VM size, swap, always-on, `/health` check, blue-green deploys, non-secret env vars. |
| `.github/workflows/deploy-fly.yml` | On a push to `main` that touches `app/`, `topics/`, `wsgi.py`, `requirements.txt`, `Dockerfile` or `fly.toml`: runs the tests, then `flyctl deploy --remote-only`. Skips itself until the `FLY_API_TOKEN` secret exists. Can also be run by hand from the Actions tab. |
| `/health` | Returns `{"status": "ok"}`. Does not touch the database, so Fly's checks every 15 s don't keep Neon awake. |
| `/version` | Returns the git commit and build time baked into the image, plus the Fly machine and region. |

Settings in `fly.toml` `[env]` (not secrets): `PORT=8080`, `PROXY_HOPS=1` (trust Fly's proxy for `X-Forwarded-*`, so the app sees https), `SESSION_COOKIE_SECURE=1`.

Secrets (set with `fly secrets`, never committed):

| Name | Value |
| --- | --- |
| `SECRET_KEY` | Signs login sessions. Copy Render's value to keep everyone logged in, or generate a new one (`python3 -c "import secrets; print(secrets.token_hex(32))"`) and everyone signs in once more. |
| `DATABASE_URL` | Neon's **pooled** connection string (host contains `-pooler`). The app turns off prepared statements for PgBouncer. |
| `DATABASE_URL_UNPOOLED` | Optional. Neon's direct (non `-pooler`) string, used only to create tables at startup. |

`PYTHON_VERSION` from Render is not needed: the Dockerfile pins Python 3.12.

## 1. Create the app

```bash
fly apps create grind
```

If the name is taken, pick another (for example `grind-exams`) and change `app = "grind"` in `fly.toml` to match.

## 2. Copy the secrets from Render

In the Render dashboard, open the service's Environment tab and copy the values into a local file, one `NAME=value` per line:

```
SECRET_KEY=...
DATABASE_URL=...
DATABASE_URL_UNPOOLED=...
```

Check that `DATABASE_URL`'s host contains `-pooler`. Then:

```bash
fly secrets import --stage -a grind < fly-secrets.env
rm fly-secrets.env
fly secrets list -a grind   # shows names and digests only
```

`--stage` stores them without restarting anything; the first deploy picks them up.

## 3. Deploy token for GitHub Actions

```bash
fly tokens create deploy -a grind -x 999999h
```

Save the output (the whole `FlyV1 ...` string) as the repository secret `FLY_API_TOKEN` in GitHub: Settings → Secrets and variables → Actions → New repository secret. From then on, pushes to `main` deploy automatically.

## 4. First deploy and checks

Deploy from your machine (or run the workflow from the Actions tab):

```bash
fly deploy --remote-only --ha=false --build-arg GIT_COMMIT=$(git rev-parse HEAD)
fly status        # one machine, checks passing
```

`--ha=false` keeps it to one machine (Fly creates two by default on a first deploy). If you ever see two, run `fly scale count 1`.

Then check:

- `https://grind.fly.dev/health` → `{"status": "ok"}`
- `https://grind.fly.dev/version` → the commit you deployed
- `https://grind.fly.dev/login`, sign in, open a topic, its lesson, a practice exercise (Run works), the quiz, and My results. Your existing data should all be there, since it is the same Neon database.

## 5. Custom domain (Cloudflare)

Only if Grind has its own domain. For `example.com` and `www.example.com`:

```bash
fly certs add example.com
fly certs add www.example.com
```

Each prints an `_acme-challenge` CNAME. In Cloudflare DNS:

1. Add both `_acme-challenge` CNAMEs as **DNS only** (grey cloud). Wait until `fly certs show example.com` says the certificate is issued.
2. Point `example.com` and `www` at `grind.fly.dev` (CNAME) as **Proxied** (orange cloud).
3. SSL/TLS mode: **Full (strict)**.

Rollback: point the records back at Render (`grind-ydua.onrender.com`) while the Render service still exists.

## 6. Check everything that talks to the app

- Sign-in is username and password, so no OAuth redirect URLs need changing.
- There are no scheduled jobs today. If one is added later (for example a GitHub Action that calls the site), point it at the Fly URL or the custom domain.
- Update any bookmarks or links to `grind-ydua.onrender.com`.

## 7. Retire Render

After a quiet week on Fly, delete the Render service in its dashboard and remove `render.yaml` in a PR.

## Running it

- Logs: `fly logs -a grind`. Watch for out-of-memory restarts (`Out of memory: Killed process`). If they happen: `fly scale memory 1024` (or `2048`).
- Deploys are blue-green: Fly starts the new machine, waits for `/health`, then switches traffic and stops the old one. A failing build or check leaves the old version serving.
- What is live: `curl https://grind.fly.dev/version`.
- Roll back to the previous release: `fly releases -a grind`, then `fly deploy --image <image of the earlier release>`.
- Billing: set a spending alert in the Fly dashboard (Billing). Expected cost is about $3 to $5 a month at 512 MB.
- Cloudflare: turn on **Block AI bots**. Leave **Bot Fight Mode** off, because it blocks GitHub Actions and other automated callers.
- Neon: the database still autosuspends when idle, because `/health` never touches it. The first request after a quiet spell can take about a second while Neon wakes.
