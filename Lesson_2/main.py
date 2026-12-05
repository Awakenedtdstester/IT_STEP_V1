from heroes import Hero, Enemy

hero = Hero("Nova", "Маг")
enemy = Enemy("Гоблін", 60, 9)

print("Герой:", hero)
print("Ворог:", enemy)
print("repr ворога:", repr(enemy))

battle_log = []
crit_count = 0
rounds_played = 0

while hero.is_alive() and enemy.is_alive():
    rounds_played += 1
    print(f"\n--- Раунд {rounds_played} ---")

    damage, is_crit = hero.hit(enemy)
    if is_crit:
        crit_count += 1
        log_entry = (
            f"Раунд {rounds_played}: {hero.name} завдає КРИТИЧНОГО удару по {enemy.name} "
            f"на -{damage} HP (у ворога {enemy.hp} HP)"
        )
    else:
        log_entry = (
            f"Раунд {rounds_played}: {hero.name} б'є {enemy.name} "
            f"на -{damage} HP (у ворога {enemy.hp} HP)"
        )
    battle_log.append(log_entry)
    print(log_entry)

    if enemy.is_alive():
        enemy_damage = enemy.hit(hero)
        enemy_entry = (
            f"Раунд {rounds_played}: {enemy.name} б'є {hero.name} "
            f"на -{enemy_damage} HP (у героя {hero.hp} HP)"
        )
        battle_log.append(enemy_entry)
        print(enemy_entry)

if hero.is_alive():
    print(f"\nПеремога! {hero.name} залишився з {hero.hp} HP.")
else:
    print(f"\nПоразка... {enemy.name} переміг.")

print("\n=== Журнал бою ===")
for entry in battle_log:
    print(entry)

print("\n=== Статистика бою ===")
print(f"Кількість раундів: {rounds_played}")
print(f"Кількість критичних ударів героя: {crit_count}")
print(f"Усього ударів усіх героїв (Hero.total_hits): {Hero.total_hits}")
