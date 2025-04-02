"""The GameModel module for our MVC architecture of the Agon game"""
import sys
import re
from typing import List

from agon_project.model.moves.move import Move
from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.moves.position import Position
from agon_project.model.bitboard import Direction

from agon_project.constants import (COLS, MIN, WHITE_QUEEN, BLACK_QUEEN,
                                    WHITE_GUARDS, BLACK_GUARDS, PLAYABLE_CELLS)

class GameModel:
    """
    Our game engine class.
    This class will be responsible for the game logic.
    Contains the current player enum, the board object, and the move history of a game.
    The game will starts with white player by default.
    """
    def __init__(self, board: Board, current_player=Color.WHITE, move_history: List[Move] = None):
        if move_history is None:
            move_history = []
        self.current_player = current_player
        self.board = board
        self.move_history = move_history
        self.redo_stack: List[Move] = []

    def change_player(self) -> None:
        """
        Changes the current player
        """
        self.current_player = self.current_player.opposite()

    def get_current_player(self) -> str:
        """
        Returns the current player object
        """
        return str(self.current_player)

    def get_move_history(self) -> list[str]:
        """Returns the move history as a string list.
        The turn number is the index of an element +1.
        The string element represents the moves played that turn."""
        move_nb = len(self.move_history)
        res: List[str] = []

        for i in range(0, move_nb):
            move = self.move_history[i]
            if i%2 == 0:
                move_str = "O " + str(move)
                res.append(move_str)
            else:
                move_str = " X " + str(move)
                res[i//2] = res[i//2] + move_str

        return res

    def is_game_over(self) -> bool:
        """
        Checks if the game is over and returns the result.
        For now, only the board state matters for this function.
        """
        # Checking for opposite player because change player would have been applied by then
        return self.board.is_final_position(self.current_player.opposite()).is_over()

    def get_winner(self) -> list[str]:
        """Returns a string with the winner (or draw if there isn't) and the cause of the win.
        Because an empty string is falsey and a non-empty string is truey, maybe we can merge this
        function with is_game_over?"""
        endgame_status = self.board.is_final_position(self.current_player.opposite())
        if not endgame_status.is_over():
            return []
        return [endgame_status.get_winner().name, endgame_status.get_endgame_condition().name]

    def convert_move(self, move_str: str) -> Move:
        """
        Converts the move string to a Move object.

        Requires that the str already passed syntax checking
        """
        return Move.from_string(move_str)

    def apply_move(self, move : Move) -> None:
        """
        Calls the move_piece method from the board object
        """
        self.board.move_piece(move.get_src(), move.get_dst(), self.current_player)
        self.move_history.append(move)
        self.redo_stack = []
        self.change_player()

    def undo(self) -> None:
        """Cancels the last move that was played using apply_move or redo.
        Does nothing if no move was played."""
        if len(self.move_history) == 0:
            return
        last_move = self.move_history.pop()
        self.board.move_piece(last_move.get_dst(), last_move.get_src(),
                              self.current_player.opposite())
        self.redo_stack.append(last_move)
        self.change_player()

    def redo(self) -> None:
        """Replays the last move that was undone by the undo method.
        Does nothing if no move was undone since the last move played."""
        if len(self.redo_stack) == 0:
            return
        last_move = self.redo_stack.pop()
        self.board.move_piece(last_move.get_src(), last_move.get_dst(),
                              self.current_player)
        self.move_history.append(last_move)
        self.change_player()

    def validate_move(self, move : Move) -> bool:
        """
        Validates the move.
        First version will only check if 
        - the source cell has a piece
        - the source cell is not the same as the destination cell
        - the source cell's piece corresponds to the current player
        - the destination cell is empty
        """
        if (move.get_src().to_int() not in PLAYABLE_CELLS
        or move.get_dst().to_int() not in PLAYABLE_CELLS):
            return False

        # General move rules
        valid_src = (move.get_src() in self.board.get_guards_positions(self.current_player)
                     or move.get_src() == self.board.get_queen_position(self.current_player))
        valid_dst = self.board.is_cell_empty(move.get_dst())
        uncontrolled_dst = (move.get_dst() not in
                        self.board.get_controlled_cells_positions(self.current_player.opposite()))

        captured_pieces = self.board.get_captured_pieces_positions(self.current_player)

        # Captured piece move rules
        if captured_pieces:
            # Queen is captured
            if self.board.get_queen_position(self.current_player) in captured_pieces:
                queen_reposition = (move.get_src()
                                    == self.board.get_queen_position(self.current_player))
                return valid_src and valid_dst and uncontrolled_dst and queen_reposition
            # Queen isn't captured
            else:
                edge_distance = 5
                move_to_edge = self.board.distance_from_center(move.get_dst()) == edge_distance
                return valid_src and valid_dst and uncontrolled_dst and move_to_edge

        # Uncaptured piece move rules
        else:
            forward_move = (self.board.distance_from_center(move.get_src())
                            >= self.board.distance_from_center(move.get_dst()))
            # Guards can't access the center cell
            center_distance = 0
            if move.get_src() in self.board.get_guards_positions(self.current_player):
                forward_move = (forward_move
                    and self.board.distance_from_center(move.get_dst()) != center_distance)
            # Distance check: we check that the moves is only 1 cell long
            valid_directions = set(item.value for item in Direction)
            move_direction = move.get_src().to_int() - move.get_dst().to_int()
            one_cell_move = move_direction in valid_directions
            return valid_src and valid_dst and uncontrolled_dst and forward_move and one_cell_move

    def get_board(self) -> str:
        """
        Returns the string representation of the board
        A string of length 121 with the following characters:
        
            - 'Q' for the white queen
            - 'q' for the black queen
            - 'O' for the white guards
            - 'X' for the black guards
            - '_' for the empty cells
            - '#' for the walls
        """
        board_string = ""

        # We iterate over the board from the last row to the first
        for row in range(COLS-1, MIN-1, -1):
            # Iterate the columns from left to right
            for col in range(COLS):
                pos = Position(row, col)
                if self.board.is_wall(pos):
                    board_string += "#"
                else:
                    board_string += self.board.get_piece_at(pos)
        return board_string

    def restart_game(self):
        """
        Restarts the game by returning all pieces to their original positions
        
        """
        self.board = Board(Position.from_int(WHITE_QUEEN),
                           Position.from_int(BLACK_QUEEN),
                          [Position.from_int(i) for i in WHITE_GUARDS],
                          [Position.from_int(i) for i in BLACK_GUARDS])
        self.move_history = []
        self.current_player = Color.WHITE

    def get_hint(self) -> str:
        """
        Returns a hint for the current player.
        The hint is the first valid move found for the current player.
        Returns no move after 100 tries to avoid getting stuck for 5 seconds in a placeholder
        function.
        """
        iteration = 0
        for src in PLAYABLE_CELLS:
            for dst in PLAYABLE_CELLS:
                move = Move(Position.from_int(src), Position.from_int(dst))
                if self.validate_move(move):
                    return str(move)
                iteration += 1
                if iteration > 100:
                    break
        return "No valid moves available"

    @staticmethod
    def make_default_model() -> 'GameModel':
        """Creates the default setup for agon."""
        list_white_guards = []
        list_black_guards = []
        for i in WHITE_GUARDS:
            list_white_guards.append(Position.from_int(i))
        for i in BLACK_GUARDS:
            list_black_guards.append(Position.from_int(i))
        board = Board(Position.from_int(WHITE_QUEEN), Position.from_int(BLACK_QUEEN),
                      list_white_guards, list_black_guards)
        model = GameModel(board)
        return model

    def add_clock(self):
        """
        adds a clock to the 
        """

    @staticmethod
    def load_game_from_file(file: str) -> 'GameModel':
        """
        Loads a game from a given file (absolute or relative path from the dir agon).
        Sets the current player and the board configuration.
        The first line of the file is the current player ('O' for white, 'X' for black).
        The second line of the file is the board string.
        """
        if not file:
            sys.stderr.write("Error: File path cannot be empty.\n")
            sys.exit(0)

        try:
            with open(file, mode="r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            sys.stderr.write(f"Error: File '{file}' not found.\n")
            sys.exit(0)
        except OSError as e:    # Generic I/O error
            sys.stderr.write(f"Error: Unable to read the file: {e}\n")
            sys.exit(0)

        lines = content.strip().split("\n")
        if len(lines) < 2:
            sys.stderr.write("Error: File must contain at least two lines "
            "(current player and board string).\n")
            sys.exit(0)

        current_player, board_string = lines[0], lines[1]
        history = lines[2:]

        move_history = []
        # Manoury notation
        move_regex = re.compile(r"( [a-k]\d+-[a-k]\d+)")
        for _, value in enumerate(history):
            move_list: List[str] = move_regex.findall(value)
            if move_list:
                for move in move_list:
                    move_history.append(Move.from_string(move.replace("-", " ")))

        if current_player not in "XO":
            sys.stderr.write("Error: Invalid current player in the file. Must be 'O' or 'X'.\n")
            sys.exit(0)

        try:
            # Determine the current player
            player_color = Color.WHITE if current_player == "O" else Color.BLACK

            # Initialize the board from the board string
            # Create the GameModel instance
            model = GameModel(Board.initialise_from_string(board_string),
                              player_color, move_history)
            return model
        except ValueError as e:
            sys.stderr.write(f"Error: An unexpected error occurred"
                             f"while initializing the game: {e}\n")
            sys.exit(0)
