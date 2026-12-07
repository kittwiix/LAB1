#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

# Есть значение радиуса круга
radius = 42

# Выведите на консоль значение площади этого круга с точностью до 4-х знаков после запятой


pi = 3.1415926


def circle_square(r, pi_value):
    """Считаю площадь круга по радиусу."""
    return pi_value * r ** 2


# Далее, пусть есть координаты точки
point_1 = (23, 34)
# где 23 - координата х, 34 - координата у

# Если точка point лежит внутри того самого круга [центр в начале координат (0, 0), radius = 42],
# то выведите на консоль True, Или False, если точка лежит вовне круга.


def point_is_inside(point, r):
    """Проверяю, лежит ли точка внутри круга."""
    x = point[0]
    y = point[1]
    from_center = (x ** 2 + y ** 2) ** 0.5
    return from_center < r


# Новая фигура: правильный шестиугольник с центром в (0, 0).
HEXAGON_RADIUS = 50
HEXAGON_VERTICES = tuple(
    (
        HEXAGON_RADIUS * math.cos(math.radians(60 * index)),
        HEXAGON_RADIUS * math.sin(math.radians(60 * index)),
    )
    for index in range(6)
)


def point_is_inside_hexagon(point, vertices=HEXAGON_VERTICES):
    """Проверяю точку внутри выпуклого шестиугольника."""
    x, y = point
    sides = []
    for index, (x1, y1) in enumerate(vertices):
        x2, y2 = vertices[(index + 1) % len(vertices)]
        sides.append((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1))
    return all(side >= 0 for side in sides) or all(side <= 0 for side in sides)


# Аналогично для другой точки
point_2 = (30, 30)

# Две новые точки для проверки обеих фигур
point_3 = (10, 10)
point_4 = (50, 50)
# Если точка point_2 лежит внутри круга (radius = 42), то выведите на консоль True,
# Или False, если точка лежит вовне круга.

# Пример вывода на консоль:
#
# 77777.7777
# False
# False


def run():
    """Печатаю площадь и проверяю все точки в круге и треугольнике."""
    print(round(circle_square(radius, pi), 4))
    for point in (point_1, point_2, point_3, point_4):
        print(
            f'{point}: круг={point_is_inside(point, radius)}, '
            f'шестиугольник={point_is_inside_hexagon(point)}'
        )


if __name__ == '__main__':
    run()
