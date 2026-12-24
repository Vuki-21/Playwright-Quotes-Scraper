
from playwright.sync_api import sync_playwright
from urllib.parse import urljoin
import json

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()
    url = "https://quotes.toscrape.com/"
    page.goto(url)

    all_quotes = []

    while True:
        quote_card = page.locator(".quote").all()

        for card in quote_card:
            author_link = card.locator('a[href*="/author/"]')
            author_link_url = author_link.get_attribute("href")

            tags = card.locator(".tags .tag").all()

            full_author_link_url = urljoin(url, author_link_url)

            tag_texts = []

            for tag in tags:
                tag_texts.append(tag.inner_text())

            quote_info = {
                "quote": card.locator(".text").inner_text(),
                "author": card.locator(".author").inner_text(),
                "tags": tag_texts,
                "author_link": full_author_link_url,
            }

            page.goto(full_author_link_url)

            name = page.locator(".author-details h3")
            born_date = page.locator(".author-details p .author-born-date")
            born_location = page.locator(".author-details p .author-born-location")
            biography = page.locator(".author-details .author-description")

            author_info = {
                "name": name.inner_text(),
                "born_date": born_date.inner_text(),
                "born_location": born_location.inner_text(),
                "biography": biography.inner_text()
            }

            quote_info["author_info"] = author_info

            all_quotes.append(quote_info)

            page.go_back(wait_until="domcontentloaded")

        next_page = page.locator("li.next a")

        if next_page.count() == 0:
            break
        else:
            next_page.click()

    print(len(all_quotes))
    for item in all_quotes:
        print(item, "\n")

    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(all_quotes, file, indent=4, ensure_ascii=False)

    browser.close()