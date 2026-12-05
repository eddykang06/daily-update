from datetime import datetime, timezone
from time import mktime

import feedparser

from . import Item, register


@register("rss")
def fetch(src: dict) -> list[Item]:
    """Any RSS/Atom feed. Config: { type: rss, name, url }"""
    feed = feedparser.parse(src["url"], agent="daily-update/0.1")
    items = []
    for e in feed.entries:
        t = e.get("published_parsed") or e.get("updated_parsed")
        items.append(Item(
            title=e.get("title", "").strip(),
            url=e.get("link", ""),
            source=src["name"],
            published=datetime.fromtimestamp(mktime(t), timezone.utc) if t else None,
            summary=e.get("summary", ""),
        ))
    return items
