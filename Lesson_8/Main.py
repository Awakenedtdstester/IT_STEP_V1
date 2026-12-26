import sqlite3
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT,
    rating REAL,
    price REAL,
    currency TEXT DEFAULT 'USD'
);
CREATE TABLE IF NOT EXISTS price_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL REFERENCES products(id),
    price REAL NOT NULL,
    checked_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS watchlist (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL UNIQUE REFERENCES products(id) ON DELETE CASCADE,
    added_at TEXT NOT NULL
);
"""


class Database:
    def __init__(self, path: str = "radar.db"):
        self.conn = sqlite3.connect(path)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.executescript(SCHEMA)
        self.conn.commit()

    def seed_demo_data(self):
        count = self.conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count > 0:
            return
        self.conn.executemany(
            "INSERT INTO products (title, category, rating, price, currency) VALUES (?, ?, ?, ?, ?)",
            [
                ("Clean Code", "books", 4.8, 24.50, "USD"),
                ("Fluent Python", "books", 4.9, 39.00, "USD"),
                ("Space Quest", "games", 4.2, 15.00, "USD"),
            ],
        )
        self.conn.executemany(
            "INSERT INTO price_history (product_id, price, checked_at) VALUES (?, ?, ?)",
            [
                (1, 28.00, "2026-12-20T10:00:00+00:00"),
                (1, 24.50, "2026-12-26T10:00:00+00:00"),
                (2, 39.00, "2026-12-26T10:00:00+00:00"),
                (3, 20.00, "2026-12-20T10:00:00+00:00"),
                (3, 15.00, "2026-12-26T10:00:00+00:00"),
            ],
        )
        self.conn.commit()

    def watch(self, product_id: int) -> bool:
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        try:
            cur = self.conn.execute(
                "INSERT OR IGNORE INTO watchlist (product_id, added_at) VALUES (?, ?)",
                (product_id, now),
            )
            self.conn.commit()
            return cur.rowcount > 0
        except sqlite3.IntegrityError:
            return False

    def unwatch(self, product_id: int) -> bool:
        cur = self.conn.execute(
            "DELETE FROM watchlist WHERE product_id = ?",
            (product_id,),
        )
        self.conn.commit()
        return cur.rowcount > 0

    def watched(self):
        cur = self.conn.execute(
            """
            SELECT
                p.id,
                p.title,
                COALESCE(p.currency, '') AS currency,
                w.added_at,
                (
                    SELECT ph.price
                    FROM price_history ph
                    WHERE ph.product_id = p.id
                    ORDER BY ph.checked_at DESC, ph.id DESC
                    LIMIT 1
                ) AS latest_price,
                (
                    SELECT ph.price
                    FROM price_history ph
                    WHERE ph.product_id = p.id
                    ORDER BY ph.checked_at DESC, ph.id DESC
                    LIMIT 1 OFFSET 1
                ) AS prev_price
            FROM watchlist w
            JOIN products p ON p.id = w.product_id
            ORDER BY w.added_at DESC
            """
        )
        return cur.fetchall()

    def close(self):
        self.conn.close()


if __name__ == "__main__":
    from radar import run_menu

    db = Database("radar.db")
    db.seed_demo_data()
    try:
        run_menu(db)
    finally:
        db.close()
