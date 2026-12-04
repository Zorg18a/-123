"""37-39. Мир как песочница: фракции, события, подземелья, мифы.
Проверяет: не съедает ли одна фракция мир, хватает ли событий,
растёт ли добыча подземелий вместе с Q-бюджетом, раскрываются ли мифы."""

import random, math
random.seed(7)

# --- фракции: сила, аппетит (желание), терпение
FACTIONS = {
    "Корона Вельда":      (60, 0.55, 0.30),
    "Гильдии Аркана":     (55, 0.70, 0.45),
    "Дома Бездны":        (45, 0.85, 0.20),
    "Древо (эльфы)":      (50, 0.10, 0.90),
    "Гнездо (гоблины)":   (35, 0.60, 0.10),
    "Культы Света":       (40, 0.35, 0.60),
    "Культы Тьмы":        (40, 0.45, 0.35),
}

print("== 39.1 Баланс сил за 90 забегов ==")
power = {k: v[0] for k, v in FACTIONS.items()}
log = []
for run in range(1, 91):
    for k, (p, app, pat) in FACTIONS.items():
        power[k] += app * 0.6 + random.uniform(-1, 1)
    # конфликт: две сильнейшие дерутся
    top = sorted(power, key=power.get, reverse=True)[:2]
    # победитель забирает долю, оба теряют на войне
    gain = min(power[top[1]] * 0.08, 4)
    power[top[0]] += gain - 2
    power[top[1]] -= gain + 2
    # гегемония > 28% вызывает коалицию против лидера
    s_total = sum(power.values())
    lead = max(power, key=power.get)
    if power[lead] / s_total > 0.28:
        power[lead] *= 0.80
        for k in power:
            if k != lead:
                power[k] += 1.5
    if run in (10, 30, 60, 90):
        log.append((run, dict(power)))
for run, p in log:
    s = sum(p.values())
    shares = {k: v / s for k, v in p.items()}
    top = max(shares, key=shares.get)
    print(f"  забег {run:>2}: сильнейшая {top:18} {shares[top]:.0%}  "
          f"мин {min(shares.values()):.0%}  разброс {max(shares.values())-min(shares.values()):.2f}")

print("\n== 39.2 Частота событий ==")
for kind, w in (("быт", 50), ("фракция", 20), ("бог", 12), ("спор", 9), ("миф", 5), ("катастрофа", 2), ("чудо", 2)):
    print(f"  {kind:12} {w/100*2.5:4.2f} события/забег")

print("\n== 38.3 Добыча подземелий vs бюджет Q ==")
def q_budget(run): return 120 + 30 * run
for tier in (1, 3, 5, 7, 9):
    loot = 40 * tier ** 1.3
    print(f"  тир {tier}: добыча ~{loot:5.0f} Q  (забег {tier*6:>2}: бюджет {q_budget(tier*6):>5})")
print("  отношение добыча/бюджет на своём забеге:")
for tier in (1, 3, 5, 7, 9):
    r = tier * 6
    print(f"    тир {tier}: {40*tier**1.3/q_budget(r):.0%}")

print("\n== 37.4 Мифы: 12 мифов x 3 версии ==")
myths = 12
print(f"  всего версий: {myths*3}")
for per_run in (0.6, 1.0, 1.6):
    runs = myths * 3 / per_run
    print(f"  раскрытий {per_run}/забег -> все версии за {runs:.0f} забегов")

print("\n== 37.5 Противоречие: версии несовместимы ==")
for m in range(1, 4):
    print(f"  миф {m}: 3 версии, истинна 1, но любая даёт бонус — выбор игрока = реиграбельность")
