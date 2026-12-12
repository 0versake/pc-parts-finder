import httpx
from bs4 import BeautifulSoup

BASE_URL = "https://obyavleniya.kaspi.kz"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
}


def build_search_url(category: str, city: str, query: str) -> str:
    """Собирает адрес поиска Kaspi Объявлений, например /astana/elektronika/k--видеокарта/."""
    query = query.strip().replace(" ", "-")
    return f"{BASE_URL}/{city}/{category}/k--{query}/"


def fetch_page(url: str) -> str | None:
    """Скачивает страницу и возвращает её HTML. При ошибке возвращает None."""
    try:
        response = httpx.get(url, headers=HEADERS, timeout=10, follow_redirects=True)
        print(f"Код ответа: {response.status_code}")
        response.raise_for_status()
    except httpx.HTTPError as error:
        print(f"Не удалось скачать страницу: {error}")
        return None
    return response.text


def parse_price(text: str) -> int | None:
    """Превращает '150 000 ₸' в 150000. Если цены нет ('Договорная'), возвращает None."""
    digits = "".join(char for char in text if char.isdigit())
    if not digits:
        return None
    return int(digits)


def parse_listings(html: str) -> list[dict]:
    """Достаёт из HTML страницы поиска список объявлений."""
    soup = BeautifulSoup(html, "html.parser")
    listings = []

    for card in soup.select('[data-test-id="listing-item"]'):
        title_tag = card.select_one('[data-test-id="listing-item-title"]')
        price_tag = card.select_one('[data-test-id="listing-item-price"]')
        meta_tag = card.select_one(".listing-item-horizontal__meta")
        link_tag = card.select_one("a[href]")
        id_tag = card.select_one("[data-product-id]")

        if not (title_tag and price_tag and link_tag and id_tag):
            continue

        price = parse_price(price_tag.get_text())
        if price is None:
            continue

        city = meta_tag.get_text(strip=True).split(",")[0] if meta_tag else ""

        listings.append({
            "id": id_tag["data-product-id"],
            "title": title_tag.get_text(strip=True),
            "price": price,
            "city": city,
            "url": BASE_URL + link_tag["href"],
        })

    return listings
