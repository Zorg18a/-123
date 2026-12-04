"""41. Бой: стойки, интенты, d20, шкала морали.
Проверяет: длину боя, баланс стоек (камень-ножницы), роль группы."""
import random
random.seed(11)

STANCES = {          # стойка бьёт стойку -> множитель
    ("Копьё", "Меч"): 1.25, ("Меч", "Щит"): 1.25, ("Щит", "Копьё"): 1.25,
    ("Меч", "Копьё"): 0.85, ("Щит", "Меч"): 0.85, ("Копьё", "Щит"): 0.85,
}
def mult(a, b):
    if a == b: return 1.0
    return STANCES.get((a, b), 1.0)

def duel(ax, hp_a, st_a, hp_b, st_b, rounds=20, log=False):
    a_hp, b_hp = hp_a, hp_b
    for r in range(1, rounds + 1):
        sa = random.choice(list(st_a)); sb = random.choice(list(st_b))
        # игрок бросает d20 + ось, враг тоже
        ra = random.randint(1,20) + ax
        rb = random.randint(1,20) + ax
        dmg_a = max(1, int((ra - 10) * 0.7 * mult(sa, sb)))
        dmg_b = max(1, int((rb - 10) * 0.7 * mult(sb, sa)))
        b_hp -= dmg_a; a_hp -= dmg_b
        if log: print(f"  р{r}: {sa} vs {sb} | игрок -{dmg_b} враг -{dmg_a}")
        if a_hp <= 0 or b_hp <= 0:
            return r, a_hp > 0
    return rounds, a_hp > b_hp

print("== 41.1 Длина боя (ось 8 vs ось 8, HP 60) ==")
lens, wins = [], 0
for _ in range(400):
    r, w = duel(8, 60, ["Меч","Копьё"], 60, ["Щит","Меч"])
    lens.append(r); wins += w
print(f"  среднее раундов {sum(lens)/len(lens):.1f}, винрейт {wins/400:.0%}")

print("\n== 41.2 Равные оси — стойки решают ==")
for sa, sb in (("Копьё","Меч"),("Меч","Щит"),("Щит","Копьё")):
    w = sum(duel(8,60,[sa],60,[sb])[1] for _ in range(200))
    print(f"  {sa} vs {sb}: {w/200:.0%}")

print("\n== 41.3 Число врагов vs мораль группы (4 спутника) ==")
for enemies in (1, 2, 3, 5):
    power = 4 + 1.0  # группа +45%
    odds = power / enemies
    print(f"  врагов {enemies}: соотношение {odds:.2f}, мораль "
          f"{'высокая' if odds>1.2 else 'ровная' if odds>0.8 else 'низкая (бегство)'}")

print("\n== 41.4 Тяга как стамина ==")
for тяга in (0, 40, 80, 100):
    eff = max(0.4, 1 - тяга/150)
    print(f"  Тяга {тяга:>3}: сила карт x{eff:.2f}")
