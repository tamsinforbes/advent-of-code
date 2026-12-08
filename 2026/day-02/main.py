import pandas as pd
import numpy as np
import itertools
import collections  # Import the 'collections' module for Counter.
import pprint  # Import 'pprint' for pretty printing.

# source .venv/bin/activate
# python3 2026/day-01/main.py

# -----------------------------------------
# -------------- PART ONE -----------------
# -----------------------------------------
# Path is like: roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# program like: obbv, which tells the robot which color to move to next in the path.
# robot always starts at r
# o = go to next o
# b = go to next b
# v = go to next v
# y = go to next y
# r = go to next r
# The distance travelled is the count: starting at r for obb we get:
# t = total distance
# r o y g b v r o y g b v
# ^                            t = 0
# r o y g b v r o y g b v
#   ^                         +1 t + o = 0 + 1 = 1, t = 1
# r o y g b v r o y g b v
#         ^                   +3 t + b = 1 + 4 = 5, NO
# r o y g b v r o y g b v
#                     ^       +6
# It'll be some kind of modulo arithmetic, the pattern is mod 6 (0,1,2,3,4,5)
#  0 1 2 3 4 5
# distance = (new_position - current_position) mod 6
# but if the chars are the same it's +6

colour_dict = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5
}

with open("test_data.txt") as f:
    current_position = 0
    total_distance = 0
    for c in itertools.chain.from_iterable(f):
        next_position = colour_dict.get(c)
        if current_position == next_position:
            distance = 6
        else:
            distance = (next_position - current_position) % 6
        total_distance += distance
        # print(c, colour_dict.get(c), distance, total_distance)
        current_position = next_position
    print(total_distance)


# -----------------------------------------
# -------------- PART TWO -----------------
# -----------------------------------------
# Get max distance
# Count how many of each colour there are 


# Open the file in read mode using a 'with' statement to ensure proper handling of resources.
with open("data.txt", 'r') as f:
    # Read the contents of the file and count the occurrences of each uppercase character.
    count = collections.Counter(f.read())
    # Use 'pprint' to format the count output for better readability.
    value = pprint.pformat(count)
print(value)

# No g - sneaky!
# Counter({ 'r': 160, 'v': 260, 'b': 187, 'y': 186,'o': 113})
# r, v, b, y, o is the max order
# r>v = 5, v>b=5, b>y=4, y>o=5, 
total = 6 * (160 + 259 + 186 + 185 + 112) + 5 * 3 + 4
print(total)