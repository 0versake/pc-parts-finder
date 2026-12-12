from pathlib import Path

from collectors.kaspi import build_search_url, parse_listings, parse_price

FIXTURE = Path(__file__).parent / "fixtures" / "kaspi_search.html"


def test_parse_price_with_number():
    assert parse_price("150 000 ₸") == 150000


def test_parse_price_negotiable():
    assert parse_price("Договорная") is None


def test_build_search_url():
    url = build_search_url("elektronika", "astana", "rtx 3060")
    assert url == "https://obyavleniya.kaspi.kz/astana/elektronika/k--rtx-3060/"


def test_parse_listings_from_saved_page():
    html = FIXTURE.read_text(encoding="utf-8")
    listings = parse_listings(html)

    assert len(listings) == 17
    assert set(listings[0]) == {"id", "title", "price", "city", "url"}
    assert all(item["price"] > 0 for item in listings)
    assert all(item["url"].startswith("https://obyavleniya.kaspi.kz/a/") for item in listings)
