"""fetch -> filter -> render -> send.   Usage: python -m digest.main [--dry-run]"""
import sys
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

import yaml
from dotenv import load_dotenv

from .mailer import send
from .sources import FETCHERS, Item


def collect(cfg: dict) -> dict[str, list[Item]]:
    now = datetime.now(timezone.utc)
    n = cfg.get("max_items_per_source", 10)
    out = {}
    for section, sources in cfg["sections"].items():
        items = []
        for src in sources:
            try:
                fetched = FETCHERS[src["type"]](src)
            except Exception as e:  # one broken source shouldn't kill the email
                print(f"[warn] {src.get('name')}: {e}", file=sys.stderr)
                continue
            hours = src.get("lookback_hours", cfg.get("lookback_hours", 24))
            cutoff = now - timedelta(hours=hours)
            fresh = [i for i in fetched if not i.published or i.published >= cutoff]
            items += fresh[:n]
        if items:
            out[section] = items
    return out


# TODO: optional LLM step here — summarize/rank items per section before rendering.


def render(digest: dict[str, list[Item]]) -> str:
    parts = ["<div style='font-family:sans-serif;max-width:680px'>"]
    for section, items in digest.items():
        parts.append(f"<h2>{escape(section)}</h2><ul>")
        for i in items:
            parts.append(f"<li><a href='{escape(i.url)}'>{escape(i.title)}</a> "
                         f"<small style='color:#888'>— {escape(i.source)}</small></li>")
        parts.append("</ul>")
    return "".join(parts) + "</div>"


def main() -> None:
    load_dotenv()
    cfg = yaml.safe_load(Path("sources.yaml").read_text())
    html = render(collect(cfg))
    subject = f"Daily Update — {datetime.now():%a %b %d}"
    if "--dry-run" in sys.argv:
        Path("digest.html").write_text(html)
        print("wrote digest.html")
    else:
        send(subject, html)
        print("sent")


if __name__ == "__main__":
    main()
