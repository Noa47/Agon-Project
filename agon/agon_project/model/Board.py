from agon_project.model.Bitboard import Bitboard, Direction
from agon_project.model.Moves.Position import Position
from agon_project.model.Constants import COLS, UNPLAYABLE_CELLS
from agon_project.model.Color import Color

class Board:
    def __init__(self, white_queen_pos : Position, black_queen_pos : Position,
                white_guards_pos : list[Position] = None, black_guards_pos : list[Position] = None):
        """
        Instantiates a new board with two list of two bitboards each.
        The first list contains the bitboards for each player's queen. The second list contains
        the bitboards for each player's guards.
        """
        white_queen = [white_queen_pos.to_int()]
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

    def is_cell_empty(self, pos : Position) -> bool:
        """
        Assumes the given cell is on the playable board.
        Returns True if the cell at the given position is has no piece on it.
        """
        if pos.to_int() in UNPLAYABLE_CELLS:
            raise ValueError("The given position is not on the playable board.")
        index = pos.to_int()
        return not (self.queens[Color.WHITE.value].get_bit(index) or self.queens[Color.BLACK.value].get_bit(index)
                    or self.guards[Color.WHITE.value].get_bit(index) or self.guards[Color.BLACK.value].get_bit(index))

    def is_piece_of_correct_color(self, pos : Position, color : Color) -> bool:
        """
        Should be called only on a cell with a piece on it.

        Returns True if the cell at the given position is occupied  && by a piece of the given color.
        """
        index = pos.to_int()
        return (self.queens[color.value].get_bit(index) or self.guards[color.value].get_bit(index))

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

    def get_captured_pieces_positions(self, color) -> list[Position]:
        """
        Returns a list of the positions of all captured pieces for the player passed as argument.
        """
        bits_player = self.queens[color.value].or_op(self.guards[color.value])
        bits_opponent = (self.queens[color.opposite().value]
                         .or_op(self.guards[color.opposite().value]))
        captured_pieces = []

        for direction, direction_opposite in [(Direction.EAST, Direction.WEST),
                                  (Direction.NORTHWEST, Direction.SOUTHEAST),
                                  (Direction.NORTHEAST, Direction.SOUTHWEST)]:
            captured_pieces.extend(
                # Squares capturable by opponent
                bits_opponent.dilation(direction).and_op(bits_opponent.dilation(direction_opposite))
                # Player pieces on squares capturable by opponent
                .and_op(bits_player).to_int_list()
            )

        captured_pieces_position = []
        for piece_pos in captured_pieces:
            captured_pieces_position.append(Position(piece_pos // COLS, piece_pos % COLS))

        return captured_pieces_position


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

    def move_piece(self, start : Position, end : Position, player) -> None:
        """
        Apply a move to the bitboards.
        Assumes the move is already valid checked by the game model :
        the position given is on a piece and the destinatin is a legal move
        """
        start_index = start.to_int()
        end_index = end.to_int()

        # Determine if the move is on the queen or a guard
        if start_index in self.queens[player.value].to_int_list():
            self.queens[player.value].clear_bit(start_index)
            self.queens[player.value].set_bit(end_index)
        else:
            self.guards[player.value].clear_bit(start_index)
            self.guards[player.value].set_bit(end_index)

    def is_wall(self, pos : Position) -> bool:
        """
        Returns True if the coordinate at the given position is not on a playable cell.
        """
        return pos.to_int() in UNPLAYABLE_CELLS
    
    def get_piece(self, pos : Position) -> str:
        """
        Assumes the given position is in bounds of the playable cells.
        Returns the piece at the given position.
        """
        index = pos.to_int()
        if self.queens[Color.WHITE.value].get_bit(index):
            return "Q"
        if self.queens[Color.BLACK.value].get_bit(index):
            return "q"
        if self.guards[Color.WHITE.value].get_bit(index):
            return "X"
        if self.guards[Color.BLACK.value].get_bit(index):
            return "O"
        return "_"
