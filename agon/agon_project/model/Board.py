from agon_project.model.Bitboard import Bitboard, Direction
from agon_project.model.Moves.Position import Position
from agon_project.model.Constants import COLS, PLAYABLE_CELLS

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
        if white_queen[0] not in PLAYABLE_CELLS or black_queen[0] not in PLAYABLE_CELLS:
            raise ValueError("Queen out of board")

        if white_guards_pos is None:
            white_guards_pos = []
        elif any(pos.to_int() not in PLAYABLE_CELLS for pos in white_guards_pos):
            raise ValueError("White guard out of board")

        if black_guards_pos is None:
            black_guards_pos = []
        elif any(pos.to_int() not in PLAYABLE_CELLS for pos in black_guards_pos):
            raise ValueError("Black guard out of board")

        white_guards = []
        for white_guard_pos in white_guards_pos:
            white_guards.append(white_guard_pos.to_int())

        black_guards = []
        for black_guard_pos in black_guards_pos:
            black_guards.append(black_guard_pos.to_int())

        # Duplicate position checks
        if (white_queen[0] in black_queen
            or white_queen[0] in white_guards
            or white_queen[0] in black_guards):
            raise ValueError("Duplicate position: White Queen is superposed with another piece")
        if (black_queen[0] in white_guards
            or black_queen[0] in black_guards):
            raise ValueError("Duplicate position: Black Queen is superposed with another piece")
        # No need to check for white_guard -> white_guard or black_guard -> black_guard duplicates
        # as the Bitboard constructor handles it correctly
        if any(white_guard in black_guards for white_guard in white_guards):
            raise ValueError("Duplicate position: A white Guard is superposed with another piece")

        self.queens = [Bitboard(white_queen), Bitboard(black_queen)]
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
                bits_opponent.shift_direction(direction)
                .and_op(bits_opponent.shift_direction(direction_opposite))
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
        bits_player = self.queens[color.value].or_op(self.guards[color.value])
        bits_opponent = (self.queens[color.opposite().value]
                         .or_op(self.guards[color.opposite().value]))
        player_captured_pieces = list(map(Position.to_int,
                                          self.get_captured_pieces_positions(color)))
        opponent_captured_pieces = list(map(Position.to_int,
                                            self.get_captured_pieces_positions(color.opposite())))
        bits_player_uncaptured = bits_player.xor_op(Bitboard(player_captured_pieces))
        bits_opponent_uncaptured = bits_opponent.xor_op(Bitboard(opponent_captured_pieces))
        controlled_squares = []

        for direction, direction_opposite in [(Direction.EAST, Direction.WEST),
                                  (Direction.NORTHWEST, Direction.SOUTHEAST),
                                  (Direction.NORTHEAST, Direction.SOUTHWEST)]:
            # Player pieces without enemy piece that threaten capture in direction
            bits_player_can_control_direction = bits_player_uncaptured.xor_op(
                bits_player_uncaptured.and_op(bits_opponent_uncaptured.shift_direction(direction))
            )
            # Player pieces without enemy piece that threaten capture in opposite_direction
            bits_player_can_control_direction_opposite = bits_player_uncaptured.xor_op(
                bits_player_uncaptured.and_op(bits_opponent_uncaptured
                                              .shift_direction(direction_opposite))
            )
            # Squares with player not-threatened player pieces on each side
            controlled_squares.extend(bits_player_can_control_direction.shift_direction(direction)
                                      .and_op(bits_player_can_control_direction_opposite
                                              .shift_direction(direction_opposite))
                                      .to_int_list())

        controlled_squares_position = []
        for square_pos in controlled_squares:
            controlled_squares_position.append(Position(square_pos // COLS, square_pos % COLS))

        return controlled_squares_position

    @staticmethod
    def distance_from_center(pos : Position) -> int:
        """
        Returns the distance between the current cell and the center of the board.
        """
        if not 0 <= pos.get_col() < COLS or not 0 <= pos.get_row() < COLS:
            raise ValueError("Position out of bound")
        source_row = pos.get_row()
        source_col = pos.get_col()
        center_row = 5
        center_col = 5

        # Source is on the upper-left or bottom-right quadrant of the board
        if ((source_row < center_row and source_col < center_col)
            or (source_row > center_row and source_col > center_col)):
            # The distance is Chebychev distance
            distance = max(abs(source_row - center_row),
                           abs(source_col - center_col))
        else:
            # The distance is Manhattan distance
            distance = abs(source_row - center_row) + abs(source_col - center_col)

        return distance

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
