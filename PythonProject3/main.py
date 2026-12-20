import sqlite3

DB_PATH = "deals.db"


def init_db(conn):
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS deals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            source TEXT NOT NULL,
            price REAL NOT NULL
        )
        """
    )
    count = conn.execute("SELECT COUNT(*) FROM deals").fetchone()[0]
    if count == 0:
        conn.executemany(
            "INSERT INTO deals (title, source, price) VALUES (?, ?, ?)",
            [
                ("Love Story", "books", 12.50),
                ("Python Basics", "books", 18.00),
                ("Space Game", "games", 3.99),
                ("Indie Game", "games", 14.99),
                ("Super Racing", "games", 25.00),
            ],
        )
    conn.commit()


def safe_search(conn, word=None, source=None, max_price=None):
    conditions = []
    params = []

    if word is not None:
        conditions.append("title LIKE ?")
        params.append(f"%{word}%")
    if source is not None:
        conditions.append("source = ?")
        params.append(source)
    if max_price is not None:
        conditions.append("price < ?")
        params.append(max_price)

    sql = "SELECT * FROM deals"
    if conditions:
        sql += " WHERE " + " AND ".join(conditions)
    sql += " ORDER BY price ASC"

    cur = conn.cursor()
    cur.execute(sql, params)
    return cur.fetchall()


def apply_discount(conn, source, percent):
    factor = 1 - (percent / 100.0)
    cur = conn.cursor()
    cur.execute(
        """
        UPDATE deals
        SET price = ROUND(price * ?, 2)
        WHERE source = ?
        """,
        (factor, source),
    )
    conn.commit()
    return cur.rowcount


def show(title, rows):
    print(f"\n=== {title} ({len(rows)} шт.) ===")
    if not rows:
        print("  (нічого не знайдено)")
        return
    for row in rows:
        print(" ", dict(row))


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    init_db(conn)

    show(
        "Комбінація 1: усі умови (word='Game', source='games', max_price=20)",
        safe_search(conn, word="Game", source="games", max_price=20),
    )
    show("Комбінація 2: лише word='Love'", safe_search(conn, word="Love"))
    show("Комбінація 3: лише source='books'", safe_search(conn, source="books"))
    show(
        "Комбінація 4: source='games' + max_price=5",
        safe_search(conn, source="games", max_price=5),
    )
    show("Комбінація 5: без умов (усі товари)", safe_search(conn))

    injection = safe_search(conn, word="x' OR '1'='1")
    print("\n=== Перевірка SQL-ін'єкції ===")
    print("Результат (має бути []):", injection)

    updated = apply_discount(conn, source="games", percent=10)
    print("\n=== Знижка 10% для 'games' ===")
    print("Оновлено рядків:", updated)

    conn.close()


if __name__ == "__main__":
    main()
