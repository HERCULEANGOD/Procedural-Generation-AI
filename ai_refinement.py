import numpy as np

def classify_terrain(grid):
    terrain = np.zeros(grid.shape)

    for y in range(grid.shape[0]):
        for x in range(grid.shape[1]):
            height = grid[y][x]

            if height < 0.3:
                terrain[y][x] = 0   
            elif height < 0.6:
                terrain[y][x] = 1  
            else:
                terrain[y][x] = 2   

    return terrain
