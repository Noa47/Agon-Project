from .Moves.Position import Position
from agon_project.model.Bitboard import Bitboard

class Board:
    def __init__(self, _queens_positions, _guards_positions):
        """
        Instantiates a new board with two list of two bitboards each.
        The first list contains the bitboards for each player's queen. The second list contains
        the bitboards for each player's guards.
        """
        white_queen = []
        white_queen.append(_queens_positions[0].to_int())
        black_queen = []
        black_queen.append(_queens_positions[1].to_int())

        self.queens = [Bitboard(white_queen), Bitboard(black_queen)]

        white_guards = []
        for white_guard_pos in _guards_positions[0]:
            white_guards.append(white_guard_pos.to_int())

        black_guards = []
        for black_guard_pos in _guards_positions[1]:
            black_guards.append(black_guard_pos.to_int())

        self.guards = [Bitboard(white_guards), Bitboard(black_guards)]

    def get_queen_position(self, color) -> Position:
        """
        Returns the Piece representing the player passed as argument's queen.
        """
        raise NotImplementedError

    def get_guards_positions(self, color) -> list[Position]:
        """
        Returns a list of Piece representing each guard on the board belonging
        to the player passed as argument.
        """
        raise NotImplementedError

    def get_captured_pieces_positions(self, color):
        """
        Returns a list of all captured pieces for the player passed as argument.
        """
        raise NotImplementedError


    def get_controlled_cells_positions(self, color) -> list[Position]:
        """
        Returns a list of all cells controlled by the player passed as argument.
        A controlled cell is a cell surrounded on two opposite sides by the player's pieces.
        """
        raise NotImplementedError

    def distance_from_center(self, pos) -> int:
        """
        Returns the distance between the current cell and the center of the board.
        """
        raise NotImplementedError

    def move_piece(self, move) -> None:
        """
        Apply a move to the bitboards.
        """
        raise NotImplementedError
