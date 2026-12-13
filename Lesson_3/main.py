import random


class Item:
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def __str__(self):
        return f"{self.name} (power: {self.power})"


class Weapon(Item):
    def __str__(self):
        return f"Weapon: {self.name} | Attack: +{self.power}"


class Potion(Item):
    def __str__(self):
        return f"Potion: {self.name} | Heal: +{self.power} HP"


class Hero:
    def __init__(self, name, hp=150, attack=25):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.inventory = []

    def __len__(self):
        return len(self.inventory)

    def add_item(self, item):
        self.inventory.append(item)

    def show_inventory(self):
        print(f"Inventory of {self.name} (items: {len(self)}):")
        if not self.inventory:
            print("  (empty)")
        for item in self.inventory:
            print(f"  - {item}")

    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)
        print(f"{self.name} heals {amount} HP (current HP: {self.hp}/{self.max_hp})")

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name} takes {damage} damage (remaining HP: {self.hp})")


class Boss:
    def __init__(self, name, hp=200, attack=20):
        self.name = name
        self.hp = hp
        self.attack = attack

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.name} takes {damage} damage (remaining HP: {self.hp})")


class FinalBoss(Boss):
    def __init__(self, name, hp=260, attack=28, heal_amount=70, loot_pool=None):
        super().__init__(name=name, hp=hp, attack=attack)
        self.heal_amount = heal_amount
        self.has_healed = False
        self.loot_pool = loot_pool if loot_pool is not None else [
            Weapon("Dragonfang Blade", 35),
            Weapon("Shadow Greatsword", 42),
            Potion("Greater Healing Potion", 65),
            Potion("Elixir of Life", 90),
        ]

    def heal_once(self):
        if not self.has_healed and self.hp > 0:
            self.hp += self.heal_amount
            self.has_healed = True
            print(f"{self.name} uses one-time heal for +{self.heal_amount} HP (HP: {self.hp})")
            return True
        return False

    def drop(self):
        if not self.loot_pool:
            return None
        chosen = random.choice(self.loot_pool)
        if isinstance(chosen, Weapon):
            return Weapon(chosen.name, chosen.power)
        if isinstance(chosen, Potion):
            return Potion(chosen.name, chosen.power)
        return chosen


def fight_boss(hero, boss):
    print(f"\n=== Fight against {boss.name} (HP: {boss.hp}, Attack: {boss.attack}) ===")
    hero.show_inventory()

    round_num = 1
    while hero.hp > 0 and boss.hp > 0:
        print(f"\n--- Round {round_num} ---")

        boss.take_damage(hero.attack)
        if boss.hp <= 0:
            break

        if isinstance(boss, FinalBoss) and not boss.has_healed and boss.hp <= 100:
            boss.heal_once()
        else:
            hero.take_damage(boss.attack)

        if hero.hp > 0 and hero.hp <= 60:
            for i, item in enumerate(hero.inventory):
                if isinstance(item, Potion):
                    used_potion = hero.inventory.pop(i)
                    print(f"{hero.name} uses {used_potion}")
                    hero.heal(used_potion.power)
                    break

        round_num += 1

    print("\n=== Battle Result ===")
    if boss.hp <= 0:
        print(f"Victory! {hero.name} defeated {boss.name}.")
        if isinstance(boss, FinalBoss):
            loot = boss.drop()
            if loot is not None:
                hero.add_item(loot)
                print(f"Dropped loot added to inventory: {loot}")
    else:
        print(f"{hero.name} was defeated by {boss.name}.")

    hero.show_inventory()


if __name__ == "__main__":
    hero = Hero("Arthur Morgan", hp=170, attack=35)
    hero.add_item(Potion("Small Potion", 30))

    final_boss = FinalBoss("Malakor the Undying", hp=240, attack=26, heal_amount=75)
    fight_boss(hero, final_boss)