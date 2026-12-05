"""Fetchers. Each takes a source dict from sources.yaml and returns a list of Items.
To add a source type: write a function and register it in FETCHERS."""
from dataclasses import dataclass
from datetime import datetime, timezone
from time import mktime

import feedparser


@dataclass
class Item:
    title: str
    url: str
    source: str
    published: datetime | None = None
    summary: str = ""


def rss(src: dict) -> list[Item]:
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


FETCHERS = {"rss": rss}
