from collectors.kaspi import build_search_url, fetch_page, parse_listings

CATEGORY = "elektronika"
CITY = "astana"
QUERY = "видеокарта"


def main():
    url = build_search_url(CATEGORY, CITY, QUERY)
    print(f"Скачиваю: {url}")

    html = fetch_page(url)
    if html is None:
        return

    listings = parse_listings(html)
    print(f"Найдено объявлений с ценой: {len(listings)}")

    for item in listings:
        print(f"{item['price']} ₸ — {item['title']} ({item['city']})")
        print(f"    {item['url']}")


if __name__ == "__main__":
    main()
