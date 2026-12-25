# Playwright Quotes Scraper

A Python web scraping project built with **Playwright** that extracts quotes, authors, tags, and additional author information from [Quotes to Scrape](https://quotes.toscrape.com/).

This repository contains three scraper versions, demonstrating the progression from basic web scraping to advanced browser automation, data extraction, caching, and code organization using functions.

## Project Structure

```text
Playwright-Quotes-Scraper/
│
├── advanced-scraper/
│   ├── playwright_advancedScraper.py
│   └── quotes.json
│
├── advanced-scraper-functions/
│   ├── playwright_advancedScraperFunc.py
│   └── quotes.json
│
├── basic-scraper/
│   ├── playwright_basicScraper.py
│   └── quotes.json
│
├── README.md
└── .gitignore
```

## Scraper Versions

### 1. Basic Scraper

Extracts quotes and related information from all available pages.

**Features:**
- Scrapes all available pages using pagination.
- Extracts quote text and author names.
- Collects all associated tags.
- Extracts author profile links.
- Saves collected data into a JSON file.

### 2. Advanced Scraper

Extends the basic scraper by visiting individual author profile pages and extracting additional information.

**Features:**
- All features from the Basic Scraper.
- Navigates to individual author profile pages.
- Extracts author names.
- Collects birth dates and birth locations.
- Extracts author biographies.
- Connects author details with their corresponding quotes.
- Uses caching to avoid repeatedly visiting the same author profiles.

### 3. Advanced Scraper with Functions

An improved version of the Advanced Scraper, focusing on code organization and reusability.

**Features:**
- All features from the Advanced Scraper.
- Organizes scraping logic into separate functions.
- Uses `get_quote_info()` to extract quote information.
- Uses `get_author_details()` to collect author profile information.
- Separates individual tasks into reusable functions.
- Maintains author data caching to avoid unnecessary page visits.
- Produces the same structured JSON output as the previous Advanced Scraper.

## Technologies Used

- **Python** – Main programming language.
- **Playwright** – Browser automation and web scraping.
- **JSON** – Structured data storage.
- **urllib.parse** – URL handling using `urljoin()`.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Vuki-21/Playwright-Quotes-Scraper
```

2. Navigate to the repository:

```bash
cd Playwright-Quotes-Scraper
```

3. Install Playwright:

```bash
pip install playwright
```

4. Install Chromium:

```bash
playwright install chromium
```

## Usage

Choose the scraper version you want to run.

**Basic Scraper:**

```bash
cd basic-scraper
python playwright_basicScraper.py
```

**Advanced Scraper:**

```bash
cd advanced-scraper
python playwright_advancedScraper.py
```

**Advanced Scraper with Functions:**

```bash
cd advanced-scraper-functions
python main.py
```

Each scraper automatically navigates through the website, collects the available information, and saves the results in its own `quotes.json` file.

## Output

All three versions store the collected data as JSON.

The Basic Scraper stores:
- Quote text
- Author name
- Tags
- Author profile URL

Both Advanced Scrapers additionally store:
- Author birth date
- Author birth location
- Author biography

## Learning Objectives

This project was developed as a practical exercise in Python web scraping and browser automation, focusing on:

- Browser navigation and interaction.
- CSS selectors and nested locators.
- Extracting text and HTML attributes.
- Handling pagination.
- Navigating between related web pages.
- Collecting and organizing structured data.
- Working with JSON files.
- Using functions to organize and reuse code.
- Implementing caching to avoid redundant requests and page visits.

## Data Source

[Quotes to Scrape](https://quotes.toscrape.com/)

This website is used for educational web scraping practice.