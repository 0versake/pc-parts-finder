import sqlite3
from datetime import datetime

DB_PATH = "listings.db"


def connect(path: str = DB_PATH) -> sqlite3.Connection:
    """Открывает базу и создаёт таблицу, если её ещё нет."""
    connection = sqlite3.connect(path)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS listings (
            source     TEXT NOT NULL,
            id         TEXT NOT NULL,
            title      TEXT NOT NULL,
            price      INTEGER NOT NULL,
            city       TEXT,
            url        TEXT NOT NULL,
            first_seen TEXT NOT NULL,
            last_seen  TEXT NOT NULL,
            PRIMARY KEY (source, id)
        )
        """
    )
    return connection


def count_listings(connection: sqlite3.Connection) -> int:
    """Возвращает, сколько объявлений сейчас в базе."""
    return connection.execute("SELECT COUNT(*) FROM listings").fetchone()[0]


def save_listings(connection: sqlite3.Connection, listings: list[dict], source: str) -> int:
    """Сохраняет объявления. Уже известные обновляет. Возвращает число новых."""
    before = count_listings(connection)
    now = datetime.now().isoformat(timespec="seconds")

    for item in listings:
        connection.execute(
            """
            INSERT INTO listings (source, id, title, price, city, url, first_seen, last_seen)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT (source, id) DO UPDATE SET
                title = excluded.title,
                price = excluded.price,
                last_seen = excluded.last_seen
            """,
            (source, item["id"], item["title"], item["price"], item["city"], item["url"], now, now),
        )

    connection.commit()
    return count_listings(connection) - before
