import pandas as pd
import numpy as np
import itertools
import collections  # Import the 'collections' module for Counter.
import pprint  # Import 'pprint' for pretty printing.

# source .venv/bin/activate
# python3 2026/day-01/main.py

# https://adventofcode.com/2026/day/3

# -----------------------------------------
# -------------- PART ONE -----------------
# -----------------------------------------

# Count how many squares are marked out with # in the 2d array

with open("test_data_1.txt") as f:
    # Each line becomes a row of characters, giving a 2D numpy array.
    grid = np.array([list(line.strip()) for line in f])

print(grid)

# Print the (row, col) coordinates of every location in the grid.
for index in np.ndindex(grid.shape):
    print(index, grid[index])


# -----------------------------------------
# -------------- PART TWO -----------------
# -----------------------------------------
