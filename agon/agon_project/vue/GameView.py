class GameView:
    def __init__(self):
        pass

    def display_board(board : str) -> None:
        """
        From the string representation of the game, renders it in the terminal
        """
        raise NotImplementedError
    
    def get_user_move() -> str:
       """
        Gets the move in ABA-pro notation and returns the string
        Example :   c4 d5
                    b4 b5
        Ensures that the string returned is the correct format :
            - 5 characters long
            - 1st and 4th chars are alphabet from a to k inclusive
            - 2nd and last chars are numerical from 1 to 11 inclusive
            - else return an error with the "syntax error" message
        The legality of the move will be checked in the model
       """ 
       raise NotImplementedError