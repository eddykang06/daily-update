"""Source plug-ins. Each module in this package registers one or more source types.

A fetcher takes its config dict from sources.yaml and returns list[Item].
To add a type: copy _template.py to <name>.py and fill it in. It is picked up automatically.
"""
import importlib
import pkgutil
from dataclasses import dataclass
from datetime import datetime
from typing import Callable


@dataclass
class Item:
    title: str
    url: str
    source: str
    published: datetime | None = None
    summary: str = ""


FETCHERS: dict[str, Callable[[dict], list[Item]]] = {}


def register(type_name: str):
    def deco(fn):
        FETCHERS[type_name] = fn
        return fn
    return deco


# Auto-import every module in this package so their @register calls run.
for _m in pkgutil.iter_modules(__path__):
    if not _m.name.startswith("_"):
        importlib.import_module(f"{__name__}.{_m.name}")
