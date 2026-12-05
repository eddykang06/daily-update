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

- Anything with an RSS/Atom feed: add an entry with `type: rss` to `sources.yaml`.
- Anything else: add a function to `digest/sources.py` that returns `list[Item]`, register it in `FETCHERS`, and reference it by `type` in `sources.yaml`.
