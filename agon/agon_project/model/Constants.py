# Description : this file contains global constants for the project
MAX = 121
MIN = 0
COLS = 11

# This list comprehension generates a list of playable cell indices for a bitboard.
# It iterates over 11 rows (from 0 to 10), and for each row, it calculates the indices
# of playable cells by creating a range starting from 5 + row * 10 to 11 + row * 10.
# Essentially, it creates a list of indices that are considered playable on the bitboard.
PLAYABLE_CELLS = [
    5,  6,  7,  8,  9,  10,
    15, 16, 17, 18, 19, 20, 21,
    25, 26, 27, 28, 29, 30, 31, 32,
    35, 36, 37, 38, 39, 40, 41, 42, 43,
    45, 46, 47, 48, 49, 50, 51, 52, 53, 54,
    55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65,
    66, 67, 68, 69, 70, 71, 72, 73, 74, 75,
    77, 78, 79, 80, 81, 82, 83, 84, 85,
    88, 89, 90, 91, 92, 93, 94, 95,
    99, 100, 101, 102, 103, 104, 105,
    110, 111, 112, 113, 114, 115]

UNPLAYABLE_CELLS = [i for i in range(MAX) if i not in PLAYABLE_CELLS]

BLACK_GUARDS = [6,45,54,88,102,109] 
WHITE_GUARDS = [8,15,32,66,75,114]
BLACK_QUEEN = [10]
WHITE_QUEEN = [110]

print(PLAYABLE_CELLS)