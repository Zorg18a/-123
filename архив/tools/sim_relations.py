"""27. Социальные связи: вечера, поддержание связей, гарем, хаб.
Проверяет: хватает ли 6 вечеров на забег; сколько связей держится;
за сколько забегов набирается гарем; сколько успеваешь в хабе за визит."""

RUN_DAYS = 30
EVENINGS_PER_RUN = 6          # бюджет внимания на забег (20% забега)

def attention(hearts):
    """вечеров за 30 дней, чтобы связь не истлела"""
    return max(1, 5 - hearts)

print("== 27.1 Поддержание связей (бюджет 6 вечеров) ==")
print(f"{'сердца':>7} {'вечеров/связь':>14} {'сколько держится':>18}")
for h in range(1, 7):
    a = attention(h)
    print(f"{h:>7} {a:>14} {EVENINGS_PER_RUN//a:>18}")

# рост до романа: +10 Доверие / +8 Интерес за вечер, старт 10/10
def growth(scenes_per_run, trust=5, interest=5, runs=15):
    log = []
    for r in range(1, runs + 1):
        trust = min(100, trust + 6 * scenes_per_run)
        interest = min(100, interest + 5 * scenes_per_run)
        if scenes_per_run < 1:
            trust = max(0, trust - 4); interest = max(0, interest - 4)
        # истлевание, если не хватает внимания
        log.append((r, trust, interest))
    return log

print("\n== 27.2 Когда наступает роман (40/40) ==")
for s in (2, 3):
    for r, t, i in growth(s):
        if t >= 40 and i >= 40:
            print(f"  {s} вечер(а)/забег на человека -> роман на забеге {r}")
            break

print("\n== 27.3 Гарем смертных (кап 3) ==")
# 2 вечера на нового человека в начале, потом поддержание
runs = 0
harem = []
while len(harem) < 3 and runs < 40:
    runs += 1
    # 6 вечеров: 2 вкладываем в нового, остальное — поддержание
    new = 2; rest = EVENINGS_PER_RUN - new
    need = sum(attention(h) for h in harem)
    if rest < need:
        print(f"  забег {runs}: не хватает внимания ({rest} < {need}) — новый роман отложен")
        new = 0; rest = EVENINGS_PER_RUN
    if new:
        harem.append(1)
    # сердца растут за вложенное внимание
    harem = [min(6, h + 1) for h in harem]
print(f"  3 романа набраны к забегу {runs}; сердца: {harem}")

print("\n== 27.4 Хаб: что влезает в 1 визит (3 вечера = 6 половин) ==")
items = [("аудиенция бога", 1.0), ("сцена с душой Круга", 0.5),
         ("глубокий разговор (2 полосы)", 1.0), ("подарок/услуга", 0.5),
         ("эрранда (отправка в мир)", 1.0), ("служебная ветка (ковальня/портал)", 1.0)]
budget = 3.0
for n in range(1, 6):
    pass
# жадный набор
plan, left = [], budget
for name, cost in items:
    if cost <= left:
        plan.append(name); left -= cost
print("  жадный план:", ", ".join(plan), f"| остаток {left}")

print("\n== 27.5 Ревность: боги vs смертные vs Круг ==")
for layer, cap, k in (("боги", 7, 15), ("Круг (хаб)", 5, 10), ("смертные", 3, 20)):
    for n in (2, 3, cap):
        print(f"  {layer}: {n} романов -> ревность {k*(n-1)}")

print("\n== 27.6 Цена соцзабега ==")
for e in (0, 2, 6):
    print(f"  {e} вечеров на связи -> опыт x{1 - 0.05*e:.2f}, риск x{1 + 0.03*e:.2f}")
