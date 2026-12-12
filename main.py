from collectors.kaspi import build_search_url, fetch_page

CATEGORY = "elektronika"
CITY = "astana"
QUERY = "видеокарта"


def main():
    url = build_search_url(CATEGORY, CITY, QUERY)
    print(f"Скачиваю: {url}")

    html = fetch_page(url)
    if html is None:
        return

    print(f"Готово, длина страницы: {len(html)} символов")


if __name__ == "__main__":
    main()
