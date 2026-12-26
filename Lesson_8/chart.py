import matplotlib.pyplot as plt


def plot_avg_book_price_by_rating(conn, out_path="chart_books_rating.png"):
    rows = conn.execute(
        """
        SELECT rating, AVG(price)
        FROM products
        WHERE category = ? AND rating IS NOT NULL
        GROUP BY rating
        ORDER BY rating ASC
        """,
        ("books",),
    ).fetchall()
    if not rows:
        return
    ratings = [str(r[0]) for r in rows]
    prices = [float(r[1]) for r in rows]
    plt.figure(figsize=(8, 4.5))
    plt.bar(ratings, prices)
    plt.title("Середня ціна книжок за рейтингом")
    plt.xlabel("Рейтинг")
    plt.ylabel("Середня ціна")
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
