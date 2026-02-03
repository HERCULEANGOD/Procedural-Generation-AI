import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def show_map(terrain):
    cmap = ListedColormap(["blue", "green", "brown"])

    plt.figure(figsize=(6, 6))
    plt.imshow(terrain, cmap=cmap)
    plt.title("AI-Generated Procedural Terrain Map")
    plt.axis("off")
    plt.show()
