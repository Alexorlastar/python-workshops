import json
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

CACHE = Path("cache_veille.json")


def get_news() -> list[dict[str, str]]:
    if CACHE.exists() and time.time() - CACHE.stat().st_mtime < 180:
        return json.loads(CACHE.read_text(encoding="utf-8"))

    html = requests.get("https://news.ycombinator.com/", timeout=10).text
    soup = BeautifulSoup(html, "html.parser")
    articles = [{"titre": a.text, "lien": a["href"]} for a in soup.select("span.titleline > a")]
    CACHE.write_text(json.dumps(articles, indent=2), encoding="utf-8")
    return articles


filtre = sys.argv[1].lower() if len(sys.argv) > 1 else ""
for art in get_news():
    if filtre in art["titre"].lower():
        print(f"- {art['titre']} ({art['lien']})")