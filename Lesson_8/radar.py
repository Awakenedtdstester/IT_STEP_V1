def add_to_watchlist(db):
    raw_id = input("ID товару: ").strip()
    if not raw_id.isdigit():
        print("Некоректний ID")
        return
    ok = db.watch(int(raw_id))
    print("Додано у спостереження" if ok else "Вже у списку або не знайдено")


def remove_from_watchlist(db):
    raw_id = input("ID товару: ").strip()
    if not raw_id.isdigit():
        print("Некоректний ID")
        return
    ok = db.unwatch(int(raw_id))
    print("Видалено зі списку" if ok else "Товару не було у списку")


def show_watchlist(db):
    rows = db.watched()
    if not rows:
        print("Список порожній")
        return
    for pid, title, currency, added_at, latest_price, prev_price in rows:
        if latest_price is None:
            print(f"[{pid}] {title} — немає ціни ({added_at})")
            continue
        drop = ""
        if prev_price is not None and prev_price > 0 and latest_price < prev_price:
            pct = ((prev_price - latest_price) / prev_price) * 100
            drop = f" (-{pct:.1f}%)"
        print(f"[{pid}] {title} — {latest_price:.2f} {currency}{drop}")


def run_menu(db):
    while True:
        print("\n1. Додати у спостереження")
        print("2. Мій список")
        print("3. Видалити зі списку")
        print("0. Вихід")
        choice = input("> ").strip()
        if choice == "1":
            add_to_watchlist(db)
        elif choice == "2":
            show_watchlist(db)
        elif choice == "3":
            remove_from_watchlist(db)
        elif choice == "0":
            break
