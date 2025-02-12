from model import Move

class Controller:
    def __init__(self, _board, _gameview):
        self.board = _board
        self.gameview = _gameview
    
    def start_game(self, options : list[str] = ["d"]):
        """
        Starts the game with according the the given options. By default, run a pvp game
        """
        raise NotImplementedError
    
    def is_game_over(self) -> bool:
        """
        Returns True if the game is over, False otherwise
        """
        raise NotImplementedError
    
    def check_move(self, _move : Move) -> bool:
        """
        Checks if the move is legal
        Ensures : while move doesn't satisfy the game rules, return false

        """
        raise NotImplementedError
    
    def apply_move(self, _move : Move) -> None:
        """
        Requires : valid move
        Ensures : the move is applied to the board, changes the turn
        """
        raise NotImplementedError
    
    def abandon_game(self) -> None:
        """
        
        """
        raise NotImplementedError
    
    def restart_game(self) -> None:
        """
        Resets the pieces positions, move history, turn (eventually the time)
        """
        raise NotImplementedError