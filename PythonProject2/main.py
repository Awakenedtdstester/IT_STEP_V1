import random


class Hero:
    def __init__(self, name, hp=100, attack=15, gold=100):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.gold = gold

    def info(self):
        print(f"Герой: {self.name} | HP: {self.hp} | Атака: {self.attack} | Золото: {self.gold}")


class Enemy:
    def __init__(self, name, hp=100, attack=30, damageBlock=0):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.damageBlock = damageBlock

    def info(self):
        text = f"Персонаж: {self.name} | HP: {self.hp} | Атака: {self.attack}"
        if self.damageBlock > 0:
            text += f" | Блок урона: {self.damageBlock}"
        print(text)


class IceZombie(Enemy):
    def __init__(self, name="Зомбі льоду", damageBlock=20):
        super().__init__(name=name, damageBlock=damageBlock)


iceE = IceZombie()
iceE.info()

ComE = Enemy("Злий селянин")
ComE.info()

iceComE = IceZombie("Злий селянин який замерз", damageBlock=0)
iceComE.info()


class Loot():
    def __init__(self, name, rarety, type):
        self.name = name
        self.rarety = rarety
        self.type = type

    def info(self):
        print(f"Предмет: {self.name} | Рідкість: {self.rarety} | Тип: {self.type} ")


class Biome:
    def __init__(self, name, description, buff=None, debuff=None):
        self.name = name
        self.description = description
        self.buff = buff
        self.debuff = debuff

    def info(self):
        print(f"Біом: {self.name} | {self.description}")
        if self.buff:
            print(f"Баф: {self.buff}")
        if self.debuff:
            print(f"Дебаф: {self.debuff}")

    def apply_effects(self, hero):
        if self.buff == "+10 до атаки":
            hero.attack += 10
        elif self.buff == "+20 до HP":
            hero.hp += 20

        if self.debuff == "-15 до HP через холод":
            hero.hp -= 15
        elif self.debuff == "-5 до атаки":
            hero.attack -= 5


biomes = [
    Biome("Антарктида", "Холод та сніг", buff="+10 до атаки", debuff="-15 до HP через холод"),
]

hero = Hero("Гравець")
hero.info()

hi = input("Ready?(1)")

if hi == "1":
    biome = random.choice(biomes)
    biome.info()
    biome.apply_effects(hero)
    hero.info()
    invTime = Loot(name="Меч", rarety=random.choice(["Рідкісний", "Епічний", "Легендарний"]), type="Зброя")
    print("Ти отримав")
    invTime.info()