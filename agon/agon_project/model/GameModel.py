from agon_project.model.Moves.Move import Move
from agon_project.model.Color import Color
from agon_project.model.Board import Board

class GameModel:
    def __init__(self, board : Board):
        """
        Our game engine class.
        This class will be responsible for the game logic.
        Contains the current player enum and the board object.
        The game will always start with white player
        """
        self.current_player = Color.WHITE
        self.board = board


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
        return False

    def convert_move(self, move_str) -> Move:
        """
        Converts the move string to a Move object
        Requires a move with correct syntax
        Ensures result is a move object
        """
        raise NotImplementedError

    def apply_move(self, move : Move) -> None:
        """
        Calls the move_piece method from the board object
        """
        self.board.move_piece(move.get_src(), move.get_dst(), self.current_player)
        

    def validate_move(self, move : Move) -> bool:
        """
        Validates the move.
        First version will only check if 
        - the source cell has a piece
        - the source cell is not the same as the destination cell
        - the source cell's piece corresponds to the current player
        - the destination cell is empty
        """
        is_on_valid_start = self.board.is_piece_of_correct_color(move.get_src(), self.current_player)
        distinct_src_dst = move.get_src() != move.get_dst()
        is_empty_dst = self.board.is_empty(move.get_dst())

        return is_on_valid_start and distinct_src_dst and is_empty_dst

    def get_board(self) -> str:
        """
        Returns the string representation of the board
        A string of length 121 with the following characters:
            - 'Q' for the white queen
            - 'q' for the black queen
            - 'X' for the white guards
            - 'O' for the black guards
            - '_' for the empty cells
            - '#' for the walls
        """
        board_str = ""
        board_size = 11  # since 11*11 = 121 cells

        for row in range(board_size):
            for col in range(board_size):
                pos = (row, col)
                if self.board.is_wall(pos):
                    board_str += "#"
                elif self.board.is_empty(pos):
                    board_str += "_"
                else:
                    piece = self.board.get_piece(pos)
                    # Determine the correct symbol based on the piece's type and color.
                    if piece.name.lower() == "queen":
                        board_str += "Q" if piece.color == Color.WHITE else "q"
                    elif piece.name.lower() == "guard":
                        board_str += "X" if piece.color == Color.WHITE else "O"
                    else:
                        # Fallback symbol if an unexpected piece type is encountered.
                        board_str += "?"
        return board_str
