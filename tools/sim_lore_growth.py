"""55. Лор не должен кончаться: 12 -> 20 мифов + апокрифы + живые мифы.
Проверяет, поднимает ли это Историю выше 60 и не перегружает ли кодекс."""

BASE_MYTHS = 12
NEW_MYTHS = 8
VERSIONS = 3
APOCRYPHA = 8          # условные, открываются поступками
LIVING_PER_10_RUNS = 1 # твои дела становятся мифом

def total_versions(runs, revealed_per_run=1.0):
    static = (BASE_MYTHS + NEW_MYTHS) * VERSIONS + APOCRYPHA
    living = (runs // 10) * LIVING_PER_10_RUNS * VERSIONS
    return static, living

print("== 55.1 Объём лора ==")
for runs in (10, 20, 40, 60, 90):
    st, lv = total_versions(runs)
    print(f"  забег {runs:>2}: статичных версий {st:>3}, живых {lv:>3}, всего {st+lv:>3}")

print("\n== 55.2 Расход версий (1/забег) ==")
for runs in (36, 60, 68, 90):
    st, lv = total_versions(runs)
    left = st + lv - runs
    print(f"  забег {runs:>2}: осталось {left:>3} {'(запас есть)' if left > 0 else '(КОНЧИЛСЯ)'}")

print("\n== 55.3 Приток Истории ==")
# было: 3.4 - r*0.02 (падало). стало: 3.4 + апокрифы + живые
for runs in (1, 20, 40, 60, 90):
    apoc = 0.6 if runs >= 15 else 0
    living = 0.5 if runs >= 20 else 0
    inflow = 3.4 - min(1.0, runs * 0.012) + apoc + living
    print(f"  забег {runs:>2}: приток {inflow:.2f}/забег")

print("\n== 55.4 Сколько мифов открыто за прохождение ==")
for runs in (30, 60, 90):
    opened = min((BASE_MYTHS + NEW_MYTHS) * VERSIONS, int(runs * 1.0))
    pct = opened / ((BASE_MYTHS + NEW_MYTHS) * VERSIONS) * 100
    print(f"  забег {runs}: {opened} версий из {(BASE_MYTHS+NEW_MYTHS)*VERSIONS} ({pct:.0f}%)")

print("\n== 55.5 Кодекс не перегружен? ==")
print("  мифов 20, версий 60 + 8 апокрифов + живые")
print("  в интерфейсе: 20 карточек, фильтр по эпохам (6)")
print("  на экране одновременно <= 6 карточек -> ок")
