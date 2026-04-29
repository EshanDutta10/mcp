from fastmcp import FastMCP
import feedparser

# create mcp instance
mcp = FastMCP(name="FreeCodeCamp Feed Searcher")


@mcp.tool()
def fcc_news_search(query: str, max_results: int = 5):
    """
    Search for the latest Freecodecamp News articles by title/description
    Args:
        query (str): keywords to search for
        max_results (int): maximum number of articles to return
    Returns:
        str: JSON string containing the search results
    """
    feed = feedparser.parse("https://www.freecodecamp.org/news/rss")
    results = []
    query_lower = query.lower()

    for entry in feed.entries:
        # get title
        title = entry.get("title", "")
        description = entry.get("description", "")

        if query_lower in title.lower() or query_lower in description.lower():
            results.append(
                {
                    "title": title,
                    "description": description,
                    "url": entry.get("link", ""),
                }
            )

            if len(results) == max_results:
                break

    return results or [{"message": "No news articles found"}]


@mcp.tool()
def fcc_youtube_search(query: str, max_results: int = 5):
    """
    Search for the latest Freecodecamp Youtube videos by title/description
    Args:
        query (str): keywords to search for
        max_results (int): maximum number of videos to return
    Returns:
        str: JSON string containing the search results
    """
    feed = feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
    results = []
    query_lower = query.lower()

    for entry in feed.entries:
        title = entry.get("title", "")
        description = entry.get("summary", "") # YouTube feed uses summary for description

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
    mcp.run()  # stdio
