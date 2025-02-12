from model.Moves.Move import Move
from model.Moves.Position import Position

class Controller:
    def __init__(self, _board, _gameview):
        self.board = _board
        self.gameview = _gameview
    
    def start_game(self, options : list[str] = ["d"]):
        """
        Starts the game with according the the given options. By default, run a pvp game
        """
        raise NotImplementedError
    
    def check_move(self, _move : Move) -> bool:
        """
        Checks if the move is legal
        Ensures : while move doesn't satisfy the game rules, return false

        """
        raise NotImplementedError
    
    def __check_dst_position(self, pos : Position) -> bool:
        """
        Check if the destination position is valid
        Assumes the Position is in bounds of the board AND in the playable
        Requires the dst position to be an empty cell
        Requires the dst position to be in the legal moves of the piece
        """
        pass

    def __check_src_position(self, pos : Position) -> bool:
        """
        Check if the source position is valid
        """
        # Is the position 
        pass
    

    def apply_move(self, _move : Move) -> None:
        """
        Requires : valid move
        Ensures : the move is applied to the boards of the current player
        Changes the state of the boards
        switch current player
        after applying the move, add it to the movehistory
        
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