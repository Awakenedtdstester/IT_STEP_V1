import requests
from feature_third_source import PokemonScraper


def run_scraper(scraper) -> list:
    try:
        return scraper.fetch_products() or []
    except requests.RequestException as exc:
        print(f"[WARN] {scraper.source_name}: {exc}")
        return []


def main() -> None:
    scrapers = [
        PokemonScraper(limit=5, delay=1.0),
    ]

    all_products = []
    for scraper in scrapers:
        all_products.extend(run_scraper(scraper))

    counts_by_source = {
        source: sum(1 for p in all_products if p.source == source)
        for source in {p.source for p in all_products}
    }

    print(f"Всего: {len(all_products)}")
    for source, count in counts_by_source.items():
        print(f" - {source}: {count}")


if __name__ == "__main__":
    main()
