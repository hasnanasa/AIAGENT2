# hackernews_watcher.py
import requests
from datetime import datetime
import time

def get_top_stories(limit=5):
    url_top = "https://hacker-news.firebaseio.com/v0/topstories.json"
    ids = requests.get(url_top).json()[:limit]
    articles = []
    for id_ in ids:
        item = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{id_}.json").json()
        articles.append({
            "titre": item.get("title", "Sans titre"),
            "score": item.get("score", 0),
            "url": item.get("url", ""),
            "time": datetime.fromtimestamp(item.get("time", 0))
        })
    return articles

if __name__ == "__main__":
    print("📰 Top 5 Hacker News :")
    for art in get_top_stories():
        print(f"\n🔹 {art['titre']} (score: {art['score']})")
        print(f"   {art['url']}")
        print(f"   publié le {art['time'].strftime('%Y-%m-%d %H:%M')}")
