"""Fetchers. Each takes a source dict from sources.yaml and returns a list of Items.
To add a new source type: write a function and register it in FETCHERS."""
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from time import mktime

import feedparser
import requests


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


def hf_papers(src: dict) -> list[Item]:
    data = requests.get("https://huggingface.co/api/daily_papers", timeout=20).json()
    return [Item(
        title=p["title"],
        url=f"https://huggingface.co/papers/{p['paper']['id']}",
        source=src["name"],
        published=datetime.fromisoformat(p["publishedAt"].replace("Z", "+00:00")),
        summary=p.get("summary", ""),
    ) for p in data]


def x(src: dict) -> list[Item]:
    # X has no free API. Easiest path: a self-hosted RSSHub (https://docs.rsshub.app)
    # which exposes /twitter/user/<handle> as RSS. Alternatives: rss.app, nitter, or X API.
    base = os.getenv("RSSHUB_URL")
    if not base:
        return []
    items = []
    for h in src["handles"]:
        items += rss({"name": f"@{h}", "url": f"{base.rstrip('/')}/twitter/user/{h}"})
    return items


def alphaxiv(src: dict) -> list[Item]:
    # TODO: alphaxiv.org has no public RSS yet. Options: scrape trending page,
    # or reverse its JSON API (check the network tab on alphaxiv.org).
    return []


FETCHERS = {"rss": rss, "hf_papers": hf_papers, "x": x, "alphaxiv": alphaxiv}
