"""Template for a new source type (API, scraper, ...).
Copy to <name>.py (no leading underscore) and implement fetch().
Files starting with "_" are not loaded.

Config in sources.yaml:  { type: <name>, name: ..., <any other keys you need> }
Secrets (API keys, tokens): read from os.environ, add them to .env.example
and to the env block in .github/workflows/daily.yml.
"""
from . import Item, register


@register("example")
def fetch(src: dict) -> list[Item]:
    raise NotImplementedError
