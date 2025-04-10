"""This module provides an hexagonal board object for the game Agon.
This hexagonal board uses staggered hexagonal bitboards to store and compute pieces states."""
from agon_project.model.bitboard import Bitboard, Direction
from agon_project.model.moves.position import Position
from agon_project.constants import (COLS, UNPLAYABLE_CELLS, PLAYABLE_CELLS,
                                    UNPLAYABLE_CELLS_STR_INDICES, PLAYABLE_CELLS_STR_INDICES)
from agon_project.model.color import Color
from agon_project.model.game_status import Winner, EndgameCondition, GameStatus

class Board:
    """
    An hexagonal board for the game Agon.
    It contains 2 bitboards for queens of both colors, as well as 2 bitboards
    for guards of both colors.

    :param white_queen_pos: The starting position of the white queen.
    :type white_queen_pos: :class:`agon_project.model.moves.position.Position`
    :param black_queen_pos: The starting position of the black queen.
    :type black_queen_pos: :class:`agon_project.model.moves.position.Position`
    :param white_guards_pos: A list of the starting position of every white guard, defaults to None.
    :type white_guards_pos: :class:`agon_project.model.moves.position.Position`
    :param black_guards_pos: A list of the starting position of every black guard, defaults to None.
    :type black_guards_pos: :class:`agon_project.model.moves.position.Position`

    :raises ValueError: Any of the position passed as argument is outside of the board.
    :raises ValueError: Any two positions passed in different arguments are duplicated.
        Position duplicates between guards of the same color are ignored instead.
    """
    def __init__(self, white_queen_pos : Position, black_queen_pos : Position,
                white_guards_pos : list[Position] = None, black_guards_pos : list[Position] = None):
        """Constructor method of Board."""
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

        self.queens : list[Bitboard] = [Bitboard(white_queen), Bitboard(black_queen)]
        self.guards : list[Bitboard] = [Bitboard(white_guards), Bitboard(black_guards)]

    def is_cell_empty(self, pos : Position) -> bool:
        """
        Checks if the cell at given Position is empty.

        :param pos: The position of the cell to check
        :type pos: :class:`agon_project.model.moves.position.Position`

        :raises ValueError: The position passed as argument is outside of the board.

        :return: True if the cell is empty, False otherwise
        :rtype: bool
        """
        if pos.to_int() in UNPLAYABLE_CELLS:
            raise ValueError("The given position is not on the playable board.")
        index = pos.to_int()
        return not (self.queens[Color.WHITE.value].get_bit(index)
                    or self.queens[Color.BLACK.value].get_bit(index)
                    or self.guards[Color.WHITE.value].get_bit(index)
                    or self.guards[Color.BLACK.value].get_bit(index))

    def is_piece_of_correct_color(self, pos : Position, color : Color) -> bool:
        """
        Checks if the cell at given Position has a piece of given Color on it.

        :param pos: The position of the cell to check
        :type pos: :class:`agon_project.model.moves.position.Position`
        :param color: The color a piece on that cell should be
        :type color: :class:`agon_project.model.color.Color`

        :return: True if the cell has a piece of given Color on it, False otherwise
        :rtype: bool
        """
        index = pos.to_int()
        return (self.queens[color.value].get_bit(index) or self.guards[color.value].get_bit(index))

    def get_queen_position(self, color) -> Position:
        """
        Returns the position of the queen of the color passed as argument.

        :param color: The color of the queen.
        :type color: :class:`agon_project.model.color.Color`

        :return: The position of the queen of the passed color.
        :rtype: :class:`agon_project.model.moves.position.Position`
        """
        queen_int_pos = self.queens[color.value].to_int_list()[0]
        return Position(queen_int_pos // COLS, queen_int_pos % COLS)

    def get_guards_positions(self, color) -> list[Position]:
        """
        Returns a list of the positions of every guard of the color passed as argument.

        :param color: The color of the guards.
        :type color: :class:`agon_project.model.color.Color`

        :return: The list of all positions of the guards of the passed color.
        :rtype: list[ :class:`agon_project.model.moves.position.Position` ]
        """
        guards = []
        for guard_int_pos in self.guards[color.value].to_int_list():
            guards.append(Position(guard_int_pos // COLS, guard_int_pos % COLS))
        return guards

    def get_captured_pieces_positions(self, color) -> list[Position]:
        """
        Returns a list of the positions of all captured pieces of the color passed as argument.
        A captured piece is a piece surrounded in two opposite directions by pieces of the
        opposite color.

        :param color: The color of the pieces of the player to retrieve captured pieces from
        :type color: :class:`agon_project.model.color.Color`

        :return: The list of all positions of the captured pieces of the passed color.
        :rtype: list[ :class:`agon_project.model.moves.position.Position` ]
        """
        bits_player = self.queens[color.value].or_op(self.guards[color.value])
        bits_opponent = (self.queens[color.opposite().value]
                         .or_op(self.guards[color.opposite().value]))
        captured_pieces = []

        for direction, direction_opposite in ((Direction.EAST, Direction.WEST),
                                  (Direction.NORTHWEST, Direction.SOUTHEAST),
                                  (Direction.NORTHEAST, Direction.SOUTHWEST)):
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
        Returns a list of all cells controlled by the player color passed as argument.
        A controlled cell is a cell surrounded on two opposite sides by the player's pieces.
        A piece can not control a square if it is captured or has an enemy piece on the opposite
        side of that square. In the latter case, the ally piece may still control another
        neighbouring square.

        :param color: The color of the pieces of the player to retrieve controlled cells from
        :type color: :class:`agon_project.model.color.Color`

        :return: The list of all positions of the guards of the passed color.
        :rtype: list[ :class:`agon_project.model.moves.position.Position` ]
        """
        bits_player = self.queens[color.value].or_op(self.guards[color.value])
        bits_opponent = (self.queens[color.opposite().value]
                         .or_op(self.guards[color.opposite().value]))
        player_captured_pieces = [x.to_int() for x in
                                        self.get_captured_pieces_positions(color)]
        opponent_captured_pieces = [x.to_int() for x in
                                        self.get_captured_pieces_positions(color)]
        bits_player_uncaptured = bits_player.xor_op(Bitboard(player_captured_pieces))
        bits_opponent_uncaptured = bits_opponent.xor_op(Bitboard(opponent_captured_pieces))
        controlled_squares = []

        for direction, direction_opposite in ((Direction.EAST, Direction.WEST),
                                  (Direction.NORTHWEST, Direction.SOUTHEAST),
                                  (Direction.NORTHEAST, Direction.SOUTHWEST)):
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
        The distance is defined as the minimum number of moves that have to be played
        to reach the center of the board from the current cell.

        :param pos: The position of the source cell.
        :type pos: :class:`agon_project.model.moves.position.Position`

        :raises ValueError: The position passed as argument is outside of the board.

        :return: The distance between the cell passed as argument and the center of the board.
        :rtype: int
        """
        if pos.to_int() not in PLAYABLE_CELLS:
            raise ValueError("Position out of bound")
        source_row = pos.get_row()
        source_col = pos.get_col()
        center_row = 5
        center_col = 5

        # If source is on the upper-left or bottom-right quadrant of the board,
        # The distance is Chebychev distance, else it's Manhattan distance
        distance = (max(abs(source_row - center_row),abs(source_col - center_col))
            if ((source_row < center_row and source_col < center_col)
            or (source_row > center_row and source_col > center_col))
            else abs(source_row - center_row) + abs(source_col - center_col))
        return distance

    def move_piece(self, start : Position, end : Position, player : Color) -> None:
        """
        Apply a move to the bitboards.
        This method assumes the move has already been validated by the game model :
        the position given is on a piece and the destination is legal.

        :param start: The start position of the move.
        :type start: :class:`agon_project.model.moves.position.Position`
        :param end: The end position of the move.
        :type end: :class:`agon_project.model.moves.position.Position`
        :param player: The color of the player making the move.
        :type player: :class:`agon_project.model.color.Color`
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

    @staticmethod
    def is_wall(pos : Position) -> bool:
        """
        Returns True if the coordinate at the given position is not on a playable cell.

        :param pos: The position of the cell to check
        :type pos: :class:`agon_project.model.moves.position.Position`

        :return: True if the cell is out of the board, False otherwise
        :rtype: bool
        """
        return pos.to_int() in UNPLAYABLE_CELLS

    def get_piece_at(self, pos : Position) -> str:
        """
        Returns the string representation of the cell at the given position.
        Non-playable cells as considered as empty and will return '_'

        :param pos: The position of the cell to check
        :type pos: :class:`agon_project.model.moves.position.Position`

        :return: 'Q' for White Queen, 'q' for Black Queen, 'O' for White Guard, 'X' for Black Guard,
            '_' for empty cells and non-playable cells
        :rtype: str
        """
        index = pos.to_int()
        if self.queens[Color.WHITE.value].get_bit(index):
            return "Q"
        if self.queens[Color.BLACK.value].get_bit(index):
            return "q"
        if self.guards[Color.WHITE.value].get_bit(index):
            return "O"
        if self.guards[Color.BLACK.value].get_bit(index):
            return "X"
        return "_"

    def is_final_position(self, color : Color) -> GameStatus:
        """
        Returns a GameStatus with the winner and the cause of the win
        if the player passed as argument played a winning/drawing/losing move.
        Returns an GameStatus with NONE as the winner otherwise.
        These values can be evaluated to true/false using the is_over method.

        :param color: The color of the pieces of the player who made the last move
        :type color: :class:`agon_project.model.color.Color`

        :return: The current status of the game
        :rtype: :class:`agon_project.model.game_status.GameStatus`
        """
        central_square = 60
        win = (Bitboard([central_square]).dilation_all_directions().bits
                == self.queens[color.value].or_op(self.guards[color.value]).bits)
        loss = (Bitboard([central_square]).dilation_all_directions()
                .xor_op(Bitboard([central_square])).bits
                == self.guards[color.value].bits)
        draw = ((Bitboard([central_square]).bits == self.queens[color.opposite().value].bits
                 or Bitboard([central_square]).bits == self.queens[color.value].bits)
                and Bitboard([central_square]).dilation_all_directions()
                    .xor_op(Bitboard([central_square])).bits
                == self.guards[color.value].or_op(self.guards[color.opposite().value])
                .and_op(Bitboard([central_square]).dilation_all_directions()).bits
                and Bitboard([central_square]).dilation_all_directions()
                    .and_op(self.guards[color.value]).bits)
        if win:
            return GameStatus(Winner(color.value), EndgameCondition.CONTROLLED_THRONE)
        if loss:
            return GameStatus(Winner(color.opposite().value),
                                    EndgameCondition.SURROUNDED_EMPTY_THRONE)
        if draw:
            return GameStatus(Winner.DRAW, EndgameCondition.DRAWING_POSITION)
        return GameStatus(Winner.NONE, EndgameCondition.GAME_STILL_IN_PROGRESS)

    @staticmethod
    def initialise_from_string(board_string: str) -> 'Board':
        """
        Given a string representation of the board, initializes a Board instance.
        The string format should represent the board row by row, with the following symbols:
        - '#' for unplayable cells
        - '_' for empty playable cells
        - 'Q' for the white queen
        - 'q' for the black queen
        - 'O' for white guards
        - 'X' for black guards

        Example format:
        #####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##
        ________###O_____X####_X__O_#####

        :param board_string: The string representation of the board.
        :type board_string: str

        :raises ValueError: If there are unknown characters in the string
        :raises ValueError: If the string length is invalid
        :raises ValueError: If the pieces are allocated on unplayable cells
        :raises ValueError: If the number of pieces are incorrect for each player.

        :return: An instance of the Board class.
        :rtype: Board
        """
        if len(board_string) != len(PLAYABLE_CELLS) + len(UNPLAYABLE_CELLS):
            raise ValueError("Invalid board string length")

        white_queen_pos = None
        black_queen_pos = None
        white_guards_pos = []
        black_guards_pos = []

        for index, char in enumerate(board_string):
            match char:
                case '#':
                    if index not in UNPLAYABLE_CELLS_STR_INDICES:
                        raise ValueError("Invalid unplayable cell position in board string")
                case '_':
                    if index not in PLAYABLE_CELLS_STR_INDICES:
                        raise ValueError("Invalid playable cell position in board string")
                case 'Q':
                    if white_queen_pos is not None:
                        raise ValueError("Duplicate white queen position in board string")
                    # Convert the index to match the game's coordinate system
                    row = (len(board_string) - 1 - index) // COLS
                    col = index % COLS
                    white_queen_pos = Position(row, col)
                case 'q':
                    if black_queen_pos is not None:
                        raise ValueError("Duplicate black queen position in board string")
                    row = (len(board_string) - 1 - index) // COLS
                    col = index % COLS
                    black_queen_pos = Position(row, col)
                case 'O':
                    row = (len(board_string) - 1 - index) // COLS
                    col = index % COLS
                    white_guards_pos.append(Position(row, col))
                case 'X':
                    row = (len(board_string) - 1 - index) // COLS
                    col = index % COLS
                    black_guards_pos.append(Position(row, col))
                case _:
                    raise ValueError(f"Invalid character '{char}' in board string")

        expected_guards = 6
        if white_queen_pos is None or black_queen_pos is None:
            raise ValueError("Missing queen positions in board string")
        if len(white_guards_pos) != expected_guards or len(black_guards_pos) != expected_guards:
            raise ValueError("Invalid number of guards in board string")
        return Board(white_queen_pos, black_queen_pos, white_guards_pos, black_guards_pos)
