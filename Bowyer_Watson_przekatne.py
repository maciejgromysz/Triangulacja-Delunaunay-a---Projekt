import math, time

EPS = 1e-12

def initial_triangle(points):
    """
    wyliczenie wsp. takiego prostokata, ktory obejmuje cala chmure punktow
    stworzenie takiego trojkta, ktoy obejmuje powyzszy prostkat
    """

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

def orient(a, b, c):
    """orientacja c wzgledem odc ab"""
    pos = a[0] * b[1] + b[0] * c[1] + c[0] * a[1]
    neg = a[1] * b[0] + b[1] * c[0] + c[1] * a[0]
    return pos - neg

def is_ccw(a, b, c, eps=EPS):
    """configures 3 points in ccw order"""
    return orient(a, b, c) > -eps

def is_inside(vertices, triangle, point, eps=EPS):
    """
    funkcja informuje czy punkt się zawiera, a jesli nie
    wskazuje w ktora strone nalezy szukac (indeks w tablicy neighbours)"""
    for i in range(3):
        a = vertices[triangle[i]]
        b = vertices[triangle[(i+1)%3]]
        if orient(a, b, vertices[point]) < -eps:
            return False, (i+2)%3

    return True, None
def find_triangle_walk(vertices, triangles, active_triangles, neighbours, point, starting=None):
    """
    funkcja sprawdza czy dany punkt znajduje sie wewnątrz trojkata
    jesli nie to przeskakuje do sasiadującego trójkąta który znajduje się
    po tej samej stronie tórjkąta co znajduje sie szukany punkt i sprawdza dalej
    """
    #przesukiwanie od tyłu aby uniknąc wielu nieaktywnych trojkatow
    if starting is None:
        i = len(triangles)-1
        while not active_triangles[i]:
            i -= 1
        triangle = triangles[i]
        triangle_idx = i
    else:
        triangle = triangles[starting]
        triangle_idx = starting
    found = False
    while not found:
        res, neighbour = is_inside(vertices, triangle, point)
        if res:
            return triangle_idx
        triangle_idx = neighbours[triangle_idx][neighbour]
        triangle = triangles[triangle_idx]

def find_triangle_naive(vertices, triangles, active_triangles, neighbours, point):
    for i, triangle in enumerate(triangles):
        if active_triangles[i]:
            res, _ = is_inside(vertices, triangle, point)
            if res:
                return i

def in_circle(A, B, C, P, eps=EPS):
    """sprawdzanie czy punkt nalezy do kola"""
    ax, ay = A[0] - P[0], A[1] - P[1]
    bx, by = B[0] - P[0], B[1] - P[1]
    cx, cy = C[0] - P[0], C[1] - P[1]

    D = (
            (ax * ax + ay * ay) * (bx * cy - cx * by)
            - (bx * bx + by * by) * (ax * cy - cx * ay)
            + (cx * cx + cy * cy) * (ax * by - bx * ay)
    )

    return D > eps

def should_flip(vertices, t1, t2):
    for i in t1:
        if not i in t2:
            not_common_point = i
            break
    a, b, c = (vertices[item] for item in t2)
    return in_circle(a,b,c,vertices[not_common_point])

def replace_neighbours(neighbours, tr_idx, old_n, new_n):
    if tr_idx is None:
        return
    n0, n1, n2 = neighbours[tr_idx]
    if n0 == old_n:
        neighbours[tr_idx] = (new_n, n1, n2)
    elif n1 == old_n:
        neighbours[tr_idx] = (n0, new_n, n2)
    else:
        neighbours[tr_idx] = (n0, n1, new_n)


