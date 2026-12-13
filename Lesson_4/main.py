from functools import wraps


def log_action(action_name):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"[LOG:{action_name}] Running {func.__name__}")
            result = func(*args, **kwargs)
            print(f"[LOG:{action_name}] Finished {func.__name__}")
            return result
        return wrapper
    return decorator


def get_best_item(inventory):
    if not inventory:
        return None
    return max(inventory, key=lambda item: getattr(item, "power", getattr(item, "value", 0)))


def make_result(hero, defeated):
    best_item = get_best_item(getattr(hero, "inventory", []))
    best_item_name = getattr(best_item, "name", str(best_item)) if best_item is not None else "None"
    hero_class = getattr(hero, "hero_class", hero.__class__.__name__)
    return {
        "name": hero.name,
        "hero_class": hero_class,
        "defeated": defeated,
        "best_item": best_item_name,
    }


def print_leaderboard(results):
    ranked = sorted(results, key=lambda entry: entry["defeated"], reverse=True)
    print("\n=== LEADERBOARD ===")
    for place, entry in enumerate(ranked, start=1):
        print(
            f"{place}. {entry['name']} | Class: {entry['hero_class']} | "
            f"Defeated: {entry['defeated']} | Best item: {entry['best_item']}"
        )


def count_classes(results):
    return {
        cls_name: sum(1 for entry in results if entry["hero_class"] == cls_name)
        for cls_name in {entry["hero_class"] for entry in results}
    }


@log_action("run_session")
def simulate_runs(runs_data):
    return [make_result(hero, defeated) for hero, defeated in runs_data]


if __name__ == "__main__":
    class DummyItem:
        def __init__(self, name, power):
            self.name = name
            self.power = power

    class DummyHero:
        def __init__(self, name, hero_class, inventory):
            self.name = name
            self.hero_class = hero_class
            self.inventory = inventory

    sample_runs = [
        (DummyHero("Arthur Morgan", "Warrior", [DummyItem("Knife", 15), DummyItem("Dragonfang Blade", 45)]), 4),
        (DummyHero("Niko Belic", "Rogue", [DummyItem("Stiletto", 20)]), 2),
        (DummyHero("Franklin Clinton", "Warrior", [DummyItem("Axe", 32), DummyItem("Molotov", 25)]), 6),
        (DummyHero("Trevor Philips", "Berserker", [DummyItem("Cleaver", 38)]), 5),
        (DummyHero("Окунь", "Warrior", [DummyItem("Silver Sword", 50)]), 7),
    ]

    results = simulate_runs(sample_runs)
    print_leaderboard(results)

    class_counts = count_classes(results)
    print("\n=== HERO CLASS STATS ===")
    for hero_class, count in class_counts.items():
        print(f"{hero_class}: {count}")