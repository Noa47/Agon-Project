from Pieces import Piece 
from Players import Player
from Moves import Move

class Board:
    def __init__(self, _player1 : Player.Player, _player2 : Player.Player):
        """
        Instantiates a new board with two players
        The players will be by default humans. It can be a CPU in the future
        Will make a builder pattern to allow for more flexibility.
        """
        self.player1 = _player1
        self.player2 = _player2
        self.current_player = self.player1
        self.isgameover = False

    def get_pieces(self) -> list[Piece.Piece]:
        """
        Returns the list of pieces on the board. WIll be used by the view to display the pieces
        It should be called after making a move to be sent back to the controller, then to the view
        """
        raise NotImplementedError
    
    def change_player(self) -> None:
        """
        Changes the current player
        """
        self.current_player = self.player2 if self.current_player == self.player1 else self.player1
    
    def get_current_player(self) -> Player.Player:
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
        """
        raise NotImplementedError
        return False

    def get_move_history(self) :
        """
        Returns all of the moves made during the game up until this point.
        """
        raise NotImplementedError
    
    def updateBoard(move : Move) -> None:
        """
        Given a valid move, applies the changes to the boards:
            - current player's bitboard corresponding to the piece
                - captured
                - controlled
                - current Positions
            - oppossing player's captured pieces
            - the current player's captured pieces bitboard
            """
        raise NotImplementedError