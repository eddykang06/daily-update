# daily-update

A tiny pipeline that emails me a daily digest: AI news, diffusion research, X accounts, Harvard news, etc.

```
sources.yaml ──> fetch (digest/sources.py) ──> filter last 24h ──> render HTML ──> email (digest/mailer.py)
```

Runs daily via GitHub Actions (`.github/workflows/daily.yml`).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # fill in SMTP creds (Gmail: use an App Password)
python -m digest.main --dry-run   # writes digest.html, no email
python -m digest.main             # sends the email
```

For the scheduled run, add the `.env` values as repo secrets (Settings → Secrets → Actions).

## Adding sources

Edit `sources.yaml`. Any site with an RSS/Atom feed just works with `type: rss`.
For anything else, add a function to `digest/sources.py` that returns `list[Item]` and register it in `FETCHERS`.

| Source | Status |
|---|---|
| RSS/Atom (news sites, Crimson, Gazette, HN, arXiv API) | ✅ |
| Hugging Face Daily Papers | ✅ |
| X accounts | via [RSSHub](https://docs.rsshub.app) (`RSSHUB_URL`) |
| alphaXiv | TODO stub |

## Ideas / next steps

- LLM pass to summarize + rank items (hook marked `TODO` in `digest/main.py`)
- Dedup across days (store seen URLs in a small JSON committed by the Action)
- Keyword filters per source

Inspired by [RSSHub](https://github.com/DIYgod/RSSHub), [ArxivDigest](https://github.com/AutoLLM/ArxivDigest), and the many rss-to-email scripts out there.
