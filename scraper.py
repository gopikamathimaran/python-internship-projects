import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin

# Website details
BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper)"
}

# Fetch and extract quotes
def scrape_quotes():
    url = BASE_URL + "/"
    all_quotes = []

    while url:
        try:
            print("Fetching:", url)

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quote_boxes = soup.select("div.quote")

            for box in quote_boxes:
                text_element = box.select_one("span.text")
                author_element = box.select_one("small.author")

                # Check whether elements exist
                if text_element and author_element:
                    quote_data = {
                        "text": text_element.get_text(strip=True),
                        "author": author_element.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in box.select("a.tag")
                        ]
                    }

                    all_quotes.append(quote_data)

            # Find the next page
            next_button = soup.select_one("li.next a")

            if next_button:
                url = urljoin(BASE_URL, next_button["href"])
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:
            print("Website connection error:", error)
            break

    return all_quotes


# Save quotes in JSON format
def save_json(quotes):
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("Quotes saved to quotes.json")


# Save quotes in text format
def save_text(quotes):
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"Quote {number}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n")
            file.write("-" * 50 + "\n")

    print("Quotes saved to quotes.txt")


# Display summary
def show_summary(quotes):
    if not quotes:
        print("No quotes were collected.")
        return

    authors = Counter(
        quote["author"] for quote in quotes
    )

    all_tags = [
        tag
        for quote in quotes
        for tag in quote["tags"]
    ]

    common_author = authors.most_common(1)[0]
    common_tag = Counter(all_tags).most_common(1)

    print("\n========== SCRAPING SUMMARY ==========")
    print("Total quotes collected:", len(quotes))
    print("Most quoted author:", common_author[0])
    print("Number of quotes by author:", common_author[1])

    if common_tag:
        print("Most common tag:", common_tag[0][0])
        print("Tag frequency:", common_tag[0][1])
    else:
        print("No tags found.")

    print("======================================")


# Main program
def main():
    print("WEB SCRAPER FOR QUOTES")
    print("----------------------")

    quotes = scrape_quotes()

    if quotes:
        save_json(quotes)
        save_text(quotes)
        show_summary(quotes)
    else:
        print("No data collected. Please try again.")


if __name__ == "__main__":
    main()