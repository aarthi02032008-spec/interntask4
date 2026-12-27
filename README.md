# Web Scraper for Headlines & Quotes

## Project Description

This project is a Python web scraper that extracts quotes from the practice website **quotes.toscrape.com** using the **requests** and **BeautifulSoup** libraries.

The scraper collects each quote, its author, and tags from all available pages. The extracted data is saved in both **JSON** and **text** formats. A summary is also displayed, showing the total number of quotes, the most quoted author, and the most common tag.

---

## Features

- Fetch data from a website
- Parse HTML using BeautifulSoup
- Extract quotes, authors, and tags
- Automatically scrape multiple pages
- Save data as JSON
- Save data as a readable text file
- Display scraping summary
- Handle HTTP request errors
- Use a polite delay between requests

---

## Technologies Used

- Python 3
- requests
- BeautifulSoup4
- json
- time
- collections.Counter

---

## Project Structure

```text
project4/
│── scraper.py
│── quotes.json
│── quotes.txt
└── README.md
```

---

## Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

---

## How to Run

```bash
python scraper.py
```

---

## Output Files

### quotes.json

Stores all scraped quotes in JSON format.

### quotes.txt

Stores all scraped quotes in a readable text format.

---

## Sample Output

```text
Fetching quotes...

========== SUMMARY ==========
Total Quotes : 100
Most Quoted Author : Albert Einstein (10 quotes)
Most Common Tag : life (12 times)

Data saved successfully.
quotes.json created.
quotes.txt created.
```

---

## Learning Outcomes

- HTTP requests using requests
- HTML parsing with BeautifulSoup
- JSON file handling
- Web scraping fundamentals
- Error handling
- Data extraction
- File operations

---

