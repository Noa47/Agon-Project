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
    
    def convert_move(self, move_str):
        """
        Converts the move string to a Move object
        """
        raise NotImplementedError

    def apply_move(self, move : Move) -> None:
        """
        Calls the move_piece method from the board object
        """
        raise NotImplementedError
    
    def validate_move(self, move : Move) -> bool:
        """
        Validates the move.
        First version will only check if 
        - the source cell has a piece
        - the source cell is not the same as the destination cell
        - the source cell's piece corresponds to the current player
        - the destination cell is empty
        """
        raise NotImplementedError
    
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
        raise NotImplementedError