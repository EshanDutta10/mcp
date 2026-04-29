import feedparser

feed = feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
print(f"Total entries: {len(feed.entries)}")
for entry in feed.entries[:10]:
    print(f"Title: {entry.title}")
    # print(f"Summary: {entry.summary[:100]}...")
    if "mcp" in entry.title.lower() or "mcp" in entry.summary.lower():
        print("   -> MATCH FOUND")
