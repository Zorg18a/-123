"""51. Карточный забег: колода, рука, энергия. Проверяет темп и разнообразие."""
import random
random.seed(21)

HAND = 5
ENERGY = 3          # базовая энергия (Тяга даёт модификатор)
CARDS_PER_ZONE = 3

def turns_to_kill(hp, dmg_per_card, cards_played):
    return max(1, -(-hp // (dmg_per_card * cards_played)))

print("== 51.1 Ходы на врага (энергия 3, 5 карт в руке) ==")
for hp in (20, 50, 90, 150):
    for dmg in (5, 8, 12):
        print(f"  HP {hp:>3}, карта {dmg:>2}: {turns_to_kill(hp, dmg, 3)} ходов")

print("\n== 51.2 Размер колоды по зонам ==")
deck = 12
for z in range(1, 6):
    print(f"  зона {z}: {deck} карт (+{CARDS_PER_ZONE} зона, −1 отдых)")
    deck += CARDS_PER_ZONE - 1
print(f"  финал забега: {deck} карт (цель 20-24 — не раздувать)")

print("\n== 51.3 Вероятность увидеть карту за забег ==")
for size in (12, 18, 24, 36):
    seen = 1 - (1 - HAND/size) ** 8   # 8 ходов
    print(f"  колода {size:>2}: карта в руке хотя бы раз за бой {seen:.0%}")

print("\n== 51.4 Энергия и Тяга ==")
for tyaga in (0, 30, 60, 90, 100):
    energy = 3 if tyaga < 50 else 2 if tyaga < 80 else 1
    print(f"  Тяга {tyaga:>3}: энергия {energy}")

print("\n== 51.5 Синергия: карт одной школы ==")
for n in range(1, 6):
    bonus = 0 if n < 3 else (n - 2) * 0.1
    print(f"  {n} карт школы: x{1+bonus:.1f}")

print("\n== 51.6 Сжигание карт (тонкая колода) ==")
for keep in (10, 14, 20, 30):
    avg_draw = HAND / keep
    print(f"  колода {keep:>2}: шанс на нужную карту за ход {avg_draw:.0%}")
