import json, time
from datetime import datetime, timedelta, timezone
import requests

URL = "https://hn.algolia.com/api/v1/search"
QUERIES = ["LLM", "Copilot", "ChatGPT", "AI coding assistant", "Cursor", "local LLM"]

end = datetime.now(timezone.utc)
start = end - timedelta(days=365)
step = timedelta(days=15)

seen = set()
total = 0
t0 = start
with open("data/raw_hn.jsonl", "w") as f:
    while t0 < end:
        t1 = min(t0 + step, end)
        for q in QUERIES:
            page, got = 0, 0
            while True:
                try:
                    r = requests.get(URL, params={
                        "query": q, "tags": "comment", "hitsPerPage": 100, "page": page,
                        "numericFilters": f"created_at_i>={int(t0.timestamp())},created_at_i<{int(t1.timestamp())}",
                    }, timeout=30)
                    r.raise_for_status()
                except requests.RequestException as e:
                    print("  request failed, retrying in 5s:", e)
                    time.sleep(5)
                    continue
                data = r.json()
                for h in data["hits"]:
                    if h["objectID"] in seen:
                        continue
                    seen.add(h["objectID"])
                    f.write(json.dumps({
                        "type": "comment", "id": h["objectID"], "source": "hackernews",
                        "query": q, "story_title": h.get("story_title"),
                        "text": h["comment_text"], "created_utc": h["created_at_i"],
                    }) + "\n")
                    got += 1
                    total += 1
                page += 1
                if page >= data["nbPages"]:
                    break
                time.sleep(0.3)
            f.flush()
            print(f"{t0:%Y-%m-%d} → {t1:%Y-%m-%d} | {q!r}: +{got} (total {total})", flush=True)
        t0 = t1
print("Done:", total, "comments")