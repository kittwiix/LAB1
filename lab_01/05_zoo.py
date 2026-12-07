#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Есть список животных в зоопарке
zoo = ['lion', 'kangaroo', 'elephant', 'monkey']

# Посадите медведя (bear) между львом и кенгуру
# и выведите список на консоль


# Добавьте птиц из списка birds в последние клетки зоопарка
birds = ['rooster', 'ostrich', 'lark']

# Новое животное, которое сажаем в середину списка
NEW_ANIMAL = 'tiger'
# и выведите список на консоль


# Уберите слона (elephant) из зоопарка
# и выведите список на консоль


# Выведите на консоль в какой клетке сидит лев (lion) и жаворонок (lark).
# Номера при выводе должны быть 1-индексированными (первая клетка - номер 1).


def copy_animals(source):
    """Делаю копию списка животных."""
    copied = []
    for item in source:
        copied.append(item)
    return copied


def place_animals(animals, extra_birds, new_animal=NEW_ANIMAL):
    """Сажаю медведя, птиц и новое животное в середину, убираю слона."""
    cages = copy_animals(animals)
    cages.insert(1, 'bear')
    for bird in extra_birds:
        cages.append(bird)
    cages.remove('elephant')
    cages.insert(len(cages) // 2, new_animal)
    return cages


def cage_of(animals, who):
    """Возвращаю номер клетки, где сидит животное."""
    number = 0
    for item in animals:
        number += 1
        if item == who:
            return number


def run():
    """Печатаю список и номера клеток."""
    cages = copy_animals(zoo)

    cages.insert(1, 'bear')
    print(cages)

    for bird in birds:
        cages.append(bird)
    print(cages)

    cages.remove('elephant')
    cages.insert(len(cages) // 2, NEW_ANIMAL)
    print(cages)

    print(f'Лев живёт в клетке {cage_of(cages, "lion")}')
    print(f'Жаворонок живёт в клетке {cage_of(cages, "lark")}')
    print(
        f'Тигр живёт в клетке {cage_of(cages, NEW_ANIMAL)} '
        f'(индекс {cages.index(NEW_ANIMAL)})'
    )


if __name__ == '__main__':
    run()
