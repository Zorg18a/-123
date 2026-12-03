"""42. Постройка, армия, осады, королевство (в духе Mount & Blade / Bannerlord)."""

print("== 42.1 Стоимость построек и доход ==")
BUILD = [
    ("Частокол", 200, 0, 1.0),
    ("Каменная стена", 800, 0, 3.0),
    ("Башня", 600, 0, 2.0),
    ("Казарма", 500, 60, 1.5),
    ("Кузня", 400, 80, 1.0),
    ("Рынок", 300, 120, 1.0),
    ("Храм", 700, 40, 1.0),
    ("Мастерская осад", 900, 100, 2.5),
]
for n, cost, inc, def_ in BUILD:
    print(f"  {n:18} {cost:>5} Q  доход {inc:>4}  оборона x{def_}")

print("\n== 42.2 Сколько забегов копить на замок ==")
for income in (40, 100, 200):
    total = 0
    for r in range(1, 40):
        total += income
        if total >= 2600:
            print(f"  доход {income:>3} Q/забег -> каменный замок (2600) к забегу {r}")
            break

print("\n== 42.3 Осада: шанс ==")
def siege(attack, defend, supplies, days):
    # истощение защиты со временем
    eff_def = defend * max(0.3, 1 - days * 0.05)
    return min(0.95, (attack / (attack + eff_def)) * (0.7 + supplies * 0.1))
print(f"{'атака':>7}{'защита':>8}{'припас':>8}{'дней':>6}  шанс")
for a, d, s, dd in ((300, 500, 3, 10), (600, 500, 5, 10), (600, 500, 5, 25), (200, 800, 1, 5)):
    print(f"{a:>7}{d:>8}{s:>8}{dd:>6}  {siege(a,d,s,dd):.0%}")

print("\n== 42.4 Содержание армии ==")
for n in (10, 50, 200, 1000):
    pay = n * 0.5
    food = n * 0.3
    print(f"  {n:>4} воинов: плата {pay:>6.0f} Q, еда {food:>5.0f} Q, всего {pay+food:>6.0f} Q/забег")

print("\n== 42.5 Мораль армии ==")
def morale(pay_ratio, victories, losses):
    return max(0, min(100, 50 + pay_ratio*30 + victories*5 - losses*8))
for p, v, l in ((1.0, 2, 0), (0.7, 2, 1), (0.3, 0, 3)):
    print(f"  плата {p:.0%}, побед {v}, поражений {l} -> мораль {morale(p,v,l):.0f}")
