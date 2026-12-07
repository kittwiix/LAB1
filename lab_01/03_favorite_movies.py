#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Есть строка с перечислением фильмов

my_favorite_movies = 'Терминатор, Пятый элемент, Аватар, Чужие, Назад в будущее'

# Выведите на консоль с помощью индексации строки, последовательно:
#   первый фильм
#   последний
#   второй
#   второй с конца

# Запятая не должна выводиться. Переопределять my_favorite_movies нельзя.
# Использовать .split() или .find() или другие методы строки нельзя - пользуйтесь только срезами,
# как указано в задании!


def pick_four_titles(line):
    """Достаю четыре названия срезами строки."""
    first_title = line[0:10]
    last_title = line[42:]
    second_title = line[12:25]
    almost_last_title = line[35:40]
    return first_title, last_title, second_title, almost_last_title


def titles_in_reverse(titles):
    """Собираю названия в список и возвращаю в обратном порядке."""
    return list(titles)[::-1]


def run():
    """Печатаю названия фильмов и список в обратном порядке."""
    titles = pick_four_titles(my_favorite_movies)
    for title in titles:
        print(title)
    print('В обратном порядке:', titles_in_reverse(titles))


if __name__ == '__main__':
    run()
