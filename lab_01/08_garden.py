#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# В саду сорвали цветы
garden = ('ромашка', 'роза', 'одуванчик', 'ромашка', 'гладиолус', 'подсолнух', 'роза', )

# На лугу сорвали цветы
meadow = ('клевер', 'одуванчик', 'ромашка', 'клевер', 'мак', 'одуванчик', 'ромашка', )

# В лесу сорвали цветы — третья категория
forest = ('ландыш', 'фиалка', 'ромашка', 'одуванчик', 'подсолнух')

# Создайте множество цветов, произрастающих в саду и на лугу

# Выведите на консоль все виды цветов

# Выведите на консоль те, которые растут и там и там

# Выведите на консоль те, которые растут в саду, но не растут на лугу

# Выведите на консоль те, которые растут на лугу, но не растут в саду


def flower_groups(garden_tuple, meadow_tuple, forest_tuple):
    """Составляю множества цветов по саду, лугу и лесу."""
    garden_set = set(garden_tuple)
    meadow_set = set(meadow_tuple)
    forest_set = set(forest_tuple)
    every_kind = garden_set | meadow_set | forest_set
    common = garden_set & meadow_set & forest_set
    only_garden = garden_set - meadow_set - forest_set
    only_meadow = meadow_set - garden_set - forest_set
    only_forest = forest_set - garden_set - meadow_set
    garden_meadow = garden_set & meadow_set
    garden_forest = garden_set & forest_set
    meadow_forest = meadow_set & forest_set
    return (
        garden_set, meadow_set, forest_set, every_kind, common,
        only_garden, only_meadow, only_forest,
        garden_meadow, garden_forest, meadow_forest,
    )


def run():
    """Печатаю группы цветов по трём категориям."""
    (
        garden_set, meadow_set, forest_set, every_kind, common,
        only_garden, only_meadow, only_forest,
        garden_meadow, garden_forest, meadow_forest,
    ) = flower_groups(garden, meadow, forest)
    print('Все виды:', every_kind)
    print('Общие для всех трёх:', common)
    print('Только в саду:', only_garden)
    print('Только на лугу:', only_meadow)
    print('Только в лесу:', only_forest)
    print('Сад и луг:', garden_meadow)
    print('Сад и лес:', garden_forest)
    print('Луг и лес:', meadow_forest)


if __name__ == '__main__':
    run()
