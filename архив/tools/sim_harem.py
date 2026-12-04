"""28. Романы без капа: внимание как единственный предел.
Проверяет: сколько партнёров реально держится, как растёт ревность,
когда начинаются скандалы, что даёт прокачка сердец."""
import random, math

EVENINGS = 6           # бюджет внимания за забег
DVOR = 6               # бонус от ступени Двор

def cost(hearts):      # вечеров на поддержание одного партнёра
    if hearts >= 5:
        return 0          # «навсегда» — держится само
    return max(1, 5 - hearts)

def jealousy(n):       # сублинейно, иначе при 20 партнёрах абсурд
    return 0 if n < 2 else round(6 * (n - 1) ** 0.7)

print("== 28.1 Ревность без капа (сублинейная) ==")
print(f"{'партнёров':>10}{'ревность':>10}{'вечеров(серд.4)':>18}{'скандал/забег':>15}")
for n in (2, 3, 5, 8, 12, 20, 40):
    J = jealousy(n)
    ev = n * 1
    scand = min(0.9, max(0, (J - 40) / 100))
    print(f"{n:>10}{J:>10}{ev:>18}{scand:>15.0%}")

print("\n== 28.2 Потолок по вниманию, а не по правилу ==")
for label, budget in (("обычный", EVENINGS), ("Двор", EVENINGS + DVOR)):
    for h in (2, 4, 6):
        c = cost(h)
        held = "∞ (не истлевают)" if c == 0 else budget // c
        print(f"  {label} (вечеров {budget}), сердца {h} -> держится {held}")

print("\n== 28.3 Путь: сколько партнёров к забегу N ==")
runs, hearts, log = 0, [3], []
while runs < 40:
    runs += 1
    budget = EVENINGS
    budget -= sum(cost(h) for h in hearts)      # поддержание
    while budget >= 2:                          # 2 вечера = +1 сердце
        low = [i for i, h in enumerate(hearts) if h < 6]
        if low:
            i = min(low, key=lambda i: hearts[i]); hearts[i] += 1
        else:
            hearts.append(3)   # роман начинается с 3 сердец
        budget -= 2
    log.append((runs, len(hearts), round(jealousy(len(hearts))), budget))
for r, p, j, b in log:
    if r in (2, 4, 6, 8, 10, 14, 20, 30, 40):
        print(f"  забег {r:>2}: партнёров {p:>2}, ревность {j:>3}, свободных вечеров {b}")

print("\n== 28.4 Скандал: исход при ревности ==")
for J in (30, 50, 70, 90):
    p = min(0.9, max(0, (J - 40) / 100))
    print(f"  ревность {J:>3} -> скандал {p:.0%}: "
          f"уход {p*0.45:.0%}, сцена {p*0.35:.0%}, убийство {p*0.15:.0%}, тебя {p*0.05:.0%}")
