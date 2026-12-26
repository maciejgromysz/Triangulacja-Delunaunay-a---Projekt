from functools import cmp_to_key
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from bitalg.tests.test1 import Test
from bitalg.visualizer.main import Visualizer

def det(point0, point1, point2):
    vector_1 = (point1[0] - point0[0], point1[1] - point0[1])
    vector_2 = (point2[0] - point0[0], point2[1] - point0[1])

    return vector_1[0]*vector_2[1] - vector_2[0]*vector_1[1]

def cmp(point1, point2, point0):
    D = det(point0, point1, point2)

    if D > 0:
        return -1

    if D < 0:
        return 1
    #w przypadku gdy D == 0 - punkty maja ten sam kat, jako 'wiekszy' traktujemy ten ktory
    #jest dalej od point0
    dist1 = (point1[0] - point0[0])**2 + (point1[1] - point0[1])**2 
    dist2 = (point2[0] - point0[0])**2 + (point2[1] - point0[1])**2
    #nie pierwiastkujemy bo to zbedna komplikacja, a sens ten sam
    if dist1 > dist2:
        return 1
    if dist1 < dist2:
        return -1
    return 0

def graham(all_points):
    #znajdowanie punktu o najmniejszej wspolrzedniej y i najmniejszej x:
    point0 = min(all_points, key=lambda p: (p[1], p[0]))
    points = []#punkty posortowane wzgledem kata polarnego z wylaczeniem punktu point0
    otoczka = [point0]#stos, ktory koncowo zawierac bedzie punkty nalezace do otoczki
    for point in all_points:
        if point != point0:
            points.append(point)
    points.sort(key = cmp_to_key(lambda p1, p2: cmp(p1, p2, point0)))
    
    for point in points:
        while len(otoczka) >= 2 and det(otoczka[-2], otoczka[-1], point) <= 0:
            otoczka.pop()

        otoczka.append(point)
    return otoczka
print(graham(all_points = [
        (1, 1),  # A
        (5, 1),  # B
        (7, 3),  # C
        (5, 3),  # D
        (6, 6),  # E
        (3, 7),  # F
        (2, 4),  # G
        (3, 3)   # H
    ]))
