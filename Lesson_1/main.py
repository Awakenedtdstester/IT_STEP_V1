import random
from heroes import CLASSES, Fighter, Enemy, Hero, create_party, show_party, power, best_hero

NAMES_POOL = [
    "Аріан", "Ліра", "Торін", "Селена", "Каспер",
    "Ейра", "Даріан", "Міра", "Орін", "Талья",
]


def main():
    party_size = 5
    selected_names = random.sample(NAMES_POOL, k=party_size)
    selected_classes = [random.choice(list(CLASSES.keys())) for _ in range(party_size)]

    party = create_party(selected_names, selected_classes)

    print("=== Загін героїв ===")
    show_party(party)

    strongest = best_hero(party)
    if strongest is not None:
        print("\n=== Найсильніший герой ===")
        print(f"{strongest} -> Сила: {power(strongest)}")


if __name__ == "__main__":
    main()
