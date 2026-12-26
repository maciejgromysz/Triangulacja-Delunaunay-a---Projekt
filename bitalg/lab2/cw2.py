import matplotlib
matplotlib.use("MacOSX")
import random
import matplotlib.pyplot as plt
from bitalg.visualizer.main import Visualizer
import math
import numpy as np


def draw_points(points):
    vis = Visualizer()
    vis.add_point(points, s=30, color="green")
    vis.show()


# a) 100 losowych punktów z kwadratu [-100,100] x [-100,100]
def generate_uniform_points(left, right, n=100):
    points = []

    for _ in range(n):
        tmpX = random.uniform(left, right)
        tmpY = random.uniform(left, right)

        points.append([tmpX, tmpY])

    return points


# b) 100 losowych punktów na okręgu o środku O i promieniu R
def generate_circle_points(O, R, n=100):
    points = []

    for _ in range(n):
        fi = random.uniform(0, 2 * math.pi)

        tmpX = O[0] + R * math.cos(fi)
        tmpY = O[1] + R * math.sin(fi)

        points.append([tmpX, tmpY])

    return points


# c) 100 losowych punktów na bokach prostokąta
def generate_rectangle_points(left, right, bottom, top, n=100):
    points = []

    for _ in range(n):
        side = random.randint(0, 3)

        if side == 0:  # dolny bok
            x = random.uniform(left, right)
            y = bottom

        elif side == 1:  # prawy bok
            x = right
            y = random.uniform(bottom, top)

        elif side == 2:  # górny bok
            x = random.uniform(left, right)
            y = top

        else:  # lewy bok
            x = left
            y = random.uniform(bottom, top)

        points.append([x, y])

    return points


# d) Wierzchołki kwadratu + punkty na bokach i przekątnych
def generate_square_points():
    points = [
        [0.0, 0.0],
        [10.0, 0.0],
        [10.0, 10.0],
        [0.0, 10.0]
    ]

    # 25 punktów na boku leżącym na osi OX: y = 0
    for _ in range(25):
        x = random.uniform(0, 10)
        points.append([x, 0.0])

    # 25 punktów na boku leżącym na osi OY: x = 0
    for _ in range(25):
        y = random.uniform(0, 10)
        points.append([0.0, y])

    # 20 punktów na przekątnej y = x
    for _ in range(20):
        x = random.uniform(0, 10)
        points.append([x, x])

    # 20 punktów na przekątnej y = 10 - x
    for _ in range(20):
        x = random.uniform(0, 10)
        points.append([x, 10 - x])

    return points


# Generowanie zbiorów
pointsA = generate_uniform_points(-100, 100, 100)
pointsB = generate_circle_points((0, 0), 10, 100)
pointsC = generate_rectangle_points(-10, 10, -10, 10, 100)
pointsD = generate_square_points()

# Sprawdzenie liczby punktów
print("A:", len(pointsA))  # 100
print("B:", len(pointsB))  # 100
print("C:", len(pointsC))  # 100
print("D:", len(pointsD))  # 94

# Wizualizacja
draw_points(pointsA)
#draw_points(pointsB)
#draw_points(pointsC)
#draw_points(pointsD)