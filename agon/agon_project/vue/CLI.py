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
    
    def print_index(self,size):
        print(*range(1, size + 1), end=" ")
        print()

    def print_border_hex(self,index,size,pos):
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
    def printAgonBoard(self,board,size):
        letters = "ABCDEFGHIJK"
        lenght = 2*size-1
        for i in range(0, lenght):
            spaces = abs(size - 1 - i)
            print(" " * (spaces), end="")

            print(letters[i-11], end=" ")
            
            self.print_border_hex(i,size,0)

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
            self.print_border_hex(i,size,1)
            if i >= size:
                print("",(size+lenght)-i, end="")
            print()

        print(" " * (spaces+3), end="")
        self.print_index(size)   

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
    board_string1= "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
    board_string= "_X__O_#####O_____X####________###X_______O##__________#Q_________q#__________##X_______O###________####O_____X#####_X__O_"
    cli = AgonCLI(6)
    cli.display_board(board_string1)

if __name__ == "__main__":
    CliTest()


    