# Description: This file contains the masks for the game board.

MAX = 121
MIN = 0
COLS = 11
# The size of our square bitboard. Also the size of the largest column

# This list comprehension generates a list of playable cell indices for a bitboard.
# It iterates over 11 rows (from 0 to 10), and for each row, it calculates the indices
# of playable cells by creating a range starting from 5 + row * 10 to 11 + row * 10.
# Essentially, it creates a list of indices that are considered playable on the bitboard.
PLAYABLE_CELLS = [
    0,   1,   2,   3,   4,   5,
    11,  12,  13,  14,  15,  16,  17,
    22,  23,  24,  25,  26,  27,  28,  29,
    33,  34,  35,  36,  37,  38,  39,  40,  41,
    44,  45,  46,  47,  48,  49,  50,  51,  52,  53,
    55,  56,  57,  58,  59,  60,  61,  62,  63,  64,  65,
         67,  68,  69,  70,  71,  72,  73,  74,  75,  76,
              79,  80,  81,  82,  83,  84,  85,  86,  87,
                   91 , 92,  93,  94,  95,  96,  97,  98,
                        103, 104, 105, 106, 107, 108, 109,
                             115, 116, 117, 118, 119, 120]

UNPLAYABLE_CELLS = [i for i in range(MAX) if i not in PLAYABLE_CELLS]

DEFAULT_GUARDS_PLACEMENT_1 = [1,17,33,79,109,116]
DEFAULT_GUARDS_PLACEMENT_2 = [4,11,41,87,103,119]
DEFAULT_QUEEN_PLACEMENT_1 = [55]
DEFAULT_QUEEN_PLACEMENT_2 = [65]
55