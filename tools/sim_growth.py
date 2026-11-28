"""Симулятор роста рода (шаг 14: бесконечное усиление).
Проверяет: сколько поколений до порога черт при разных стратегиях.
Запуск: python3 tools/sim_growth.py
"""
import random

SEED = 11

def best_of(n, rng):
    return max(rng.gauss(0, 1) for _ in range(max(1, int(n))))

def run(gens=30, heirs=5, start_cap=12, expand=0.8, budget_per_gen=60,
        heir_cost=8, mortality=0.15, reserve=0):
    rng = random.Random(SEED)
    trait = 0.0
    log = []
    for g in range(1, gens + 1):
        alive = max(1, round(heirs * (1 - mortality)))
        afford = min(alive, int(budget_per_gen // heir_cost))
        gain = 0.55 * best_of(afford, rng) + 0.12
        cap = start_cap + reserve + expand * (g - 1)
        load = 0.75 * g + trait * 0.05
        over = max(0.0, load - cap)
        decay = 0.30 * over + 0.02 * (g - 1) ** 1.15
        trait = max(0.0, trait + gain - decay)
        log.append((g, afford, round(gain, 2), round(decay, 2), round(trait, 2), round(over, 2)))
    return log

def gens_to(threshold, **kw):
    for i, r in enumerate(run(60, **kw), 1):
        if r[4] >= threshold:
            return i
    return None

def show(title, log, every=1):
    print("==", title)
    print(" gen | heirs | gain | decay | trait | over")
    for r in log[::every]:
        print(" %3d | %5d | %4.2f | %5.2f | %5.2f | %4.2f" % r)
    print()

if __name__ == "__main__":
    show("A. 5 наследников, ёмкость растёт", run(30, 5))
    show("B. 12 наследников", run(30, 12), 2)
    show("C. 1 наследник", run(30, 1), 2)
    show("D. 5 наследников без расширения гнезда", run(30, 5, expand=0.0), 2)
    show("E. 5 наследников + запас ёмкости", run(30, 5, reserve=4), 2)

    print("Поколений до порога черт:")
    for th in (5, 10, 15, 20, 30):
        print("  trait>=%2d : 5 %s | 12 %s | 1 %s" % (
            th, gens_to(th, heirs=5), gens_to(th, heirs=12), gens_to(th, heirs=1)))
