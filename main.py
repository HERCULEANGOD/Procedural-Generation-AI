from noise import generate_base_noise, smooth_noise
from ai_refinement import classify_terrain
from visualize import show_map

HEIGHT = 100
WIDTH = 100

noise = generate_base_noise(HEIGHT, WIDTH)

smoothed = smooth_noise(noise, passes=6)

terrain = classify_terrain(smoothed)

show_map(terrain)
