import feedparser

IMPORTANT_FEEDS = [
    "https://www.ecb.europa.eu/press/pressconf/pressconf.rss",
    "https://www.federalreserve.gov/feeds/press_all.xml",
    "https://www.imf.org/external/np/exr/what/rss.aspx"
]

KEYWORDS = ["inflation", "interest rate", "policy", "growth", "macro"]

def score_item(title, summary):
    text = f"{title} {summary}".lower()
    score = sum(1 for kw in KEYWORDS if kw in text) * 20
    return min(score, 100)

def fetch_news():
    results = []
    for feed_url in IMPORTANT_FEEDS:
        feed = feedparser.parse(feed_url)
        for entry in feed.entries[:5]:
            score = score_item(entry.title, entry.get("summary", ""))
            if score > 0:
                results.append({
                    "title": entry.title,
                    "link": entry.link,
                    "score": score
                })
    return results
