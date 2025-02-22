from Moves.Move import Move

class GameModel:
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
    
    def apply_move(self, move):
        raise NotImplementedError
    
    def validate_move(self, move):
        raise NotImplementedError
    
    def get_board(self) -> str:
        raise NotImplementedError