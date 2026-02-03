import numpy as np

def generate_base_noise(height, width):
    return np.random.rand(height, width)


def smooth_noise(grid, passes=5):
    height, width = grid.shape
    smoothed = grid.copy()

    for _ in range(passes):
        temp = smoothed.copy()
        for y in range(1, height - 1):
            for x in range(1, width - 1):
                neighbors = [
                    temp[y][x],
                    temp[y-1][x], temp[y+1][x],
                    temp[y][x-1], temp[y][x+1]
                ]
                smoothed[y][x] = sum(neighbors) / len(neighbors)

    return smoothed
