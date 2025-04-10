"""This module provides the command line based implementation of the game view
for the MVC architecture of the Agon game"""
import gettext
from agon_project.constants import WALL

gettext.bindtextdomain('agon', '/agon_project/locales')
gettext.textdomain('agon')
# el = gettext.translation('cli', localedir='agon_project/locales', languages=['fr'])
# el.install()
# _ = el.gettext
_ = gettext.gettext

class ViewCLI:
    """The command-line interface (CLI) view of the Agon game."""
    board_size = 6 # Defines the size of the board (6 by default, should not be changed)
    board_length = board_size*2 - 1  # Defines the lenght of the board (should not be changed)

    def __init__(self, _board_size=board_size) -> None:
        minimum_board_size = 3
        if not isinstance(_board_size, int):
            raise TypeError("The board size must be an integer")
        if _board_size < minimum_board_size:
            raise ValueError("The board size must be at least 3")
        print(_("Starting the game"))
        self.board_size = _board_size

    def get_board_size(self) -> int:
        """Returns the size of the board (i.e.: the length of an edge of the hexagon board)"""
        return self.board_size

    def get_board_length(self) -> int:
        """Returns the length (i.e.: the length of a diagonal of the hexagon board)"""
        return self.board_length

    def get_user_move(self) -> str:
        """Gets the move in ABA-pro notation and returns the string
        Example :   c4 d5 ; b4 b5

        Ensures that the string returned is the correct format:
            - 2 strings separated by a space
            - each string starts with a letter between a-k inclusive
            - followed by a number between 1-11 inclusive
            - else return an error with the "syntax error" message

        The legality of the move will be checked in the model
        """
        while True:
            move = (input(_("enter a valid move (e.g., 'b1 b2') or a command (-s, -q, -u, -r, -rs): "))
                .strip().lower())
            if move.startswith('-'):
                if self.validate_command(move):
                    return move
                if move == '-h':
                    self.display_help()
                else:
                    print(_("Invalid command. Please try again."))
            elif self.validate_move(move):
                return move
            else:
                print(_("Syntax error. Please try again."))

    @staticmethod
    def get_file_name(default : str = None) -> str:
        """
        Asks the player a file name and returns it if it's not empty.
        If no file name is provided, returns the default name passed as argument.
        """
        if (file_name := input("Enter the name of the file: ")):
            return file_name
        return default

    @staticmethod
    def get_confirmation(message : str) -> bool:
        """
        If the user enter 'Y' or 'y' or '', returns True.
        Else returns false.
        """
        overwrite = input(message + " (Y/n): ")
        return overwrite.lower() in set(["y", "yes", ""])

    @staticmethod
    def validate_move(move: str) -> bool:
        """Validates the move string format"""
        valid_rows = 'abcdefghijk'
        valid_move_length = 2
        minimum_pos_length = 2
        parts = move.split()
        if len(parts) != valid_move_length:
            return False
        start, end = parts
        if len(start) < minimum_pos_length or len(end) < minimum_pos_length:
            return False
        if start[0].lower() not in valid_rows or end[0].lower() not in valid_rows:
            return False
        if not start[1:].isdigit() or not end[1:].isdigit():
            return False
        if start == end:
            return False
        if not 1 <= int(start[1:]) <= 11 or not 1 <= int(end[1:]) <= 11:
            return False
        return True

    @staticmethod
    def validate_command(command: str) -> bool:
        """Validates the command format"""
        valid_commands = ['-s', '-q', '-u', '-r', '-rs']
        return command in valid_commands

    @staticmethod
    def __string_to_matrix(string: str, size:int) -> list[list[str]]:
        """
        Convert the string string to a matrix of size*size

        :param string: The board in string format.
        :type string: str
        :param size: The the size of the board.
        :type size: int

        :raises TypeError: The string is not a string
        :raises ValueError: The string is not in the correct size format

        :return: The matrix of the board
        :rtype: list[list[str]]
        """
        if not isinstance(string, str):
            raise TypeError("The string must be a string")
        if len(string) != size*size:
            raise ValueError("The string is not in the correct size format")
        matrix = [[' ']*size for _ in range(size)]
        for i, char in enumerate(string[:size*size]):
            matrix[i // size][i % size] = char
        return matrix

    @staticmethod
    def __print_bottom_index(size:int) -> None:
        """Print the bottom indexes of the board"""
        print(*range(1, size + 1), end=" ")
        print()

    @staticmethod
    def __print_border_hex(index:int, size:int, pos:int) -> None:
        """
        Print the border of the hexagon board based on the position pos

        :param index: The row index of the matrix
            (used to know if we are in the upper or lower side of the board).
        :type index: int
        :param size: The the size of the board.
        :type size: int
        :param pos: Position (0 = left, 1 = right).
        :type pos: int
        """
        if pos == 0:
            if index < size-1:
                print("/", end="")
            elif index == size-1:
                print("|", end="")
            else:
                print("\\", end="")
        elif index < size-1:
            print("\\", end="")
        elif index == size-1:
            print("|", end="")
        else:
            print("/", end="")

    def __print_agon_board(self, board:list[list[str]], size:int) -> None:
        """
        Print the board of the game from the matrix
        """
        letters = "KJIHGFEDCBA"
        length = self.get_board_length()
        center_index = 5
        empty_cell = "_"
        for i in range(0, length):
            spaces = abs(size - 1 - i)
            print(" " * (spaces), end="")

            print(letters[i-11], end=" ")

            self.__print_border_hex(i, size, 0)

            for j in range(0, length):
                if board[i][j] != WALL:
                    endline=" "
                    if j==length-1 or i>=size and j==length-spaces-1:
                        endline=""
                    if board[i][j] == empty_cell:
                        if(i==center_index and j==center_index):
                            print("+", end=endline)
                        else:
                            print("_", end=endline)
                    else:
                        print(board[i][j], end=endline)
            self.__print_border_hex(i, size, 1)
            if i >= size:
                print("",(size+length)-i, end="")
            print()

        print(" " * (spaces+3), end="")
        self.__print_bottom_index(size)

    def display_board(self, board: str) -> None:
        """ Print the board of the game from the board string format (Used by the controller)"""
        size = self.get_board_size()
        board_len = self.get_board_length()
        board = self.__string_to_matrix(board, board_len)
        self.__print_agon_board(board, size)

    @staticmethod
    def display_end_game_msg(winner: str) -> None:
        """Display the end of the game message with the winner"""
        print(_("Game over! The winner is {winner}").format(winner=winner))

    @staticmethod
    def display_message(msg: str) -> None:
        """
        Display a message to the user.

        :param msg: The message to display.
        :type msg: str
        """
        print(msg)

    def display_current_player(self, msg: str) -> None:
        """
        Display the current player to the user.
        """
        self.display_message(msg + " player turn")

    @staticmethod
    def display_history(history: list[str]) -> None:
        """
        Display the history of the game.

        :param history: The history of the game.
        :type history: list[str]
        """
        print(_("Move history:"))
        for move in history:
            print(move)

    @staticmethod
    def display_help() -> None:
        """
        Display the rules of the game and the available commands.
        """
        print(_("HOW TO PLAY AGON:\n" \
        "The goal of the game is to place your queen in the center of the board and to " \
        "surround it with the 6 guards of your color.\n" \
        "You may move one piece per turn by one hex.\n" \
        "Your pieces can only move toward the center or on the same hexagonal ring.\n" \
        "\n" \
        "A piece is captured if it is surrounded in two opposite directions by pieces " \
        "of the opposite color.\nOn your next turn, you must move any of your captured pieces, " \
        "moving your queen first if it is among the captured pieces.\n" \
        "A captured queen may be repositioned anywhere on the board.\n" \
        "A captured guard may only be repositioned on the outer hexagonal ring.\n" \
        "At any point, you may not move a piece on a cell that would cause your piece " \
        "to be captured by enemy pieces,\n" \
        "unless this move captures one of those enemy piece first.\n" \
        "\n" \
        "MOVE FORMAT:\n" \
        "To play a move, write the start position of a move (the letter of the row followed " \
        "by the number of the column) and the end position of a move,\n" \
        "separated by a space.\n" \
        "Example: 'b1 b2'\n" \
        "\n" \
        "COMMANDS:\n" \
        "'-s' : Saves the game.\n" \
        "'-q' : Asks if the game should be saved, then quit the game.\n" \
        "'-u' : Undoes the last played move.\n" \
        "'-r' : Redoes the last undone move.\n" \
        "'-rs' : Restarts the game."))

    @staticmethod
    def update_game_state(state: str) -> None:
        """
        Display the game state message.

        :param state: The game state to display.
        :type state: str
        """
        print(_("Game state: {state}").format(state=state))
