import re
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "DealRadarEducationalBot/1.0 (Python learning project)"
}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def fetch_soup(url: str) -> BeautifulSoup:
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"
    return BeautifulSoup(response.text, "html.parser")


def get_book_links(catalog_url: str, limit: int = 5) -> list[dict]:
    soup = fetch_soup(catalog_url)
    books = []

    for article in soup.select("article.product_pod")[:limit]:
        title_tag = article.select_one("h3 a")
        relative_url = title_tag["href"]
        full_url = urljoin(catalog_url, relative_url)

        price_text = article.select_one("p.price_color").get_text(strip=True)
        price = float(price_text.replace("£", ""))

        rating_class = article.select_one("p.star-rating")["class"][1]
        rating = RATING_MAP.get(rating_class, 0)

        books.append({
            "title": title_tag["title"],
            "price": price,
            "rating": rating,
            "url": full_url,
        })

    return books


def scrape_book_details(book_url: str) -> dict:
    soup = fetch_soup(book_url)

    breadcrumbs = soup.select("ul.breadcrumb li a")
    category = breadcrumbs[2].get_text(strip=True) if len(breadcrumbs) > 2 else "Невідомо"

    stock_text = soup.select_one("p.instock.availability").get_text(strip=True)
    match = re.search(r"\((\d+)\s+available\)", stock_text)
    quantity = int(match.group(1)) if match else 0

    description_header = soup.select_one("#product_description")
    if description_header:
        description_tag = description_header.find_next_sibling("p")
        description = description_tag.get_text(strip=True) if description_tag else "Опис відсутній"
    else:
        description = "Опис відсутній"

    return {
        "category": category,
        "quantity": quantity,
        "description": description,
    }


def print_report(books: list[dict]) -> None:
    print("\n" + "=" * 70)
    print("ЗВІТ ПО КНИЖКАХ (РІВЕНЬ 3 — SENIOR)")
    print("=" * 70)

    for idx, book in enumerate(books, start=1):
        short_desc = (
            book["description"][:140] + "..."
            if len(book["description"]) > 140
            else book["description"]
        )
        print(f"\n{idx}. {book['title']}")
        print(f"   Категорія: {book['category']} | Ціна: £{book['price']:.2f} | Рейтинг: {book['rating']}/5")
        print(f"   У наявності: {book['quantity']} шт.")
        print(f"   Посилання: {book['url']}")
        print(f"   Опис: {short_desc}")


def main() -> None:
    print("Завантажуємо каталог...")
    books = get_book_links(BASE_URL, limit=5)

    for i, book in enumerate(books, start=1):
        time.sleep(1.5)  # Пауза між запитами не менше 1 секунди
        print(f"[{i}/{len(books)}] Скануємо сторінку: {book['title']}...")
        details = scrape_book_details(book["url"])
        book.update(details)

    print_report(books)


if __name__ == "__main__":
    main()
