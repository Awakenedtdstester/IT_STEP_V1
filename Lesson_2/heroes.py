import random

CLASSES = {
    "Воїн": {"hp": (110, 140), "attack": (10, 16)},
    "Маг": {"hp": (70, 90), "attack": (16, 24)},
    "Розвідник": {"hp": (80, 100), "attack": (12, 20)},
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

    def hit(self, target):
        target.take_damage(self.attack)
        return self.attack

    def __str__(self):
        return f"{self.name} HP {self.hp}/{self.max_hp} ATK {self.attack}"

    def __repr__(self):
        return f"Enemy({self.name!r}, {self.max_hp!r}, {self.attack!r})"


class Hero:
    game = "Dungeon Code"  # атрибут класу: спільний для всіх героїв
    count = 0              # скільки героїв уже створено
    total_hits = 0         # загальна кількість ударів усіх героїв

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
        Hero.total_hits += 1
        is_crit = random.random() < 0.20  # шанс критичного удару 20%
        damage = self.attack * 2 if is_crit else self.attack
        target.take_damage(damage)
        return damage, is_crit

    def __str__(self):
        return f"{self.name} ({self.hero_class}) HP {self.hp}/{self.max_hp} ATK {self.attack}"

    def __repr__(self):
        return f"Hero({self.name!r}, {self.hero_class!r})"