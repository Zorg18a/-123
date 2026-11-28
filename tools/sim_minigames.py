"""43. Универсальные мини-игры: проверка, что они меняют цену, а не исход."""
import random, statistics
random.seed(3)

def roll(axis, dc=12):
    return random.randint(1,20) + axis >= dc

print("== 43.1 Базовый бросок без мини-игры ==")
for axis in (2, 6, 10, 14):
    ok = sum(roll(axis) for _ in range(20000)) / 20000
    print(f"  ось {axis:>2}: успех {ok:.0%}")

print("\n== 43.2 С мини-игрой ±30% (успех/частично/провал) ==")
for axis in (2, 6, 10, 14):
    vals = []
    for _ in range(20000):
        vals.append(random.randint(1,20) + axis)
    good = sum(1 for v in vals if v >= 12) / len(vals)
    part = sum(1 for v in vals if 8 <= v < 12) / len(vals)
    print(f"  ось {axis:>2}: полностью {good:.0%}, частично {part:.0%}, провал {1-good-part:.0%}")

print("\n== 43.3 Навык мини-игры (0-5) как модификатор ==")
for skill in range(6):
    bonus = (skill - 2) * 3      # -6..+9
    print(f"  навык {skill}: к броску {bonus:+d} ({bonus/20*100:+.0f} п.п.)")

print("\n== 43.4 Число попыток до результата (3 хода) ==")
for p in (0.3, 0.5, 0.7):
    # хотя бы одна победа за 3 хода
    at_least = 1 - (1-p)**3
    print(f"  шанс хода {p:.0%} -> хотя бы 1 успех {at_least:.0%}")

print("\n== 43.5 Выход всегда есть: цена отказа ==")
for stake in ("время", "Q", "репутация"):
    print(f"  отказ от мини-игры -> +1 {stake}, исход как при «частично»")

print("\n== 43.6 Проверка: мини-игра не отменяет статы ==")
random.seed(5)
for axis in (2, 12):
    with_game = 0
    for _ in range(5000):
        base = random.randint(1,20) + axis
        skill = random.randint(0,5)
        with_game += (base + (skill-2)*3) >= 12
    print(f"  ось {axis}: средний успех с игрой {with_game/5000:.0%} "
          f"(без неё {sum(roll(axis) for _ in range(5000))/5000:.0%})")
