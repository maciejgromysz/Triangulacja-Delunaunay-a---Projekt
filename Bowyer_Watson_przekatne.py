EPS = 1e-12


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

def orient(a, b, c):
    """orientacja c wzgledem odc ab"""
    pos = a[0] * b[1] + b[0] * c[1] + c[0] * a[1]
    neg = a[1] * b[0] + b[1] * c[0] + c[1] * a[0]
    return pos - neg

def convert_to_ccw(a, b, c, eps=EPS):
    """configures 3 points in ccw order"""
    if orient(a, b, c) < -eps:
        return a, c, b
    return a, b, c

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
def find_triangle_walk(vertices, triangles, active_triangles, neighbours, point):
    """
    funkcja sprawdza czy dany punkt znajduje sie wewnątrz trojkata
    jesli nie to przeskakuje do sasiadującego trójkąta który znajduje się
    po tej samej stronie tórjkąta co znajduje sie szukany punkt i sprawdza dalej
    """
    #przesukiwanie od tyłu aby uniknąc wielu nieaktywnych trojkatow
    i = -1
    while not active_triangles[i]:
        i -= 1
    triangle = triangles[i]
    triangle_idx = i
    found = False
    while not found:
        res, neighbour = is_inside(vertices, triangle, point)
        if res:
            return triangle_idx
        triangle_idx = neighbours[triangle_idx][neighbour]
        triangle = triangles[triangle_idx]

def should_flip(t1, t2):
    pass

def triangulation_flipping(points):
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
    triangles = [(0, 1, 2)]
    active_triangles = [True]
    free_indexes = []
    neighbours = [(None, None, None)]

    # glowny algorytm

    for point in points:

        triangle_idx = find_triangle_walk(vertices, triangles, active_triangles, neighbours, point)
        triangle = triangles[triangle_idx]

        a, b, c = (vertices[i] for i in triangles[i])
        a_neighbour, b_neighbour, c_neighbour = neighbours[triangle_idx]
        active_triangles[triangle_idx] = False
        free_indexes.append(triangle_idx)