def triangulation_flipping(points, triangle_finder, uniform_grid=False):
    """
    vertices - punkty ktore sa rozwazane w triangulacji
    triangles - trojkaty które już są (ułożone przeciwnie do ruchu wskazówek zegara)
    neighbours - lista indeksów sąsiadujacych trójkątów. (i1, i2, i3) - trójkąt(tablica triangles) o indeksie i1 sąsiaduje
                z odcinkiem przeciwleglym do wierzchołka na odpowiadjaącej pozycji w tablicy triangles
    active_triangles - lista która przechowuje boolean weryfikujący czy trójkat jeszcze istnieje - True, czy został już usunięty
    free_indexes - po leniwym usunieciu trojkata indeks wraca do puli i mozna na niego przypisac mowy trojkat
    """
    A, B, C = initial_triangle(points)
    vertices = [A, B, C]
    n = 2
    triangles = [(0, 1, 2)]
    active_triangles = [True]
    free_indexes = []
    neighbours = [(None, None, None)]

    # timery dla poszczegolnych etapów
    time_triangle_find = 0.0
    time_triangle_splitting = 0.0
    time_edge_flipping = 0.0

    # uniform grid, to siatka w ktorej leza trojkaty
    # sluzy ona do dobrego wybrania trojkata poczatkowego
    # dzielimy obszar występowania punktow na prostakaty
    # pozniej jako startowy trójkat dla walka wybieramy
    # taki który lezy w odpoowiadajacej komórce siatki
    # dla dodawanego punktu, jezeli nie mamy w tej komorce
    # trojkata to używamy ostatnio dodanego

    if uniform_grid:
        minx = min(x[0] for x in points)
        maxx = max(x[0] for x in points)
        miny = min(y[1] for y in points)
        maxy = max(y[1] for y in points)

        k = max(1, int(math.sqrt(len(points)) / 20))
        cell_w = (maxx - minx) / k if maxx > minx else 1.0
        cell_h = (maxy - miny) / k if maxy > miny else 1.0

        grid = [[None] * k for _ in range(k)]
        last_idx = 0

    # glowny algorytm
    # dodawanie po jednym punkcie (przyrostowy algorytm)
    for point in points:

        vertices.append(point)
        n += 1

        # znalezienie trojkata zawierajacego punkt i leniwe usuniecie starego trojkata i pomiar czasu
        timer0 = time.time()

        if uniform_grid:
            cx = max(0, min(k-1, int((point[0] - minx) / cell_w)))
            cy = max(0, min(k-1, int((point[1] - miny) / cell_h)))
            start_idx = grid[cy][cx]
            if start_idx is None:
                start_idx = last_idx
            triangle_idx = triangle_finder(vertices, triangles, active_triangles, neighbours, n, starting=start_idx)
        else:
            triangle_idx = triangle_finder(vertices, triangles, active_triangles, neighbours, n)

        time_triangle_find += time.time() - timer0

        # pomiar czasu tworzenia nowych trojkatow
        timer1 = time.time()

        i1, i2, i3 = (i for i in triangles[triangle_idx])
        a_neighbour, b_neighbour, c_neighbour = neighbours[triangle_idx]
        active_triangles[triangle_idx] = False
        free_indexes.append(triangle_idx)

        #zainicjalizowanie nowych trojkatow powstałych z podzialu
        tr1 = (i1, i2, n)
        tr2 = (i1, n, i3)
        tr3 = (n, i2, i3)
        new_triangles = (tr1, tr2, tr3)

        #wstawienei nowych trojkatow zgodnie z zasada leniwego usuwania i wolnych indeksow po usunietych trojkatach
        indexes_of_new_triangles = []
        for triangle in new_triangles:
            if free_indexes:
                i = free_indexes.pop()
                indexes_of_new_triangles.append(i)
                triangles[i] = triangle
                active_triangles[i] = True
            else:
                triangles.append(triangle)
                indexes_of_new_triangles.append(len(triangles) - 1)
                neighbours.append(None)
                active_triangles.append(True)

        #definiowanie sasiadow dla nowych trojkatow powstalych z podzielonego trojkata
        n1 = (indexes_of_new_triangles[2], indexes_of_new_triangles[1], c_neighbour)
        n2 = (indexes_of_new_triangles[2], b_neighbour, indexes_of_new_triangles[0])
        n3 = (a_neighbour, indexes_of_new_triangles[1], indexes_of_new_triangles[0])
        new_neighbours = (n1, n2, n3)

        #zmiana sasiadow dla nowo powstalych trojkatow z podzielonego trojkata
        for idx, neigh in zip(indexes_of_new_triangles, new_neighbours):
            neighbours[idx] = neigh

        #zmiana sasiada dla trojkatow ktore kiedys sasiadowaly z podzielonym trojkatem na jego wycinki

        abc_neigh = (a_neighbour, b_neighbour, c_neighbour)
        flip_pairs = []
        # indeksy nowych sąsiadów (małych trojkatow na ktory zostal podzielony trojkat), wystarczy odworocic indeksy nowych trojkatow
        indexes_of_new_triangles.reverse()
        for neighbour_abc_index, new_triangle in zip(abc_neigh, indexes_of_new_triangles):
            if neighbour_abc_index is None:
                continue
            flip_pairs.append((new_triangle, neighbour_abc_index))

            replace_neighbours(neighbours, neighbour_abc_index, triangle_idx, new_triangle)

        if uniform_grid:
            last_idx = indexes_of_new_triangles[0]
            grid[cy][cx] = last_idx

        time_triangle_splitting += time.time() - timer1

        # obracanie przekatnych i pomiar czasu
        timer2 = time.time()
        while flip_pairs:
            t1, t2 = flip_pairs.pop()
            if t2 is None:
                continue
            vertices1 = triangles[t1]
            vertices2 = triangles[t2]
            if should_flip(vertices, vertices1, vertices2):
                # zamiania przekątnej
                n1 = neighbours[t1]
                i1 = n1.index(t2)
                p = vertices1[i1]
                a = vertices1[(i1+1)%3]
                b = vertices1[(i1+2)%3]
                n_bp = n1[(i1+1)%3]
                n_ap = n1[(i1+2)%3]

                n2 = neighbours[t2]
                i2 = n2.index(t1)
                q = vertices2[i2]
                n_aq = n2[(i2+1)%3]
                n_bq = n2[(i2+2)%3]

                triangles[t1] = (p, a, q)
                neighbours[t1] = (n_aq, t2, n_ap)

                triangles[t2] = (q, b, p)
                neighbours[t2] = (n_bp, t1, n_bq)

                replace_neighbours(neighbours, n_bp, t1, t2)
                replace_neighbours(neighbours, n_aq, t2, t1)

                flip_pairs.append((t1, n_aq))
                flip_pairs.append((t2, n_bq))
        time_edge_flipping += time.time() - timer2
    result = [
        tri for i, tri in enumerate(triangles)
        if active_triangles[i] and 0 not in tri and 1 not in tri and 2 not in tri
    ]
    return vertices, result, {"finding": time_triangle_find,
                              "splitting": time_triangle_splitting,
                              "delunay": time_edge_flipping}




