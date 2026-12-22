# Quotes Scraper

A Python web scraping project built with **Playwright** that collects quotes and author information from [Quotes to Scrape](https://quotes.toscrape.com/).

## Features

- Scrapes quotes from multiple pages.
- Extracts quote text and author names.
- Collects all tags associated with each quote.
- Extracts author profile links.
- Automatically navigates through pagination.
- Saves collected data into a structured JSON file.

## Technologies Used

- Python
- Playwright
- JSON
- `urllib.parse` (`urljoin`)

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd YOUR_REPOSITORY_NAME
```

3. Install Playwright:

```bash
pip install playwright
```

4. Install the browser:

```bash
playwright install chromium
```

## Usage

Run the Python script:

```bash
python main.py
```

The scraper will automatically visit all available quote pages, collect the data, and save the results in `quotes.json`.

## Output

The collected data is stored in JSON format.

Each quote contains:

- `quote` – the quote text.
- `author` – the author's name.
- `tags` – a list of associated tags.
- `author_link` – the author's profile URL.

Example:

```json
{
    "quote": "Example quote...",
    "author": "Albert Einstein",
    "tags": [
        "inspirational",
        "life"
    ],
    "author_link": "https://quotes.toscrape.com/author/Albert-Einstein"
}
```

## What I Practiced

Through this project, I practiced:

- Browser automation with Playwright.
- Working with CSS selectors and nested locators.
- Extracting text and HTML attributes.
- Handling pagination with loops.
- Collecting and structuring data using Python lists and dictionaries.
- Exporting data to JSON with UTF-8 encoding.

## Website

Data is collected from [Quotes to Scrape](https://quotes.toscrape.com/), a website designed for web scraping practice.