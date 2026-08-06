

# AI Short Drama Public Opinion Monitoring and Analysis System

🎯 A public opinion monitoring and analysis system focused on the AI short drama field - Multi-platform hotspot aggregation + Intelligent analysis tool

## Features

- 📱 **Multi-platform Monitoring**: Supports mainstream platforms like Douyin, Bilibili, Weibo, Xiaohongshu, Zhihu, etc.
- 🤖 **AI Short Drama Keywords**: Built-in keyword library related to AI short dramas for intelligent content filtering
- 📊 **Intelligent Ranking**: Weighted algorithm based on rank, frequency, and popularity
- 🔔 **Multi-channel Notifications**: Supports notifications via WeCom (Enterprise WeChat), Feishu (Lark), DingTalk, Telegram, and Email
- 📈 **Data Analysis**: Generates HTML reports to visually display public opinion trends
- ⚙️ **Flexible Configuration**: Supports keyword configuration, notification time windows, operation modes, etc.

## Project Structure

```
trend_radar/
├── config/                 # Configuration directory
│   ├── config.yaml        # Main configuration file
│   └── ai_drama_keywords.txt  # AI short drama keyword library
├── crawlers/              # Crawler modules
│   ├── __init__.py
│   ├── base.py           # Base crawler class
│   ├── douyin.py         # Douyin crawler
│   ├── bilibili.py       # Bilibili crawler
│   ├── weibo.py          # Weibo crawler
│   └── xiaohongshu.py    # Xiaohongshu crawler
├── analyzers/            # Analysis modules
│   ├── __init__.py
│   ├── keyword_filter.py # Keyword filtering
│   └── ranker.py         # Ranking algorithm
├── notifiers/            # Notification modules
│   ├── __init__.py
│   ├── wechat.py         # WeCom
│   ├── feishu.py         # Feishu
│   ├── dingtalk.py       # DingTalk
│   ├── telegram.py       # Telegram
│   └── email.py          # Email
├── reports/              # Report generation
│   ├── __init__.py
│   └── html_generator.py # HTML report generator
├── output/               # Output directory
├── main.py              # Main program entry
└── requirements.txt     # Dependencies
```

## Quick Start

### 1. Install Dependencies

```bash
# Using pip
pip install -r requirements.txt

# Or using conda
conda install --file requirements.txt
```

### 2. Configure Parameters

#### 2.1 Copy Configuration File

```bash
cp config/config.yaml.example config/config.yaml
```

#### 2.2 Edit Configuration File

Edit `config/config.yaml` to configure the following:

- **Notification Channels**: Configure at least one notification channel (WeCom/Feishu/DingTalk/Telegram/Email)
- **Operation Mode**: Choose `daily` (daily summary), `current` (current leaderboard), or `incremental` (incremental monitoring)
- **Notification Time Window**: Set the allowed time range for notifications
- **Analysis Parameters**: Adjust weight configuration, popularity thresholds, etc.

#### 2.3 Configure Keywords

Edit `config/ai_drama_keywords.txt` to configure keywords related to AI short dramas. Common keywords are built-in and can be adjusted as needed.

### 3. Run the Program

```bash
# Single run (for testing)
python main.py --once

# Scheduled run (for production)
python main.py
```

## Configuration Guide

### Keyword Configuration

Configure keywords in `config/ai_drama_keywords.txt`. Three types are supported:

- **Standard Keywords**: Direct match, containing any one is sufficient
- **Mandatory Keywords** (+ prefix): Must be included, all mandatory keywords must match
- **Filter Keywords** (! prefix): Exclude content containing this word

Example:
```
AI短剧          # Standard keyword
微短剧+         # Mandatory keyword
数字人短剧      # Standard keyword
!广告           # Filter keyword (exclude advertising content)
!营销号         # Filter keyword
```

### Operation Modes

- **daily (Daily Summary)**: Runs at specified times daily (default 8:00, 12:00, 18:00), pushes all matching content
- **current (Current Leaderboard)**: Runs once every hour, pushes the latest leaderboard
- **incremental (Incremental Monitoring)**: Runs every 30 minutes, pushes only newly added content

