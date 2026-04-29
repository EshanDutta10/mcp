import feedparser
import json

def fcc_youtube_search(query: str, max_results: int = 5):
    """
    Search for the latest Freecodecamp Youtube videos by title/description
    """
    feed = feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
    results = []
    query_lower = query.lower()

    for entry in feed.entries:
        title = entry.get("title", "")
        # YouTube feed uses summary or media_description. feedparser might put it in summary.
        description = entry.get("summary", "") 

        if query_lower in title.lower() or query_lower in description.lower():
            results.append(
                {
                    "title": title,
                    "url": entry.get("link", ""),
                }
            )

            if len(results) == max_results:
                break

    return results or [{"message": "No YouTube videos found"}]

if __name__ == "__main__":
    search_query = "mcp"
    print(f"Searching for videos about: {search_query}...")
    videos = fcc_youtube_search(search_query)
    print(json.dumps(videos, indent=2))
