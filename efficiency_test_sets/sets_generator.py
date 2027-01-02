import json
import math
import random

N = 10000
random.seed(1)

# zbior 1: Losowe punkty w kwadracie
uniform = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(N)]

# zbior 2: Punkty w 5 klastrach
centers = [(200, 200), (800, 200), (200, 800), (800, 800), (500, 500)]
clusters = []
for _ in range(N):
    cx, cy = random.choice(centers)
    clusters.append((random.gauss(cx, 40), random.gauss(cy, 40)))

# zbior 3: Punkty na okręgu z lekkim szumem
circle = []
for i in range(N):
    a = 2 * math.pi * i / N
    r = 500 + random.uniform(-0.01, 0.01)
    circle.append((r * math.cos(a), r * math.sin(a)))
random.shuffle(circle)

# zbior 4. Siatka z lekkim szumem
grid = []
side = int(math.ceil(math.sqrt(N)))
for i in range(side):
    for j in range(side):
        if len(grid) < N:
            x = i * 10 + random.uniform(-0.001, 0.001)
            y = j * 10 + random.uniform(-0.001, 0.001)
            grid.append((x, y))
random.shuffle(grid)

# Zapis do plików
for name, pts in [("uniform", uniform), ("clusters", clusters), ("circle", circle), ("grid", grid)]:
    with open(f"{name}.json", "w") as f:
        json.dump(pts, f)