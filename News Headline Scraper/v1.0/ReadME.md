# News Headlines Scraper

A Python web scraper that extracts top news headlines from BBC and Reuters homepages and saves them to CSV format.

## Why I Built This

This was my **first web scraping project** designed to learn the fundamentals of web scraping. I was given a specific objective to scrape news headlines from major news websites and store the data systematically.

## Original Objective
- Scrape top 20 headlines from BBC News and Reuters homepages
- Extract: headline text, publication time, article URL  
- Store data in CSV format with timestamps
- Implement basic error handling for missing elements
- Learn HTML parsing, CSV operations, and request handling

## What I Learned

Through this project, I gained hands-on experience with:

### Web Scraping Fundamentals
- **Request types** and HTTP methods
- **Sessions** for maintaining connection state
- **Headers** and user agents to avoid blocking
- **BeautifulSoup** for HTML parsing

### Data Extraction Techniques
- Parsing HTML elements vs JSON data in `<script>` tags
- Handling different website structures systematically
- **Error handling** for missing or changed elements
- **urllib.parse** for URL joining and manipulation

### Data Processing & Storage
- **CSV operations**: `writeheader()`, `writerows()`, `writerow()`
- **Datetime handling**: `fromtimestamp()`, `fromisoformat()`, `astimezone()`, `strftime()`
- **Deduplication** using sets to avoid duplicate headlines
- **Limiting results** to specified counts

## Features
- Extracts headlines from BBC (JSON-based) and Reuters (HTML-based)
- Handles different data structures between sites
- Removes duplicate articles automatically
- Configurable limits (currently set to 10 per site)
- Appends new data to existing CSV files
- Basic error handling for missing elements

## Output
Creates `NewsHeadlines.csv` with columns:
- **Headline**: Article title
- **URL**: Full article URL
- **Publication Date**: Formatted timestamp

## Setup & Usage

```bash
# Install dependencies
pip install requests beautifulsoup4
# Run the scraper
python news_scraper.py
```

## ⚠️ Important Warning

**DO NOT USE THIS CODE AS-IS** without modifications. This script worked at the time of development, but:

- Websites frequently change their HTML/JSON structure
- Selectors and data paths may no longer be valid
- You may need to update parsing logic for current site layouts
- Consider implementing more robust error handling for production use

## Future Updates

This project will be updated in the future as I learn more advanced scraping techniques:
- Better error handling and retry mechanisms  
- Support for more news sources
- Data cleaning and analysis features
- Rotating user agents and proxy support
- Database storage options

## Current Status

This represents my knowledge level at the time of creation. It's a learning project that demonstrates basic web scraping concepts and will have more updation as my skills develop.

---
*Built as a learning exercise • Last updated: 24 AUG 2025*