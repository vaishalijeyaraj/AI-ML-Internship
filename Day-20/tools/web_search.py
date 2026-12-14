import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

URL = "https://api.tavily.com/search"


def _post_json(body, key):
    request = Request(URL, data=json.dumps(body).encode(), headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {key}",
    })
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def web_search(query, time_range=None):
    if not isinstance(query, str) or not query.strip() or len(query) > 300:
        return {"ok": False, "error": "A search query of up to 300 characters is required"}
    key = os.getenv("TAVILY_API_KEY")
    if not key:
        return {"ok": False, "error": "TAVILY_API_KEY is missing from .env"}
    body = {"query": query, "max_results": 3, "search_depth": "basic", "exclude_domains": ["youtube.com"]}
    if time_range:
        if time_range not in ("day", "week", "month", "year"):
            return {"ok": False, "error": "time_range must be day, week, month or year"}
        body.update({"topic": "news", "time_range": time_range})
    try:
        data = _post_json(body, key)
        results = [
            {"title": item["title"], "url": item["url"],
             "snippet": (item.get("content") or "")[:500],
             "published": item.get("published_date", "unknown")}
            for item in data["results"][:3]
        ]
    except HTTPError as error:  # must come before OSError
        return {"ok": False, "error": f"Search service returned HTTP {error.code}"}
    except OSError:
        return {"ok": False, "error": "Search service could not be reached"}
    except (KeyError, TypeError, ValueError):
        return {"ok": False, "error": "Search service sent an unexpected reply"}
    if not results:
        return {"ok": False, "error": "No results found"}
    return {"ok": True, "result": results}
