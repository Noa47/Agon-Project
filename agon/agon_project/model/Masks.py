# Description: This file contains the masks for the game board.
from agon_project.model.Bitboard import Bitboard

# This list comprehension generates a list of playable cell indices for a bitboard.
# It iterates over 11 rows (from 0 to 10), and for each row, it calculates the indices
# of playable cells by creating a range starting from 5 + row * 10 to 11 + row * 10.
# Essentially, it creates a list of indices that are considered playable on the bitboard.
PLAYABLE_CELLS = [i for row in range(11) for i in range(5 + row * 10, 11 + row * 10)]

UNPLAYABLE_CELLS = [i for i in range(127) if i not in PLAYABLE_CELLS]

PLAYABLE_CELLS_BITBOARD = Bitboard(PLAYABLE_CELLS)
UNPLAYABLE_CELLS_BITBOARD = Bitboard(UNPLAYABLE_CELLS)
