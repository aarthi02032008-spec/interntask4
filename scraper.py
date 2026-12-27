import requests
from bs4 import BeautifulSoup
import json
import time
from collections import Counter

BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (InternCircle Python Project)"
}


def scrape_quotes():
    url = BASE_URL
    quotes = []

    while url:
        try:
            response = requests.get(url, headers=HEADERS, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            for quote in soup.select("div.quote"):
                text = quote.select_one("span.text").get_text(strip=True)
                author = quote.select_one("small.author").get_text(strip=True)
                tags = [tag.get_text(strip=True) for tag in quote.select("a.tag")]

                quotes.append({
                    "text": text,
                    "author": author,
                    "tags": tags
                })

            next_page = soup.select_one("li.next a")

            if next_page:
                url = BASE_URL + next_page["href"]
                time.sleep(1)
            else:
                url = None

        except requests.RequestException as e:
            print("Error:", e)
            break

    return quotes


def save_json(data):
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def save_text(data):
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for i, quote in enumerate(data, start=1):
            file.write(f"{i}. {quote['text']}\n")
            file.write(f"   Author : {quote['author']}\n")
            file.write(f"   Tags   : {', '.join(quote['tags'])}\n")
            file.write("-" * 60 + "\n")


def summary(data):

    authors = Counter()
    tags = Counter()

    for quote in data:
        authors[quote["author"]] += 1

        for tag in quote["tags"]:
            tags[tag] += 1

    print("\n========== SUMMARY ==========")
    print("Total Quotes :", len(data))

    if authors:
        author, count = authors.most_common(1)[0]
        print("Most Quoted Author :", author, f"({count} quotes)")

    if tags:
        tag, count = tags.most_common(1)[0]
        print("Most Common Tag :", tag, f"({count} times)")


def main():

    print("Fetching quotes...")

    quotes = scrape_quotes()

    save_json(quotes)
    save_text(quotes)

    summary(quotes)

    print("\nData saved successfully.")
    print("quotes.json created.")
    print("quotes.txt created.")


if __name__ == "__main__":
    main()