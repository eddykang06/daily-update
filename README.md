# daily-update

A minimal pipeline that emails a daily digest from configurable sources.

```
sources.yaml ──> fetch (digest/sources.py) ──> filter by recency ──> render HTML ──> email (digest/mailer.py)
```

Runs daily via GitHub Actions (`.github/workflows/daily.yml`).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # fill in SMTP creds (Gmail: use an App Password)
python -m digest.main --dry-run   # writes digest.html, no email
python -m digest.main             # sends the email
```

For the scheduled run, add the `.env` values as repo secrets (Settings → Secrets → Actions).

## Adding sources

Sources are grouped into sections in `sources.yaml`. Each entry has a `type`, a `name`, and whatever keys that type needs.

- **Has an RSS/Atom feed?** Add a `type: rss` entry. No code needed.
- **Anything else (APIs, scrapers, social accounts):** copy `digest/sources/_template.py` to `digest/sources/<name>.py`, implement `fetch()` to return `list[Item]`, and use `type: <name>` in `sources.yaml`. New modules are loaded automatically.
- **Needs credentials?** Read them from env vars, add them to `.env.example`, and pass them in the workflow's `env:` block.

A source that fails is logged and skipped, so one broken source won't stop the email.
