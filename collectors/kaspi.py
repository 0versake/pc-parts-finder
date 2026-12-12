import httpx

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
