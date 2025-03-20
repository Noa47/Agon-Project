from agon_project.model.moves.move import Move
from agon_project.model.color import Color
from agon_project.model.board import Board
from agon_project.model.moves.position import Position
import sys

from agon_project.constants import COLS, MIN, WHITE_QUEEN, BLACK_QUEEN, WHITE_GUARDS, BLACK_GUARDS

class GameModel:
    """
    Our game engine class.
    This class will be responsible for the game logic.
    Contains the current player enum and the board object.
    The game will always start with white player
    """
    def __init__(self, board: Board, current_player=Color.WHITE):
        self.current_player = current_player
        self.board = board
        self.move_history = []

    def restart_game(self):
        """
        Restarts the game by returning all pieces to their original positions
        
        """
        self.board = Board(Position.from_int(WHITE_QUEEN), Position.from_int(BLACK_QUEEN),
                      [Position.from_int(i) for i in WHITE_GUARDS], [Position.from_int(i) for i in BLACK_GUARDS])
        self.move_history = []
        self.current_player = Color.WHITE

    def change_player(self) -> None:
        """
        Changes the current player
        """
        if self.current_player == Color.WHITE:
            self.current_player = Color.BLACK
        else:
            self.current_player = Color.WHITE

    def get_current_player(self) -> Color:
        """
        Returns the current player object
        """
        return self.current_player
    
    def get_current_player_code(self) -> str:
        """
        Returns O if white, X if Black
        """
        if self.current_player == Color.BLACK :
            return "X"
        return "O"
    
    def get_move_history(self) -> dict[int, str]:
        """Returns the move history as a int:string dictionary.
        The integer key represents the turn number.
        The string value represents the moves played that turn."""
        turn_nb = len(self.move_history) // 2
        res = {}
        rows = "abcdefghijk"
        for i in range(0, turn_nb):
            white_move = self.move_history[2 * i]
            black_move = self.move_history[2 * i + 1]
            white_move_str = (rows[white_move.get_src().get_row()]
                              + str(white_move.get_src().get_col() + 1)
                              + "-"
                              + rows[white_move.get_dst().get_row()]
                              + str(white_move.get_dst().get_col() + 1))
            black_move_str = (rows[black_move.get_src().get_row()]
                              + str(black_move.get_src().get_col() + 1)
                              + "-"
                              + rows[black_move.get_dst().get_row()]
                              + str(black_move.get_dst().get_col() + 1))
            res[i] = "O " + white_move_str + " X " + black_move_str

        # Odd number of moves played
        if len(self.move_history) % 2:
            white_move = self.move_history[2 * turn_nb]
            white_move_str = (rows[white_move.get_src().get_row()]
                              + str(white_move.get_src().get_col() + 1)
                              + "-"
                              + rows[white_move.get_dst().get_row()]
                              + str(white_move.get_dst().get_col() + 1))
            res[turn_nb] = "O " + white_move_str

        return res

    def is_game_over(self) -> bool:
        """
        Checks for game winning conditions : 
            - queen in center with all the guards ?
            - also checks for possible draws
            - in the future, check for time constraint
        If any of these are met, True is returned
        Look into having an class that stores the end of game information for display
        For now, the game runs forever
        """
        return bool(self.board.is_final_position())

    def get_winner(self) -> str:
        """Returns a string with the winner (or draw if there isn't) and the cause of the win.
        Because an empty string is falsey and a non-empty string is truey, maybe we can merge this
        function with is_game_over?"""
        endgame_status = self.board.is_final_position()
        if not endgame_status:
            return ""
        #TODO: beter formatting for the string
        return endgame_status.winner.name + " by " + endgame_status.condition.name

    def convert_move(self, move_str: str) -> Move:
        """
        Converts the move string to a Move object.

        Requires that the str already passed syntax checking
        """
        # move is form "a1 a10"

        split_string = move_str.split()
        src_str, dst_str = split_string[0], split_string[1]

        # Convert letter to number using ord
        src_row = ord(src_str[0]) - ord('a')
        src_col = int(src_str[1:]) - 1

        dst_row = ord(dst_str[0]) - ord('a')
        dst_col = int(dst_str[1:]) - 1

        src = Position(src_row, src_col)
        dst = Position(dst_row, dst_col)

        return Move(src, dst)

    def apply_move(self, move : Move) -> None:
        """
        Calls the move_piece method from the board object
        """
        self.board.move_piece(move.get_src(), move.get_dst(), self.current_player)
        self.move_history.append(move)

    def validate_move(self, move : Move) -> bool:
        """
        Validates the move.
        First version will only check if 
        - the source cell has a piece
        - the source cell is not the same as the destination cell
        - the source cell's piece corresponds to the current player
        - the destination cell is empty
        """
        try:
            is_on_valid_start = self.board.is_piece_of_correct_color(
                move.get_src(), self.current_player)
            distinct_src_dst = move.get_src() != move.get_dst()
            is_empty_dst = self.board.is_cell_empty(move.get_dst())
        except ValueError:
            return False
        valid_move_distance = (self.board.distance_from_center(move.get_src())
                        >= self.board.distance_from_center(move.get_dst()))
        captured_piece_list = self.board.get_captured_pieces_positions(self.current_player)
        dst_not_controlled = (move.get_dst()
            not in self.board.get_controlled_cells_positions(self.current_player.opposite()))

        valid_capture_move = True
        if captured_piece_list:
            valid_capture_move = valid_capture_move and move.get_src() in captured_piece_list
            if self.board.get_queen_position(self.current_player) in captured_piece_list:
                valid_move_distance = True
                valid_capture_move = (valid_capture_move
                    and move.get_src() == self.board.get_queen_position(self.current_player))
            else:
                valid_move_distance = self.board.distance_from_center(move.get_dst()) == 5
        else:
            valid_move_distance = (valid_move_distance
                and (move.get_src().to_int() - move.get_dst().to_int())
                in [1, -1, 11, -11, 12, -12])

        return (is_on_valid_start and distinct_src_dst
                and is_empty_dst and valid_move_distance
                and valid_capture_move and dst_not_controlled)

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
            return None

        try:
            with open(file, "r") as f:
                content = f.read()
        except FileNotFoundError:
            sys.stderr.write(f"Error: File '{file}' not found.\n")
            return None
        except Exception as e:
            sys.stderr.write(f"Error: Unable to read the file: {e}\n")
            return None

        lines = content.strip().split("\n")
        if len(lines) < 2:
            sys.stderr.write("Error: File must contain at least two lines (current player and board string).\n")
            return None

        current_player, board_string = lines[0], lines[1]

        if current_player not in "XO":
            sys.stderr.write("Error: Invalid current player in the file. Must be 'O' or 'X'.\n")
            return None

        try:
            # Determine the current player
            player_color = Color.WHITE if current_player == "O" else Color.BLACK

            # Initialize the board from the board string
            board = Board.initialise_from_string(board_string)

            # Create the GameModel instance
            model = GameModel(board, player_color)
            return model
        except Exception as e:
            sys.stderr.write(f"Error: An unexpected error occurred while initializing the game: {e}\n")
            return None
