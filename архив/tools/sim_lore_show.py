"""60. Лор в предметах: сколько деталей игрок реально замечает.
Правило: 3 детали на комнату, 1 «неправильная». Проверяем, что её видят."""

DETAILS_PER_ROOM = 3
WRONG_PER_ROOM = 1

def noticed(base, attention, repetition):
    """шанс заметить деталь: база + внимание (0-3) + повторы (0-2), убывающая отдача"""
    p = base + attention * 0.15 + repetition * 0.10
    return min(0.95, p)

print("== 60.1 Заметность деталей ==")
for att in (0, 1, 2, 3):
    row = []
    for rep in (0, 1, 2):
        row.append(f"{noticed(0.35, att, rep):.0%}")
    print(f"  внимание {att}: повтор 0/1/2 -> {' '.join(row)}")

print("\n== 60.2 Сколько деталей дойдёт за комнату ==")
for att, rep in ((0,0),(1,1),(2,1),(3,2)):
    p = noticed(0.35, att, rep)
    got = DETAILS_PER_ROOM * p
    print(f"  внимание {att}, повтор {rep}: {got:.1f} из {DETAILS_PER_ROOM} деталей, "
          f"«неправильная» {chr(171)+chr(1079)+chr(1072)+chr(1084)+chr(1077)+chr(1095)+chr(1077)+chr(1085)+chr(1072)+chr(187) if p >= 0.5 else chr(171)+chr(1087)+chr(1088)+chr(1086)+chr(1087)+chr(1091)+chr(1097)+chr(1077)+chr(1085)+chr(1072)+chr(187)}")

print("\n== 60.3 Перегруз: деталей на комнату ==")
for n in (1, 2, 3, 4, 6, 9):
    load = n / DETAILS_PER_ROOM
    print(f"  {n} деталей: нагрузка x{load:.1f} {'ок' if n <= 3 else 'шум — игрок перестаёт смотреть'}")

print("\n== 60.4 Сколько лора через предметы за забег ==")
rooms = 6
for att in (0, 1, 2, 3):
    total = rooms * DETAILS_PER_ROOM * noticed(0.35, att, 1)
    print(f"  внимание {att}: {total:.0f} деталей за забег (без текста)")

print("\n== 60.5 Баланс: текст vs предметы ==")
for share in (0.2, 0.5, 0.8):
    print(f"  {share:.0%} лора через предметы, {1-share:.0%} через текст — "
          f"{'показ' if share >= 0.5 else 'рассказ'}")
