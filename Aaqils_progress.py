rows = 6
columns = 7

def drop_piece(board, col, player):
    
    new_board = [row[:] for row in board]    # makes a copy of the board that is passed through here
    for row in range(5, -1, -1):             # makes it so that if a move is made it starts from the bottom row of the column
        if new_board[row][col] == ".":
            new_board[row][col] = player
            return new_board
    return None
        

def legal_moves(board):
    moves = []                         # this is an empty list for storing how many empty columns are left
    for col in range(columns):
        if board[0][col] == ".":       # if the top cell is empty, a piece can still be dropped in this column
            moves.append(col)          # adds the column number to the list of legal moves
    return moves
    
    
def check_winner(board):
    rows = len(board)
    cols = len(board[0])
    
    # this for loop checks if "x" or "o" appears 4 times in a row horizonatally
    for row in range(rows):  
        for col in range(cols-3):
            piece = board[row][col]         #stores the piece in the row and column
            if piece != "." and all(board[row][col + p] == piece for p in range(4)):   # the all function returns True only if every item inside is true
                return piece
            
    
    # this for loop checks if "x" or "o" appears 4 times in a row vericlly      
    for row in range(rows - 3):
        for col in range(cols):
            piece = board[row][col]
            if piece != "." and all(board[row + p][col] == piece for p in range(4)):
                return piece
            
            
    # this loop checks for "X"or "o" in the down right diagnally
    for row in range(rows - 3):
        for col in range(cols - 3):
            piece = board[row][col]
            if piece != "." and all(board[row + p][col + p] == piece for p in range(4)):   
                return piece
    
    
    
    # this loop checks for "x" or "o" in the up right diagnally
    for row in range(3, rows):
        for col in range(cols - 3):
            piece = board[row][col]
            if piece != "." and all(board[row - p][col + p] == piece for p in range(4)):
                return piece
    
    
    
    if legal_moves(board) == []:       #if there isnt a 4 in a row anywhere on the board then it returns a draw
            return "draw"
    
    return None
    
    

class Board:                         # this makes a new datatype called Board
    def __init__(self):              # This creates a board
        self.grid = [["." for _ in range(columns)] for _ in range(rows)]
        self.history = []            # an empty list to remember moves
        
    def drop(self, col, player):
        new_grid = drop_piece(self.grid, col, player) # returns a new board after the piece is dropped
        if new_grid is None:
            return False                   # if the column is full the move fails 
        self.grid = new_grid                # saves the the updated board in the new variable
        self.history.append((player, col))  # adds move to the empty list earlier
        return True
    
    def legal_moves(self):
        return legal_moves(self.grid)    # returns the columns that are not full yet
    
    def winner(self):
        return check_winner(self.grid)    # returns either "x" or "o" depending on who got 4 in a row first
    
    def __str__(self):                # this function is for how to display our board
        result = ""

        for row in self.grid:
            result += " ".join(row) + "\n"

        result += "0 1 2 3 4 5 6"    #column numbers
        return result
    
    
# now assign a variable to Board() so that you dont have to do Board().drop(col , "piece") everytime u drop a piece.

# also column 0 is column 1
