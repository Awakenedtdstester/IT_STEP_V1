import time
from typing import List
import requests


class BaseScraper:
    source_name = "base"

    def fetch_products(self) -> list:
        raise NotImplementedError


class Product:
    def __init__(
        self,
        title: str,
        price: float,
        source: str,
        discount_pct: float = 0.0,
    ) -> None:
        self.title = title
        self.price = price
        self.source = source
        self.discount_pct = discount_pct


class PokemonScraper(BaseScraper):
    source_name = "pokeapi"
    BASE_URL = "https://pokeapi.co/api/v2/pokemon"

    def __init__(self, limit: int = 5, delay: float = 1.0) -> None:
        self.limit = limit
        self.delay = delay
        self.headers = {"User-Agent": "DealRadarBot/1.0"}

    def fetch_products(self) -> List[Product]:
        resp = requests.get(
            self.BASE_URL,
            params={"limit": self.limit},
            headers=self.headers,
            timeout=10,
        )
        resp.raise_for_status()
        results = resp.json().get("results", [])

        items: List[Product] = []
        for idx, entry in enumerate(results, start=1):
            if idx > 1:
                time.sleep(self.delay)

            detail = requests.get(entry["url"], headers=self.headers, timeout=10)
            detail.raise_for_status()
            data = detail.json()

            attack = next(
                (s["base_stat"] for s in data.get("stats", []) if s["stat"]["name"] == "attack"),
                50,
            )
            items.append(
                Product(
                    title=data["name"].capitalize(),
                    price=float(attack),
                    source=self.source_name,
                    discount_pct=0.0,
                )
            )
        return items
