class GameView:
    def __init__(self):
        pass

    def display_board(self, board: str) -> None:
        """
        From the string representation of the game, renders it in the terminal
        """
        raise NotImplementedError
    
    def get_user_move(self) -> str:
        """
        Gets the move in ABA-pro notation and returns the string
        Example :   c4 d5 ; b4 b5

        Ensures that the string returned is the correct format:
            - 2 strings separated by a space
            - each string starts with a letter between a-k inclusive
            - followed by a number between 1-11 inclusive
            - else return an error with the "syntax error" message
        The legality of the move will be checked in the model
    
        """ 
        while True:
            print("Enter your next move:")
            move = input()
            if self.validate_move(move.toLower()):
                return move
            else:
                print("Syntax error. Please enter a valid move.")

    def validate_move(self, move: str) -> bool:
        """
        Validates the move string format
        """

        parts = move.lower().split()
        if len(parts) != 2:
            return False
        start, end = parts
        if len(start) < 2 or len(end) < 2:
            return False
        if start[0] not in 'abcdefghijk' or end[0] not in 'abcdefghijk':
            return False
        if not start[1:].isdigit() or not end[1:].isdigit():
            return False
        if start == end:
            return False
        if not (1 <= int(start[1:]) <= 11) or not (1 <= int(end[1:]) <= 11):
            return False
        return True
    
    def display_message(self, msg : str) -> None:
        raise NotImplementedError