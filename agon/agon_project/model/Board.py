from agon_project.model.Bitboard import Bitboard, COLS
from .Moves.Position import Position


class Board:
    def __init__(self, white_queen_pos : Position = None, black_queen_pos : Position = None,
                white_guards_pos : list[Position] = None, black_guards_pos : list[Position] = None):
        """
        Instantiates a new board with two list of two bitboards each.
        The first list contains the bitboards for each player's queen. The second list contains
        the bitboards for each player's guards.
        """

        if white_queen_pos is None:
            white_queen = []
        else:
            white_queen = [white_queen_pos.to_int()]

        if black_queen_pos is None:
            black_queen = []
        else:
            black_queen = [black_queen_pos.to_int()]

        if white_guards_pos is None:
            white_guards_pos = []
        if black_guards_pos is None:
            black_guards_pos = []

        self.queens = [Bitboard(white_queen), Bitboard(black_queen)]

        white_guards = []
        for white_guard_pos in white_guards_pos:
            white_guards.append(white_guard_pos.to_int())

        black_guards = []
        for black_guard_pos in black_guards_pos:
            black_guards.append(black_guard_pos.to_int())

        self.guards = [Bitboard(white_guards), Bitboard(black_guards)]

    def get_queen_position(self, color) -> Position:
        """
        Returns the Piece representing the player passed as argument's queen.
        """
        queen_int_pos = self.queens[color.value].to_int_list()[0]

        return Position(queen_int_pos // COLS, queen_int_pos % COLS)

    def get_guards_positions(self, color) -> list[Position]:
        """
        Returns a list of Piece representing each guard on the board belonging
        to the player passed as argument.
        """
        guards = []
        for guard_int_pos in self.guards[color.value].to_int_list():
            guards.append(Position(guard_int_pos // COLS, guard_int_pos % COLS))

        return guards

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
