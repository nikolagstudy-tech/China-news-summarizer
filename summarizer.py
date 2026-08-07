import os
import sys
import argparse
import textwrap
import feedparser
from openai import OpenAI
from datetime import datetime

DEFAULT_FEEDS = {
    "bbc":      "http://feeds.bbci.co.uk/news/world/asia/china/rss.xml",
    "reuters":  "https://feeds.reuters.com/reuters/CNtopNews",
    "guardian": "https://www.theguardian.com/world/china/rss",
    "voa":      "https://feeds.voanews.com/rss/china-news",
}
DEFAULT_SOURCE = "bbc"
DEFAULT_COUNT  = 5


def fetch_articles(feed_url: str, count: int) -> list[dict]:
    print(f"\n📡  Fetching feed: {feed_url}")
    feed = feedparser.parse(feed_url)

    if not feed.entries:
        print("⚠️  No entries found. Check the feed URL or your network connection.")
        sys.exit(1)

    articles = []
    for entry in feed.entries[:count]:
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


def summarize(client: OpenAI, article: dict) -> str:
    prompt = (
        f"Title: {article['title']}\n\n"
        f"Content: {article['body']}\n\n"
        "Please write a clear, neutral 3-sentence summary of this news article in English. "
        "Focus on the key facts: what happened, who is involved, and why it matters."
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=256,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip()


def print_article(index: int, article: dict, summary: str) -> None:
    width = 72
    sep   = "─" * width
    print(sep)
    print(f"  [{index}] {article['title']}")
    print(f"      📅 {article['published']}")
    print(f"      🔗 {article['link']}")
    print()
    for line in textwrap.wrap(summary, width - 4):
        print(f"    {line}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch and summarize China news using OpenAI.")
    parser.add_argument("--feed", default=DEFAULT_SOURCE)
    parser.add_argument("--count", type=int, default=DEFAULT_COUNT)
    args = parser.parse_args()

    feed_url = DEFAULT_FEEDS.get(args.feed, args.feed)

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("❌  OPENAI_API_KEY environment variable not set.")
        sys.exit(1)

    client = OpenAI(api_key=api_key)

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
    