"""
China News Summarizer
---------------------
Fetches the latest China-related news from an RSS feed and summarizes
each article using the Anthropic Claude API.

Usage:
    python summarizer.py [--feed FEED_URL] [--count N]

Requirements:
    pip install feedparser anthropic
    export ANTHROPIC_API_KEY=your_key_here
"""

import os
import sys
import argparse
import textwrap
import feedparser
import anthropic
from datetime import datetime

# ── Default RSS feeds (swap freely) ──────────────────────────────────────────
DEFAULT_FEEDS = {
    "bbc":      "http://feeds.bbci.co.uk/news/world/asia/china/rss.xml",
    "reuters":  "https://feeds.reuters.com/reuters/CNtopNews",
    "guardian": "https://www.theguardian.com/world/china/rss",
    "voa":      "https://feeds.voanews.com/rss/china-news",
}
DEFAULT_SOURCE = "bbc"
DEFAULT_COUNT  = 5


# ── Helpers ───────────────────────────────────────────────────────────────────

def fetch_articles(feed_url: str, count: int) -> list[dict]:
    """Parse RSS feed and return the latest `count` articles."""
    print(f"\n📡  Fetching feed: {feed_url}")
    feed = feedparser.parse(feed_url)

    if not feed.entries:
        print("⚠️  No entries found. Check the feed URL or your network connection.")
        sys.exit(1)

    articles = []
    for entry in feed.entries[:count]:
        # Some feeds put the body in 'summary', others in 'content'
        body = entry.get("summary", "")
        if not body and hasattr(entry, "content"):
            body = entry.content[0].get("value", "")

        articles.append({
            "title":     entry.get("title", "No title"),
            "link":      entry.get("link", ""),
            "published": entry.get("published", "Unknown date"),
            "body":      body,
        })

    print(f"✅  Found {len(feed.entries)} articles — processing the first {len(articles)}.\n")
    return articles


def summarize(client: anthropic.Anthropic, article: dict) -> str:
    """Send article to Claude and return a 3-sentence English summary."""
    prompt = (
        f"Title: {article['title']}\n\n"
        f"Content: {article['body']}\n\n"
        "Please write a clear, neutral 3-sentence summary of this news article in English. "
        "Focus on the key facts: what happened, who is involved, and why it matters."
    )

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=256,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text.strip()


def print_article(index: int, article: dict, summary: str) -> None:
    """Pretty-print a single article with its summary."""
    width = 72
    sep   = "─" * width

    print(sep)
    print(f"  [{index}] {article['title']}")
    print(f"      📅 {article['published']}")
    print(f"      🔗 {article['link']}")
    print()
    # Wrap long summary lines
    for line in textwrap.wrap(summary, width - 4):
        print(f"    {line}")
    print()


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fetch and summarize China news using Claude."
    )
    parser.add_argument(
        "--feed",
        default=DEFAULT_SOURCE,
        help=f"Feed name ({', '.join(DEFAULT_FEEDS)}) or a direct URL. Default: {DEFAULT_SOURCE}",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=DEFAULT_COUNT,
        help=f"Number of articles to summarize (default: {DEFAULT_COUNT})",
    )
    args = parser.parse_args()

    # Resolve feed name → URL
    feed_url = DEFAULT_FEEDS.get(args.feed, args.feed)

    # Check API key
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌  ANTHROPIC_API_KEY environment variable not set.")
        print("    Export it with:  export ANTHROPIC_API_KEY=sk-ant-...")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    # Header
    print("\n" + "═" * 72)
    print("  🇨🇳  CHINA NEWS SUMMARIZER")
    print(f"  {datetime.now().strftime('%A, %d %B %Y — %H:%M')}")
    print("═" * 72)

    articles = fetch_articles(feed_url, args.count)

    for i, article in enumerate(articles, start=1):
        print(f"  Summarizing article {i}/{len(articles)}: {article['title'][:50]}...")
        summary = summarize(client, article)
        print_article(i, article, summary)

    print("═" * 72)
    print(f"  ✅  Done — {len(articles)} articles summarized.")
    print("═" * 72 + "\n")


if __name__ == "__main__":
    main()
