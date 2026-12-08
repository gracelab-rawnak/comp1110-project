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



def parse_move(text, board):
    text = text.strip()   # removes any accidental whitespace from both the beginning and end of the player's typed input string
    if not text.isdigit():
        return None

    num = int(text)
    if num < 1 or num >7:     # makes sure the number falls within range of 1 to 7
        return None

    col = num - 1   # subtracts 1 from the players (1-7) so that it matches the computers column numbering             

    if col not in legal_moves(board):
        return None

    return col
    
def render_board(board):
    lines = [" ".join(row) for row in board]
    lines.append("1 2 3 4 5 6 7")  # adds the numbers 1 to 7 at the very bottom
    return "\n".join(lines)  # glues al the lines together with new lines in between and sends back the text
    


def replay_game(moves):
    board = [["."] * 7  for row in range(6)] # this creates a empty 6x7 game board filled with dots
    player = "X"                             # sets the starting player as "X"
    for col in moves:                        # loops through every colum number in the list one by one
        board = drop_piece(board, col, player)
        player = "0" if player == "X" else "X" # switches the player turn for the next move
    return board



def save_game(moves, path):
    with open(path, "w") as file:  # Opens the file so we can write in it, and closes it safely when we're done
        for move in moves:        # Goes through each move in list one by one
            file.write(str(move) + "\n") # Turns the move number into text, writes it down, and hits "enter" so the next move goes on a new line
   


def load_game(path):
    moves = []
    with open(path, "r") as file: # Opens the file in read mode ("r"), and safely closes it when finished.
        for line in file:
            moves.append(int(line.strip())) # Cleans up any extra spaces or hidden enter keys (strip()), turns the text back into a number (int), and adds it to our list.
    return moves
