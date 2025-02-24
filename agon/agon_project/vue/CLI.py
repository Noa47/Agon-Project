import random

class AgonCLI:
    board_size = 0

    def __init__(self, _board_size):
        print("Lancement de la partie ")
        self.board_size = _board_size
    
    def getBoardSize(self):
        return self.board_size
    
    def getMove(self, player):
        move = input(player+" play a valid move (e.g., 'a2b3'): ")
        return move

    # Convert the string to a matrix of size*size 
    def string_to_matrix(self, string, size):
        matrix = [[' ']*size for _ in range(size)]
        for i, char in enumerate(string[:size*size]):
            matrix[i // size][i % size] = char
        return matrix    

    # Print the board from the matrix
    def printAgonBoard(self,board,size):
        for i in range(0, 2 * size - 1):
            spaces = abs(size - 1 - i)
            print(" " * spaces, end="")
            for j in range(0, 2 * size - 1):
                if(board[i][j] != "#"):
                    if(board[i][j] == "_"):
                        if(i==5 and j==5):
                            print("+ ", end="")
                        else:
                            print(". ", end="")
                    else:
                        print(board[i][j]+" ", end="")
            print()

    # Setup the matrix from the board string and print the board
    def display_board(self,board):
        size = self.getBoardSize()
        board_len = (2*size - 1)
        board = self.string_to_matrix(board, board_len)
        self.printAgonBoard(board,size)

    # Display the end of the game
    def endGame(self, winner):
        print(f"Game over! The winner is {winner}")


def CliTest():

    board_string = "#####_O__X_####X_____O###________##O_______X#__________Q_________q__________#O_______X##________###X_____O####_O__X_#####"

    cli = AgonCLI(6)
    cli.display_board(board_string)

if __name__ == "__main__":
    CliTest()