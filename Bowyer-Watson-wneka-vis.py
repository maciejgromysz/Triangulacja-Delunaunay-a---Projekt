from bitalg.visualizer.main import Visualizer
import numpy as np

epsilon = 1e-12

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
        return D > epsilon
    else:
        return D < -epsilon

def initial_triangle(points):
    #wyliczenie wsp. takiego prostokata, ktory obejmuje cala chmure punktow 
    #stworzenie takiego trojkta, ktoy obejmuje powyzszy prostkat

    min_x = min(p[0] for p in points)
    max_x = max(p[0] for p in points)

    min_y = min(p[1] for p in points)
    max_y = max(p[1] for p in points)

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

def draw_current_triangulation(vis, vertices, triangles, n):
    figures = []
    drawn_edges = set()

    for a, b, c in triangles:
        # nie rysujemy trojkatow z wierzcholkami pomocniczymi
        if not (a < n and b < n and c < n):
            continue

        edges = [(a, b), (b, c), (c, a)]

        for u, v in edges:
            edge = tuple(sorted((u, v)))
            if edge not in drawn_edges:
                drawn_edges.add(edge)
                fig = vis.add_line_segment((vertices[u], vertices[v]), color="blue")
                figures.append(fig)

    return figures

def bowyer_watson_wneka(points, vis=None):
    vertices = list(points)

    A, B, C = initial_triangle(points)#duzy, poczatkowy trojkat

    vertices.append(A)
    vertices.append(B)
    vertices.append(C)
    #dodanie wierzcolkow poczatkowego trojkata do listy wierzcholkow
     
    n = len(points)

    triangles = [(n, n + 1, n + 2)]#poczatkowa triangulacja to jeden, poczatkowy trojkat

    triangulation_figures = []
    current_point_figure = None

    # pierwsza klatka
    if vis is not None:
        triangulation_figures = draw_current_triangulation(vis, vertices, triangles, n)

    for i in range(n):
        if vis is not None:
            if current_point_figure is not None:
                vis.remove_figure(current_point_figure)
            current_point_figure = vis.add_point([vertices[i]], color="red", s=80)

        bad_triangles = find_bad_triangels_On(vertices, triangles, vertices[i])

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

        if vis is not None:
            for fig in triangulation_figures:
                vis.remove_figure(fig)

            triangulation_figures = draw_current_triangulation(vis, vertices, triangles, n)

    triangles = [triangle
    for triangle in triangles
    if all(v < n for v in triangle)]

    if vis is not None:
        if current_point_figure is not None:
            vis.remove_figure(current_point_figure)

        for fig in triangulation_figures:
            vis.remove_figure(fig)

        triangulation_figures = draw_current_triangulation(vis, vertices, triangles, n)

    return triangles



points = [
    (1.2, 1.5), (3.4, 1.1), (5.8, 1.7), (8.2, 1.2),
    (10.5, 2.4), (13.1, 1.5), (15.8, 2.1), (18.2, 1.3)
]
vis = Visualizer()
vis.axis_equal()

# wszystkie punkty stale widoczne
vis.add_point(points, color="black", s=40)

triangles = bowyer_watson_wneka(points, vis)

print(triangles)

# animacja
vis.show_gif(interval=10)

# albo zapis:
# vis.save_gif("bowyer_watson_animacja", interval=500)