class AgonCLI:
    board = []
    mask = []
    board_size = 0

    def __init__(self,_board_size,_mask):
        print("Lancement de la partie ")
        self.board_size = _board_size
        self.mask = _mask
        self.board = _mask
        
    def getBoard(self):
        return self.board
    
    def isPiece(self, Pieces, x, y):
        for Piece in Pieces:
            if Piece[0] == x and Piece[1] == y:
                return True, 0
        return False, 0
        

    def printBoard(self, get_player,Pieces):
        board = self.getBoard()
        size = self.board_size
        for i in range(0, 2 * size - 1):
            spaces = abs(size - 1 - i)
            print(" " * spaces, end="")
            for j in range(0, 2 * size - 1):
                is_piece, color = self.isPiece(Pieces,i,j)                
                if(board[i][j] == 1):
                    if(is_piece):
                        if color == 0:
                            print("O ", end="")
                        else:
                            print("X ", end="") 
                    else: 
                        print("* ", end="")
            print()

    def getMove(self, player):
        move = input(player+" play a valid move (e.g., 'a2b3'): ")
        return move
    
    def endGame(self, winner):
        print(f"Game over! The winner is {winner}")


if __name__ == "__main__":
    hexagon_mask = [
    [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
    ]

    Pieces= [[10,0],[5,6],[1,6]]

    cli = AgonCLI(6, hexagon_mask)
    cli.getBoard()
    cli.printBoard(1,Pieces)



