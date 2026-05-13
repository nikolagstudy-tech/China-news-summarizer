# 🇨🇳 China News Summarizer

A Python command-line tool that fetches the latest China-related news from RSS feeds and uses the **Anthropic Claude API** to produce clean, neutral English summaries — one per article.

---

## Features

- Pulls live articles from configurable RSS feeds (BBC, Reuters, The Guardian, VOA)
- Summarizes each article in 3 sentences using Claude (`claude-opus-4-5`)
- Clean terminal output with title, date, source link, and summary
- CLI flags for choosing the feed source and number of articles

---

## Requirements

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/china-news-summarizer.git
cd china-news-summarizer
pip install -r requirements.txt
```

Set your API key:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

---

## Usage

```bash
# Default: BBC feed, 5 articles
python summarizer.py

# Reuters feed, 8 articles
python summarizer.py --feed reuters --count 8

# Custom RSS URL
python summarizer.py --feed https://your-custom-feed.com/rss --count 3
```

### Available built-in feeds

| Name       | Source                  |
|------------|-------------------------|
| `bbc`      | BBC News — China        |
| `reuters`  | Reuters — China Top News|
| `guardian` | The Guardian — China    |
| `voa`      | Voice of America — China|

---

## Example Output

```
════════════════════════════════════════════════════════════════════════
  🇨🇳  CHINA NEWS SUMMARIZER
  Wednesday, 14 May 2025 — 09:32
════════════════════════════════════════════════════════════════════════

📡  Fetching feed: http://feeds.bbci.co.uk/news/world/asia/china/rss.xml
✅  Found 20 articles — processing the first 5.

────────────────────────────────────────────────────────────────────────
  [1] China and US agree to 90-day tariff truce
      📅 Wed, 14 May 2025 06:15:00 GMT
      🔗 https://www.bbc.co.uk/news/articles/...

    The United States and China have agreed to a temporary 90-day
    reduction in tariffs following high-level trade talks in Geneva.
    Both sides described the outcome as a significant step toward
    stabilising the bilateral economic relationship. Markets reacted
    positively, with major indices rising in both countries.
```

---

## Project Structure

```
china-news-summarizer/
├── summarizer.py       # Main script
├── requirements.txt    # Python dependencies
└── README.md
```

---

## Skills Demonstrated

- REST/RSS data ingestion with `feedparser`
- LLM API integration (Anthropic Claude)
- CLI argument parsing with `argparse`
- Clean Python project structure

---

## Author

**Nikola** — Sinology student at the University of Hamburg.  
Languages: Chinese, Arabic, Russian, Spanish, Serbian, German, English, and more.  
[GitHub](https://github.com/YOUR_USERNAME)
