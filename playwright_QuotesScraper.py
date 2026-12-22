
from playwright.sync_api import sync_playwright
from urllib.parse import urljoin
import json     #importing modules and libraries I will use

with sync_playwright() as p:    #this is some boilerplate code for Playwright
    browser = p.chromium.launch(headless=False) #for running chromium launcher

    page = browser.new_page()   #this is for making a page that will open as I run the program
    url = "https://quotes.toscrape.com/"    #url for a web scraping site
    page.goto(url)  #opening that url in browser

    all_quotes = []     #empty list where I will put all my quotes and info

    while True:
        quote_card = page.locator(".quote").all()   #this locates a selector .quote text, and gets all of its components

        for card in quote_card:
            author_link = card.locator('a[href*="/author/"]')
            author_link_url = author_link.get_attribute("href")     #locating an author_link and getting an url out of it

            tags = card.locator(".tags .tag").all() #gets everything in selectors .tags .tag

            full_author_link_url = urljoin(url, author_link_url)    #creating a full url (joining my base url with my author_link)

            tag_texts = []  #empty list where I will put all my tags

            for tag in tags:
                tag_texts.append(tag.inner_text())  #adding those tags in a list

            quote_info = {
                "quote": card.locator(".text").inner_text(),    #getting the text from a .text selector
                "author": card.locator(".author").inner_text(), #getting the text from a .author selector
                "tags": tag_texts,
                "author_link": full_author_link_url,
            }
            all_quotes.append(quote_info)   #adding all of those dictionaries to my all_quotes list

        next_page = page.locator("li.next a")   #this locates a next page button on the site

        if next_page.count() == 0:  #this checks if the next button doesn't exist
            break   #it breaks the whole loop if it doesn't
        else:
            next_page.click()   #if it does exist, it clicks on it and scrapes the next page same as the last ones

    print(len(all_quotes))  #printing number of all quotes
    for item in all_quotes: #printing all quotes
        print(item, "\n")

    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(all_quotes, file, indent=4, ensure_ascii=False)   #dumping all_quotes into a seperate JSON file

    browser.close() #closing the browser when the scraper finishes scraping