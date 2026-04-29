import feedparser

feed = feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
for entry in feed.entries:
    title = entry.title
    summary = entry.get('summary', '')
    if "mcp" in title.lower():
        print(f"Match in Title: {title}")
    elif "mcp" in summary.lower():
        print(f"Match in Summary of: {title}")
        # Find where it is in summary
        idx = summary.lower().find("mcp")
        print(f"Context: {summary[idx-20:idx+20]}")
