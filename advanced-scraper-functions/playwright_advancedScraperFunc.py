
from playwright.sync_api import sync_playwright
from urllib.parse import urljoin
import json                     #importing modules and libraries

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False) #some boilerplate code for launching chromium
    page = browser.new_page()

    url = "https://quotes.toscrape.com/"  #base url for a main scraping website I will be using
    page.goto(url)

    all_quotes = []     #empty list where I will put all my quotes
    authors_data = {}   #empty dictionary where I will put all my data on authors

    def get_quote_info(card, base_url):  #function for collecting quotes data
                                                                                # (parameters: card for every quote card, base_url for my main website url)
        author_link = card.locator('a[href*="/author/"]')
        author_link_url = author_link.get_attribute("href")   #here I am locating an author link and getting an url out of it

        tags = card.locator(".tags .tag").all()     #gets everything in selectors .tags .tag

        full_author_link_url = urljoin(base_url, author_link_url)   #creating a full author url (joining my base url with my author link)

        tag_texts = []  #empty list for all tags

        for tag in tags:
            tag_texts.append(tag.inner_text())  #adding those tags in the list I created earlier

        quote_info = {
            "quote": card.locator(".text").inner_text(),    #getting the text from a .text selector (main quote text)
            "author": card.locator(".author").inner_text(), #getting the text from a .author selector (author name)
            "tags": tag_texts,
            "author_link": full_author_link_url,
        }

        return quote_info   #in this function I'm returning my quote_info dictionary

    def get_author_details(page, author_url):   #function for some more author details
                                                                           #(parameters: page for the new author page, author_url for the url of the author page)
        page.goto(author_url)   #going to the page of a certain author (with specific authors url)

        name = page.locator(".author-details h3")
        born_date = page.locator(".author-details p .author-born-date")
        born_location = page.locator(".author-details p .author-born-location")
        biography = page.locator(".author-details .author-description")  #locating all selectors

        author_info = {
            "name": name.inner_text(),
            "born_date": born_date.inner_text(),
            "born_location": born_location.inner_text(),
            "biography": biography.inner_text()
        }                                       #getting the text from selectors (name, date of birth, location of birth, biography)

        return author_info  #in this function I'm returning my author_info dictionary

    while True:
        quote_card = page.locator(".quote").all()   #this locates a selector .quote, and gets all of its components

        for card in quote_card:
            quote_info = get_quote_info(card, url)  #using get_quote_info func to extract quote information

            full_author_link_url = quote_info["author_link"]    #getting the authors profile url

            if full_author_link_url not in authors_data:    #checking if the authors data is already cached (this makes that data doesn't multiply at the end)

                authors_data[full_author_link_url] = get_author_details(page, full_author_link_url)   #visit the authors profile and save their details

                quote_info["author_data"] = authors_data[full_author_link_url]  #add the authors details to the quote

                page.go_back(wait_until="domcontentloaded")   #return to the previous page

            else:
                quote_info["author_data"] = authors_data[full_author_link_url]  #just reuse already cached author data

            all_quotes.append(quote_info)   #appending(storing) the completed quote in the list

        next_page = page.locator("li.next a")   #this locates a next page button on the site

        if next_page.count() == 0:  # this checks if the next button doesn't exist
            break  # it breaks the whole loop if it doesn't
        else:
            next_page.click()  # if it does exist, it clicks on it and scrapes the next page same as the last ones

    print(len(all_quotes))  # printing number of all quotes
    for item in all_quotes:  # printing all quotes
        print(item, "\n")

    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(all_quotes, file, indent=4, ensure_ascii=False)   #dumping all_quotes into a seperate JSON file

    browser.close() #closing the browser when the scraper finishes scraping