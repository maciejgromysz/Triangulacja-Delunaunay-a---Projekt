import json
import matplotlib.pyplot as plt

names = ["uniform", "clusters", "circle", "grid"]
fig, axes = plt.subplots(2, 2, figsize=(10, 10))

for ax, name in zip(axes.flat, names):
    with open(f"{name}.json") as f:
        pts = json.load(f)
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], s=1)
    ax.set_title(name)
    ax.set_aspect("equal")

plt.tight_layout()
plt.savefig("preview.png", dpi=150)
plt.show()