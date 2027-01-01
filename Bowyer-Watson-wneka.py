from bitalg.visualizer.main import Visualizer
import numpy as np

def in_circle(A, B, C, P):#sprawdzanie czy punkt nalezy do kola 
    ax, ay = A[0] - P[0], A[1] - P[1]
    bx, by = B[0] - P[0], B[1] - P[1]
    cx, cy = C[0] - P[0], C[1] - P[1]

    M = np.array([
        [ax, ay, ax**2 + ay**2],
        [bx, by, bx**2 + by**2],
        [cx, cy, cx**2 + cy**2]
    ])

    D = np.linalg.det(M)

    orientation = ((B[0] - A[0]) * (C[1] - A[1])
    - (B[1] - A[1]) * (C[0] - A[0]))

    if orientation > 0:
        return D > 1e-12
    else:
        return D < -1e-12

def initial_triangle(points):
    #wyliczenie wsp. takiego prostokata, ktory obejmuje cala chmure punktow 
    #stworzenie takiego trojkta, ktoy obejmuje powyzszy prostkat

    min_x = min(p[0] for p in points)
    max_x = max(p[0] for p in points)

    min_y = min(p[1] for p in points)
    max_y = max(p[1] for p in points)

    dx = max_x - min_x
    dy = max_y - min_y

    cx = (min_x + max_x) / 2
    cy = (min_y + max_y) / 2

    d = max(max_x - min_x, max_y - min_y, 1)

    A = (cx - 2*d, cy - d)
    B = (cx + 2*d, cy - d)
    C = (cx, cy + 2*d)

    return A, B, C

def find_bad_triangels_On(vertices, triangles, P):#wierzcholki, wszystkietrojkaty, akt. punkt
    output = []
    for triangle in triangles:#wyszukiwanie po kazdym trojkacie
        a, b, c = triangle

        if in_circle(vertices[a], vertices[b], vertices[c], P):
            output.append(triangle)
    return output


def bowyer_watson_wneka(points):
    vertices = list(points)

    A, B, C = initial_triangle(points)#duzy, poczatkowy trojkat

    vertices.append(A)
    vertices.append(B)
    vertices.append(C)
    #dodanie wierzcolkow poczatkowego trojkata do listy wierzcholkow
     
    n = len(points)

    triangles = [(n, n + 1, n + 2)]#poczatkowa triangulacja to jeden, poczatkowy trojkat

    for i in range(n):
        bad_triangles = find_bad_triangels_On(vertices, trles, vertices[i])

        edges_count = {}

        for a, b, c in bad_triangles:
            edges = [(a, b), (b, c), (c, a)]

            for u, v in edges:
                edge = tuple(sorted((u, v)))

                edges_count[edge] = edges_count.get(edge, 0) + 1
        boundary = [edge
        for edge, count in edges_count.items()
        if count == 1]
        for triangle in bad_triangles:#usuwamy zle trojkaty 
            triangles.remove(triangle)

        for a, b in boundary:#dodajemy nowe krawedzie
            triangles.append((a, b, i))

    triangles = [triangle
    for triangle in triangles
    if all(v < n for v in triangle)]

    return triangles

points = [(0, 0), (4, 0), (4, 4), (0, 4), (2, 2)]
print(bowyer_watson_wneka(points))