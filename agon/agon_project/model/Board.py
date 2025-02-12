from Pieces import Piece 
from Players import Player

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
    
    def is_game_over(self) -> None:
        """
        Checks for game winning """
        raise NotImplementedError
        return False

    #to be implemented