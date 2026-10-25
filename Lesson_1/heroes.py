import random

CLASSES = {
    "Воїн": {"hp": (120, 190), "attack": (12, 22)},
    "Маг": {"hp": (90, 135), "attack": (18, 32)},
    "Розвідник": {"hp": (70, 85), "attack": (15, 22)},
    "Лучник": {"hp": (85, 115), "attack": (16, 26)},
    "Паладин": {"hp": (130, 180), "attack": (11, 19)},
}


class Fighter:
    def __init__(self, name, hp, attack):
        self.name = name
        self.max_hp = hp
        self._hp = hp
        self.attack = attack

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, min(value, self.max_hp))

    def is_alive(self):
        return self._hp > 0

    def take_damage(self, amount):
        self.hp -= amount


class Enemy:
    def __init__(self, name, hp, attack):
        self.name = name
        self.max_hp = random.randint(*hp) if isinstance(hp, tuple) else hp
        self._hp = self.max_hp
        self.attack = attack

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, min(value, self.max_hp))

    def is_alive(self):
        return self._hp > 0

    def take_damage(self, amount):
        self.hp -= amount

    def hit(self, target):
        target.take_damage(self.attack)
        return self.attack

    def __str__(self):
        return f"{self.name} HP {self.hp}/{self.max_hp} ATK {self.attack}"


class Hero:
    game = "Dungeon Code"  # атрибут класу: спільний для всіх героїв
    count = 0              # скільки героїв уже створено

    def __init__(self, name, hero_class):
        stats = CLASSES[hero_class]
        self.name = name
        self.hero_class = hero_class
        self.max_hp = random.randint(*stats["hp"])
        self._hp = self.max_hp
        self.attack = random.randint(*stats["attack"])
        Hero.count += 1

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        # HP не може бути меншим за 0 і більшим за максимум
        self._hp = max(0, min(value, self.max_hp))

    def is_alive(self):
        return self._hp > 0

    def take_damage(self, amount):
        self.hp -= amount

    def hit(self, target):
        target.take_damage(self.attack)
        return self.attack

    def __str__(self):
        return f"{self.name} ({self.hero_class}) HP {self.hp}/{self.max_hp} ATK {self.attack}"

    def __repr__(self):
        return f"Hero({self.name!r}, {self.hero_class!r})"


def power(hero):
    return hero.hp // 10 + hero.attack * 2


def create_party(names, classes):
    party = []
    for name, hero_class in zip(names, classes):
        party.append(Hero(name, hero_class))
    return party


def show_party(party):
    for index, hero in enumerate(party, start=1):
        print(f"{index}. {hero} | Сила: {power(hero)}")


def best_hero(party):
    if not party:
        return None
    return max(party, key=power)