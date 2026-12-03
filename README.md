# Игра: механики → потом мир

Репозиторий содержит **только механику**. Никакого сюжета, лора и расписанных рас — по решению: сначала работающие числа, затем оболочка.

## **Полный план для создания прототипа — один файл:** [`ПЛАН-ПРОТОТИП.md`](ПЛАН-ПРОТОТИП.md)

## Порядок работы

| # | Шаг | Файл |
|---|---|---|
| 0 | Порядок работы, зависимости | [`docs/00-steps.md`](docs/00-steps.md) |
| 1 | Ядро забега | [`docs/01-core-loop.md`](docs/01-core-loop.md) |
| 2 | Единая единица Q | [`docs/02-unit.md`](docs/02-unit.md) |
| 3 | Рост внутри забега | [`docs/03-growth.md`](docs/03-growth.md) |
| 4 | Конец забега и наследование | [`docs/04-lineage.md`](docs/04-lineage.md) |
| 4-б | Кампания: обучение → регрессии → слепые | [`docs/04b-campaign.md`](docs/04b-campaign.md) |
| 5 | Пул архетипов (механика) | [`docs/05-race-pool.md`](docs/05-race-pool.md) |
| 5-б | Входы в забег (регрессия, исекай, ребёнок, призыв) | [`docs/05b-entries.md`](docs/05b-entries.md) |
| 5-в | Расы (архетипы), душа, хаб, выбор из 3 | [`docs/05c-archetypes.md`](docs/05c-archetypes.md) |
| 6 | Предок как механика | [`docs/06-ancestor.md`](docs/06-ancestor.md) |
| 7 | Подчинение, наём, призыв | [`docs/07-subjugation.md`](docs/07-subjugation.md) |
| 8 | Социум и связи | [`docs/08-social.md`](docs/08-social.md), [`docs/27-social-life.md`](docs/27-social-life.md) |
| 9 | Случайность | [`docs/09-random.md`](docs/09-random.md) |
| 9-б | Находки: применить сейчас или нести | [`docs/09b-finds.md`](docs/09b-finds.md) |
| 10 | Мета новых забегов | [`docs/10-new-runs.md`](docs/10-new-runs.md) |
| 10-б | Хард-режим: одна жизнь (опция и эндгейм) | [`docs/10b-hardmode.md`](docs/10b-hardmode.md) |
| 11 | Баланс и тесты | [`docs/11-balance.md`](docs/11-balance.md) |
| 12 | Мир: расы, лор, подтипы, отношение | ✅ [`docs/12-races-lore.md`](docs/12-races-lore.md) |
| 12-б | Кровь гнезда (гоблины) и статус семьи (люди) | ✅ [`docs/12b-blood-and-status.md`](docs/12b-blood-and-status.md) |
| 13 | Уникальные механики наследования у всех 16 рас | ✅ [`docs/13-race-mechanics.md`](docs/13-race-mechanics.md) |
| 14 | Бесконечное усиление (песочница) + симулятор | ✅ [`docs/14-endless.md`](docs/14-endless.md), [`tools/sim_growth.py`](tools/sim_growth.py) |
| 15 | Фертильность и профили роста рас + симулятор | ✅ [`docs/15-fertility-growth.md`](docs/15-fertility-growth.md), [`tools/sim_races.py`](tools/sim_races.py) |
| 16 | Профессии: посвящение жизни, тиры, капстоуны | ✅ [`docs/16-craft-paths.md`](docs/16-craft-paths.md) |
| 17 | Драконы и дракониты | ✅ [`docs/17-dragons.md`](docs/17-dragons.md) |
| 18 | Призыв, приручение, подчинение, существа | ✅ [`docs/18-summoning.md`](docs/18-summoning.md) |
| 19 | Ремесло: предметы, книги, эликсиры, усиление себя | ✅ [`docs/19-crafting.md`](docs/19-crafting.md) |
| 20 | **Синергия + аудит чисел** (свод) | ✅ [`docs/20-synergy.md`](docs/20-synergy.md) |
| 21 | Мир: три континента как три сложности | ✅ [`docs/21-world.md`](docs/21-world.md) |
| 22 | Предыстория: кем ты был в реальном мире | ✅ [`docs/22-backstory.md`](docs/22-backstory.md) |
| 23 | Боги: мета-прокачка от поступков, злой путь | ✅ [`docs/23-gods.md`](docs/23-gods.md) |
| 24 | Опросник жизни: 10 этапов до первого забега | ✅ [`docs/24-lifepath.md`](docs/24-lifepath.md) |
| 25 | Душа с нуля, политеизм, постоянные баффы | ✅ [`docs/25-pantheon-boost.md`](docs/25-pantheon-boost.md) |
| 26 | **Разрыв**: мета, которая ломает баланс | ✅ [`docs/26-break.md`](docs/26-break.md) |
| 27 | **Соцжизнь**: связи, хаб, диалоги, гарем, Двор | ✅ [`docs/27-social-life.md`](docs/27-social-life.md) |
| 28 | **Гарем без капа**, эволюция, зачарование, договоры | ✅ [`docs/28-harem-evolution.md`](docs/28-harem-evolution.md) |
| 29 | **Матрица взаимодействий**: 4 замка, 24 действия | ✅ [`docs/29-access-matrix.md`](docs/29-access-matrix.md) |
| 30 | **Стартовый ключ расы**: 4 ступени, слепое пятно | ✅ [`docs/30-race-start-key.md`](docs/30-race-start-key.md) |
| 31 | **Вампир, оборотень, гуль, скелет, слизь** | ✅ [`docs/31-undead-races.md`](docs/31-undead-races.md) |
| 32 | **Скрытность, мимикрия, шпионаж, саботаж, восстание** | ✅ [`docs/32-covert-ops.md`](docs/32-covert-ops.md) |
| 33 | **Города**: состав, ворота, подходы | ✅ [`docs/33-cities.md`](docs/33-cities.md) |
| 34 | **Отыгровки I**: гоблин, слизь, оборотень | ✅ [`docs/34-playthroughs-1.md`](docs/34-playthroughs-1.md) |
| 35 | **Отыгровки II**: скелет, вампир, человек, полурослик | ✅ [`docs/35-playthroughs-2.md`](docs/35-playthroughs-2.md) |
| 36 | **Отыгровки III**: дварф, эльф, тролль, метис | ✅ [`docs/36-playthroughs-3.md`](docs/36-playthroughs-3.md) |
| 37 | **Миф мира**: 6 эпох, пирамида Маслоу, конца нет | ✅ [`docs/37-myth.md`](docs/37-myth.md) |
| 38 | **География**: 11 регионов, 19 городов, 24 подземелья | ✅ [`docs/38-continents.md`](docs/38-continents.md) |
| 39 | **Фракции, споры, события, летопись** | ✅ [`docs/39-factions-events.md`](docs/39-factions-events.md) |
| 40 | **Геймплей: три забега подряд** (человек → слизь) | ✅ [`docs/40-session-demo.md`](docs/40-session-demo.md) |
| 41 | **Бой и мини-игры**: стойки, интенты, ковка, торг, суд | ✅ [`docs/41-combat-minigames.md`](docs/41-combat-minigames.md) |
| 42 | **Королевство**: постройки, армия, осады, знамя | ✅ [`docs/42-kingdom-war.md`](docs/42-kingdom-war.md) |
| 43 | **Универсальные мини-игры**: 21 штука на всё | ✅ [`docs/43-universal-minigames.md`](docs/43-universal-minigames.md) |
| 44 | **Древо Знания**: смешивание материи, глубина 6 | ✅ [`docs/44-knowledge-tree.md`](docs/44-knowledge-tree.md) |
| 45 | **Час игры**: экраны, инвентарь, скиллы, ритм | ✅ [`docs/45-hour-of-play.md`](docs/45-hour-of-play.md) |
| 46 | **Ремесло как мысль**: сплав, чертёж, 5 зон рун | ✅ [`docs/46-craft-as-thought.md`](docs/46-craft-as-thought.md) |
| 47 | **Законы мира**: 8 законов, 3 уровня, 84 комбинации | ✅ [`docs/47-laws.md`](docs/47-laws.md) |
| 48 | **Час первый**: полное прохождение с диалогами | ✅ [`docs/48-first-hour.md`](docs/48-first-hour.md) |
| 49 | **Живой мир**: NPC без игрока, арены, пути ремесла | ✅ [`docs/49-living-npc.md`](docs/49-living-npc.md) |
| 50 | **Типы игроков, ритм, «вау»** | ✅ [`docs/50-types-and-pacing.md`](docs/50-types-and-pacing.md) |
| 51 | **Карточный забег**: колода, энергия, 6 школ | ✅ [`docs/51-card-run.md`](docs/51-card-run.md) |
| 52 | **Сцены в духе BG3**: 6 решений на проблему | ✅ [`docs/52-bg3-scenes.md`](docs/52-bg3-scenes.md) |
| 53 | **Единый интерфейс**: 7 карточных столов | ✅ [`docs/53-unified-ui.md`](docs/53-unified-ui.md) |
| 54 | **Мотивация**: 8 источников, 6 добавок, кривая 43→69 | ✅ [`docs/54-motivation.md`](docs/54-motivation.md) |
| 55 | **20 мифов, апокрифы, живой миф** | ✅ [`docs/55-myths-more.md`](docs/55-myths-more.md) |
| 56 | **Альфа-срез**: 74 единицы, 5.5 недель, 3 забега демо | ✅ [`docs/56-alpha.md`](docs/56-alpha.md) |
| 57 | **Вертикальный срез**: 14 систем по разу, 15.5 дней | ✅ [`docs/57-vertical-slice.md`](docs/57-vertical-slice.md) |
| 58 | **Забег 1 обучающий**: 12 атактов, сценарий | ✅ [`docs/58-run1-tutorial.md`](docs/58-run1-tutorial.md) |
| 59 | **Корпус лора**: книги, письма, песни, диалоги | ✅ [`docs/59-lore-corpus.md`](docs/59-lore-corpus.md) |
| 60 | **Лор в предметах**: 3 детали на комнату, 1 «неправильная» | ✅ [`docs/60-lore-in-objects.md`](docs/60-lore-in-objects.md) |
| 61 | **Уникальность по факту**: Тяга питает 5 систем | ✅ [`docs/61-uniqueness.md`](docs/61-uniqueness.md) |
| 62 | **Песочница в пользу героя**: без минусов, рост по возрасту | ✅ [`docs/62-sandbox-growth.md`](docs/62-sandbox-growth.md) |
| 63 | **Отмена карт**: все действия видны всегда | ✅ [`docs/63-no-cards.md`](docs/63-no-cards.md) |
| 64 | **Референсы**: 10 игр, 10 манги, 10 фильмов | ✅ [`docs/64-references.md`](docs/64-references.md) |
| 65 | **«Сделка» — двигатель сюжета**: 5 слотов, 10 сделок | ✅ [`docs/65-deal-engine.md`](docs/65-deal-engine.md) |
| 66 | **Majesty и BG3**: косвенное управление, 6 решений, анализ | ✅ [`docs/66-majesty-bg3.md`](docs/66-majesty-bg3.md) |
| — | Симуляторы | [`tools/sim_econ.py`](tools/sim_econ.py), [`tools/sim_synergy.py`](tools/sim_synergy.py), [`tools/sim_faith.py`](tools/sim_faith.py), [`tools/sim_lifepath.py`](tools/sim_lifepath.py), [`tools/sim_pantheon.py`](tools/sim_pantheon.py), [`tools/sim_break.py`](tools/sim_break.py), [`tools/sim_relations.py`](tools/sim_relations.py), [`tools/sim_harem.py`](tools/sim_harem.py), [`tools/sim_access.py`](tools/sim_access.py), [`tools/sim_startkey.py`](tools/sim_startkey.py), [`tools/sim_undead_races.py`](tools/sim_undead_races.py), [`tools/sim_stealth.py`](tools/sim_stealth.py), [`tools/sim_cities.py`](tools/sim_cities.py), [`tools/sim_world.py`](tools/sim_world.py), [`tools/sim_combat.py`](tools/sim_combat.py), [`tools/sim_war.py`](tools/sim_war.py), [`tools/sim_minigames.py`](tools/sim_minigames.py), [`tools/sim_knowledge.py`](tools/sim_knowledge.py), [`tools/sim_session.py`](tools/sim_session.py), [`tools/sim_craft_laws.py`](tools/sim_craft_laws.py), [`tools/sim_life_first.py`](tools/sim_life_first.py), [`tools/sim_deck.py`](tools/sim_deck.py), [`tools/sim_ui.py`](tools/sim_ui.py), [`tools/sim_motivation.py`](tools/sim_motivation.py), [`tools/sim_lore_growth.py`](tools/sim_lore_growth.py), [`tools/sim_alpha.py`](tools/sim_alpha.py), [`tools/sim_vertical.py`](tools/sim_vertical.py), [`tools/sim_tutorial.py`](tools/sim_tutorial.py), [`tools/sim_lore_show.py`](tools/sim_lore_show.py), [`tools/sim_sandbox.py`](tools/sim_sandbox.py), [`tools/sim_nocards.py`](tools/sim_nocards.py), [`tools/sim_deal_engine.py`](tools/sim_deal_engine.py), [`tools/sim_indirect.py`](tools/sim_indirect.py), [`tools/sim_growth.py`](tools/sim_growth.py), [`tools/sim_races.py`](tools/sim_races.py) |
| 13 | Контент забегов | ⛔ позже |
| 14 | Прототип | ⛔ позже |

## Правило

Механика = **формула + числовой пример + цена + чек-лист**. Если чего-то из этого нет — шаг не готов.

## Дальше

1. Проверить шаги 1–11 на числах (симулятор).
2. Только после этого — шаг 12: мир, названия, расы, сюжет.