### Notification Channel Configuration

#### WeCom (Enterprise WeChat)

1. Add a "Group Robot" to your WeCom group chat
2. Obtain the Webhook URL
3. Enter `webhook_url` in the configuration file

#### Feishu (Lark)

1. Add a "Custom Bot" to your Feishu group chat
2. Obtain the Webhook URL
3. Enter `webhook_url` in the configuration file

#### DingTalk

1. Add a "Custom Robot" to your DingTalk group chat
2. Obtain the Webhook URL and Secret
3. Enter `webhook_url` and `secret` in the configuration file

#### Telegram

1. Create a bot by chatting with @BotFather
2. Obtain the Bot Token
3. Obtain the Chat ID (by chatting with @userinfobot)
4. Enter `bot_token` and `chat_id` in the configuration file

#### Email

1. Configure SMTP server information
2. Enter the sender email and password (QQ Mail requires an authorization code)
3. Enter the recipient email list

## Core Features

### 1. Multi-platform Data Collection

- **Douyin**: Scrapes trending leaderboards and search content
- **Bilibili**: Scrapes popular videos and search results
- **Weibo**: Scrapes trending search leaderboards
- **Xiaohongshu**: Scrapes popular content (requires login handling)

### 2. Intelligent Filtering

- Content filtering based on the keyword library
- Supports complex rules such as mandatory keywords and filter keywords
- Automatically calculates keyword match scores

### 3. Weighted Ranking

Ranks content based on the following factors:
- **Rank Weight (60%)**: Higher platform ranking yields a higher score
- **Frequency Weight (30%)**: More matched keywords yield a higher score
- **Popularity Weight (10%)**: Higher popularity value yields a higher score

### 4. Report Generation

- Generates clean HTML reports
- Includes statistics, content lists, keyword tags, etc.
- Saves raw data in JSON format simultaneously

### 5. Multi-channel Notifications

- Supports configuring multiple notification channels simultaneously
- Automatically formats message content
- Supports time window control to avoid late-night interruptions

## Output Description

After execution, the following files will be generated in the `output/` directory:

- `ai_drama_report_YYYYMMDD_HHMMSS.html`: HTML format report
- `ai_drama_data_YYYYMMDD_HHMMSS.json`: JSON format data
- `history.json`: Historical data (used for incremental mode)

## Notes

1. **Anti-Scraping Mechanisms**: Some platforms implement anti-scraping measures, which may require:
   - Using proxy IPs
   - Increasing request intervals
   - Using tools like Selenium

2. **API Limitations**: APIs from certain platforms may require:
   - Login authentication
   - API keys
   - Handling CAPTCHAs

3. **Data Accuracy**: Scraped data is for reference only. It is recommended to verify it against official data sources.

4. **Compliance**: Please comply with the terms of service of each platform and use the scraping features responsibly.

## Development Guide

### Adding a New Platform Crawler

1. Create a new crawler class in the `crawlers/` directory
2. Inherit the `BaseCrawler` base class
3. Implement the `crawl_trending()` method
4. Register the new crawler in `main.py`

### Customizing the Ranking Algorithm

Modify the weight configuration and calculation methods in `analyzers/ranker.py`.

### Extending Notification Channels

1. Create a new notifier class in the `notifiers/` directory
2. Implement the `send()` method
3. Register the new notifier in `main.py`

## FAQ

**Q: The crawler cannot fetch data?**

A: Check your network connection and request interval settings. Some platforms may require login or handling of anti-scraping mechanisms.

**Q: Notification push failed?**

A: Verify the configuration is correct, especially parameters like Webhook URL and Token.

**Q: How to adjust filtering rules?**

A: Modify the `config/ai_drama_keywords.txt` file to add or remove keywords.

**Q: How to modify notification times?**

A: Modify the `push_time_window` configuration in `config/config.yaml`.

## License

GPL-3.0 License

## Reference Project

This project draws inspiration from the design concepts of [TrendRadar](https://github.com/sansan0/TrendRadar) and has been optimized and customized specifically for the AI short drama field.
