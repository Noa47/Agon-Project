import random

class AgonCLI():
    board_size = 0

    def __init__(self, _board_size):
        print("Lancement de la partie ")
        self.board_size = _board_size
    
    def get_board_size(self):
        return self.board_size
    
    def get_user_move(self, player) -> str:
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
        move = input(player+" enter a valid move (e.g., 'a2 b3'): ")
        if self.validate_move(move.toLower()):
            return move
        else:
            print("Syntax error")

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
    
    # Convert the string to a matrix of size*size 
    def __string_to_matrix(self, string, size):
        matrix = [[' ']*size for _ in range(size)]
        for i, char in enumerate(string[:size*size]):
            matrix[i // size][i % size] = char
        return matrix
    
    def __print_index(self,size):
        print(*range(1, size + 1), end=" ")
        print()

    def __print_border_hex(self,index,size,pos):
        if pos == 0:
            if (index < size-1):
                print("/", end="")
            elif (index == size-1):
                print("|", end="")
            else:
                print("\\", end="")
        else:
            if (index < size-1):
                print("\\", end="")
            elif (index == size-1):
                print("|", end="")
            else:
                print("/", end="")

    # Print the board from the matrix
    def __printAgonBoard(self,board,size):
        letters = "KJIHGFEDCBA"
        lenght = 2*size-1
        for i in range(0, lenght):
            spaces = abs(size - 1 - i)
            print(" " * (spaces), end="")

            print(letters[i-11], end=" ")
            
            self.__print_border_hex(i,size,0)

            for j in range(0, lenght):
                if(board[i][j] != "#"):
                    endline=" "
                    if ((j==lenght-1) or (i>size and j==lenght-spaces-1)):
                        endline=""
                    if(board[i][j] == "_"):
                        if(i==5 and j==5):
                            print("+", end=endline)
                        else:
                            print("_", end=endline)
                    else:
                        print(board[i][j], end=endline)
            self.__print_border_hex(i,size,1)
            if i >= size:
                print("",(size+lenght)-i, end="")
            print()

        print(" " * (spaces+3), end="")
        self.__print_index(size)   

    # Setup the matrix from the board string and print the board
    def display_board(self,board):
        size = self.get_board_size()
        board_len = (2*size - 1)
        board = self.__string_to_matrix(board, board_len)
        self.__printAgonBoard(board,size)

    # Display the end of the game
    def display_end_game_msg(self, winner):
        print(f"Game over! The winner is {winner}")

    def display_message(self, msg : str) -> None:
        print(msg)
        
def CliTest():

    board_string1= "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"

    cli = AgonCLI(6)
    cli.display_board(board_string1)

if __name__ == "__main__":
    CliTest()


    