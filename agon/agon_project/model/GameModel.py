from Moves.Move import Move

class Board:
    def __init__(self):
        """
        Instantiates a new board with two players
        The players will be by default humans. It can be a CPU in the future
        Will make a builder pattern to allow for more flexibility.
        """
        pass

    
    def change_player(self) -> None:
        """
        Changes the current player
        """
        raise NotImplementedError
        
    def get_current_player(self) :
        """
        Returns the current player object
        """
        raise NotImplementedError
        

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