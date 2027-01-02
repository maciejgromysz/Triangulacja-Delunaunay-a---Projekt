import json
import random

random.seed(42)
sizes = [500, 2000, 10000, 50000]

for n in sizes:
    pts = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(n)]
    with open(f"uniform_{n}.json", "w") as f:
        json.dump(pts, f)