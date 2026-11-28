"""Профили роста рас: фертильность vs долголетие (шаг 15).
P(g) = P(g-1)*carry + intra        (накопление внутри линии)
вымирание: процесс Гальтона-Ватсона, m = детей * выживаемость
"""
import math

RACES = {
    # name: lifespan, gen_years, children, child_survival, carry, intra, tempo
    "Человек":    (80,   25, 3.0, 0.70, 0.35, 1.00, 1.00),
    "Дварф":      (300,  60, 2.0, 0.75, 0.70, 1.10, 0.80),
    "Гоблин":     (35,   12, 6.0, 0.50, 0.55, 0.55, 2.20),
    "Полурослик": (100,  25, 4.0, 0.70, 0.45, 0.85, 0.90),
    "Эльф":       (1000, 250, 1.3, 0.85, 0.92, 0.50, 0.55),
    "Тролль":     (500,  80, 1.5, 0.50, 0.80, 0.75, 0.60),
}

def curve(carry, intra, gens=25):
    p, out = 1.0, []
    for _ in range(gens):
        p = p * carry + intra
        out.append(p)
    return out

def extinction(m):
    """вероятность вымирания линии (Гальтон-Ватсон, пуассон)."""
    if m <= 1: return 1.0
    e = 0.5
    for _ in range(200):
        e = math.exp(m * (e - 1))
    return e

print(f"{'раса':12}{'срок':>6}{'пок.лет':>8}{'детей':>7}{'m':>6}{'потолок':>9}"
      f"{'вымир.линии':>12}{'до x2':>7}")
curves = {}
for name, (life, gy, ch, cs, carry, intra, tempo) in RACES.items():
    c = curve(carry, intra); curves[name] = c
    m = ch * cs
    ss = intra / (1 - carry)
    g2 = next((i for i, v in enumerate(c, 1) if v >= 2.0), None)
    print(f"{name:12}{life:6}{gy:8}{ch:7.1f}{m:6.2f}{ss:9.2f}{extinction(m)*100:11.0f}%{str(g2):>7}")

print("\n== кривые: сила линии по поколениям ==")
print("gen " + "".join(f"{n[:9]:>10}" for n in RACES))
for g in range(20):
    print(f"{g+1:3} " + "".join(f"{curves[n][g]:10.2f}" for n in RACES))

print("\n== точка обгона (эльф vs человек) ==")
for g in range(25):
    if curves["Эльф"][g] > curves["Человек"][g]:
        print(f"  эльф обгоняет человека на поколении {g+1}: "
              f"{curves['Эльф'][g]:.2f} vs {curves['Человек'][g]:.2f}")
        break

print("\n== сколько поколений до силы 3.0 ==")
for n, c in curves.items():
    g = next((i for i, v in enumerate(c, 1) if v >= 3.0), None)
    print(f"  {n:12} {'—' if g is None else g}")

print("\n== суммарная вероятность потерять линию ==")
for name, (life, gy, ch, cs, carry, intra, tempo) in RACES.items():
    e = extinction(ch * cs)
    for n in (5, 10, 20):
        pass
    print(f"  {name:12} за 5 нитей {1-(1-e)**5:4.0%} | за 10 {1-(1-e)**10:4.0%} | за 20 {1-(1-e)**20:4.0%}")
