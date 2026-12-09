rows = 6
columns = 7

def drop_piece(board, col, player):
    """Drop player's piece into col and return a new board, or None if the column is full or out of range."""
    
    if col < 0 or col >= columns:            # rejects columns outside 0 to 6
        return None
    new_board = [row[:] for row in board]    # makes a copy of the board that is passed through here
    for row in range(5, -1, -1):             # makes it so that if a move is made it starts from the bottom row of the column
        if new_board[row][col] == ".":
            new_board[row][col] = player
            return new_board
    return None
        

def legal_moves(board):
    """Return a list of the columns (0 to 6) that are not full."""
    moves = []                         # this is an empty list for storing how many empty columns are left
    for col in range(columns):
        if board[0][col] == ".":       # if the top cell is empty, a piece can still be dropped in this column
            moves.append(col)          # adds the column number to the list of legal moves
    return moves
    
    
def check_winner(board):
    """Return "X" or "O" for four in a row, "draw" if the board is full, otherwise None."""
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
    """One game: the grid and the list of moves played so far."""

    def __init__(self):              # This creates a board
        """Start with an empty 6 x 7 grid and no moves."""
        self.grid = [["." for _ in range(columns)] for _ in range(rows)]
        self.history = []            # an empty list to remember moves
        
    def drop(self, col, player):
        """Drop player's piece in col. Return True if it was played, False if the column is full."""
        new_grid = drop_piece(self.grid, col, player) # returns a new board after the piece is dropped
        if new_grid is None:
            return False                   # if the column is full the move fails 
        self.grid = new_grid                # saves the the updated board in the new variable
        self.history.append((player, col))  # adds move to the empty list earlier
        return True
    
    def legal_moves(self):
        """Return the columns of this grid that are not full."""
        return legal_moves(self.grid)    # returns the columns that are not full yet
    
    def winner(self):
        """Return "X", "O", "draw" or None for this grid."""
        return check_winner(self.grid)    # returns either "x" or "o" depending on who got 4 in a row first
    
    def __str__(self):                # this function is for how to display our board
        """Return the grid as text with column numbers 1 to 7 underneath."""
        result = ""

        for row in self.grid:
            result += " ".join(row) + "\n"

        result += "1 2 3 4 5 6 7"    #column numbers
        return result
    
    
# now assign a variable to Board() so that you dont have to do Board().drop(col , "piece") everytime u drop a piece.

# also column 0 is column 1



def parse_move(text, board):
    """Turn typed text 1 to 7 into a column index 0 to 6, or None if invalid or the column is full."""
    text = text.strip()   # removes any accidental whitespace from both the beginning and end of the player's typed input string
    if not text.isdecimal():
        return None

    num = int(text)
    if num < 1 or num >7:     # makes sure the number falls within range of 1 to 7
        return None

    col = num - 1   # subtracts 1 from the players (1-7) so that it matches the computers column numbering             

    if col not in legal_moves(board):
        return None

    return col
    
def render_board(board):
    """Return the board as printable text with 1 to 7 along the bottom."""
    lines = [" ".join(row) for row in board]
    lines.append("1 2 3 4 5 6 7")  # adds the numbers 1 to 7 at the very bottom
    return "\n".join(lines)  # glues al the lines together with new lines in between and sends back the text
    


def replay_game(moves):
    """Rebuild the board from a list of moves, X first, or None if a move is impossible."""
    board = [["."] * 7  for row in range(6)] # this creates a empty 6x7 game board filled with dots
    player = "X"                             # sets the starting player as "X"
    for col in moves:                        # loops through every colum number in the list one by one
        board = drop_piece(board, col, player)
        if board is None:                 # column full or out of range: damaged save
            return None
        player = "O" if player == "X" else "X" # switches the player turn for the next move
    return board



def save_game(moves, path):
    """Write the moves to the file at path, one column number per line."""
    with open(path, "w") as file:  # Opens the file so we can write in it, and closes it safely when we're done
        for move in moves:        # Goes through each move in list one by one
            file.write(str(move) + "\n") # Turns the move number into text, writes it down, and hits "enter" so the next move goes on a new line
   


def load_game(path):
    """Read moves from the file at path, or None if it is missing or damaged."""
    moves = []
    try:
        file = open(path, "r")
    except FileNotFoundError:                    # no such file: nothing to load
        return None
    with file: # Opens the file in read mode ("r"), and safely closes it when finished.
        for line in file:
            if line.strip() == "":               # skips blank lines
                continue
            if not line.strip().isdecimal():     # a line that is not a number means a damaged file
                return None
            moves.append(int(line.strip())) # Cleans up any extra spaces or hidden enter keys (strip()), turns the text back into a number (int), and adds it to our list.
    return moves


# --- Computer opponent and main game loop (Rawnak) -------------------------

EMPTY = "."
PLAYER = "X"
COMPUTER = "O"

# Right, down, down-right, down-left. The other four directions are the
# same lines read from the other end, so these four find every line.
DIRECTIONS = [(0, 1), (1, 0), (1, 1), (1, -1)]

# Columns from the centre outwards, used to break ties between moves.
CENTRE_ORDER = [3, 2, 4, 1, 5, 0, 6]


def opponent(player):
    """Return the other player's piece: "O" for "X", "X" for "O"."""
    if player == PLAYER:
        return COMPUTER
    return PLAYER


def winning_move(board, player):
    """Find a column that wins immediately for player.

    Args:
        board: 6 x 7 list of lists of strings.
        player: "X" or "O".

    Returns:
        A winning column index, or None if there is none.
    """
    for col in legal_moves(board):
        if check_winner(drop_piece(board, col, player)) == player:
            return col
    return None


def count_winning_moves(board, player):
    """Count the columns that would win immediately for player.

    Args:
        board: 6 x 7 list of lists of strings.
        player: "X" or "O".

    Returns:
        The number of winning columns, 0 to 7.
    """
    count = 0
    for col in legal_moves(board):
        if check_winner(drop_piece(board, col, player)) == player:
            count += 1
    return count


def allows_double_threat(board, player):
    """Check whether the opponent can now set up two threats at once.

    Two winning moves at once can't both be blocked, so a move that
    lets the opponent create them loses.

    Args:
        board: the position right after player's move.
        player: the side that just moved, "X" or "O".

    Returns:
        True if some reply gives the opponent two or more winning
        columns while player has no immediate win of their own.
    """
    rival = opponent(player)
    for reply in legal_moves(board):
        after = drop_piece(board, reply, rival)
        if winning_move(after, player) is not None:
            continue
        if count_winning_moves(after, rival) >= 2:
            return True
    return False


def safe_moves(board, player):
    """Return the columns that don't hand the opponent a win.

    A column is safe if the opponent can't win on their next turn and
    can't set up a double threat. If no column is fully safe, the
    columns that at least avoid an immediate loss are returned, and if
    even those don't exist, every legal column.

    Args:
        board: 6 x 7 list of lists of strings.
        player: the side about to move, "X" or "O".

    Returns:
        A list of column indexes.
    """
    rival = opponent(player)
    no_quick_loss = []
    for col in legal_moves(board):
        if winning_move(drop_piece(board, col, player), rival) is None:
            no_quick_loss.append(col)
    fully_safe = []
    for col in no_quick_loss:
        if not allows_double_threat(drop_piece(board, col, player), player):
            fully_safe.append(col)
    if fully_safe:
        return fully_safe
    if no_quick_loss:
        return no_quick_loss
    return legal_moves(board)


def score_window(window, player):
    """Score one line of four cells for player.

    Args:
        window: list of 4 cell values.
        player: "X" or "O".

    Returns:
        100 for four, 5 for an open three, 2 for an open two, -4 for
        the opponent's open three, otherwise 0.
    """
    rival = opponent(player)
    mine = window.count(player)
    theirs = window.count(rival)
    empty = window.count(EMPTY)
    if mine == 4:
        return 100
    if mine == 3 and empty == 1:
        return 5
    if mine == 2 and empty == 2:
        return 2
    if theirs == 3 and empty == 1:
        return -4
    return 0


def evaluate_board(board, player):
    """Score a position for player; higher is better.

    Pieces in the centre column count extra, because the centre is
    part of more possible fours than any other column. Every line of
    four cells is then scored with score_window.

    Args:
        board: 6 x 7 list of lists of strings.
        player: "X" or "O".

    Returns:
        An integer score.
    """
    score = 0
    for row in range(rows):
        if board[row][3] == player:
            score += 3
    for row in range(rows):
        for col in range(columns):
            for d_row, d_col in DIRECTIONS:
                end_row = row + 3 * d_row
                end_col = col + 3 * d_col
                if 0 <= end_row < rows and 0 <= end_col < columns:
                    window = []
                    for step in range(4):
                        r = row + step * d_row
                        c = col + step * d_col
                        window.append(board[r][c])
                    score += score_window(window, player)
    return score


def choose_move(board, player):
    """Pick the computer's column: win, else block, else best safe move.

    Ties go to the column nearest the centre.

    Args:
        board: 6 x 7 list of lists of strings.
        player: the computer's piece, "X" or "O".

    Returns:
        The chosen column index, or None if the board is full.
    """
    win = winning_move(board, player)
    if win is not None:
        return win
    block = winning_move(board, opponent(player))
    if block is not None:
        return block
    options = safe_moves(board, player)
    best_col = None
    best_score = None
    for col in CENTRE_ORDER:
        if col in options:
            score = evaluate_board(drop_piece(board, col, player), player)
            if best_score is None or score > best_score:
                best_col = col
                best_score = score
    return best_col


def main():
    """Run the FourSight menu and game loop.

    This is the only function that uses input() and print().
    """
    print("=" * 31)
    print("  FourSight: Connect Four")
    print("  You are X. The computer is O.")
    print("=" * 31)
    try:
        while True:
            print("\n1) New game   2) Replay a saved game   3) Quit")
            choice = input("> ").strip()

            if choice == "1":
                game = Board()
                players_turn = True
                while game.winner() is None:
                    print("\n" + render_board(game.grid))
                    if players_turn:
                        col = parse_move(input("Your move (1-7): "),
                                         game.grid)
                        while col is None:
                            print("Type a number from 1 to 7 for a "
                                  "column that isn't full.")
                            col = parse_move(input("Your move (1-7): "),
                                             game.grid)
                        game.drop(col, PLAYER)
                    else:
                        col = choose_move(game.grid, COMPUTER)
                        game.drop(col, COMPUTER)
                        print(f"The computer plays column {col + 1}.")
                    players_turn = not players_turn

                print("\n" + render_board(game.grid))
                result = game.winner()
                if result == PLAYER:
                    print("You win! The computer did not see that coming.")
                elif result == COMPUTER:
                    print("The computer wins. Rematch?")
                else:
                    print("It's a draw. The board is full.")

                answer = input("Save this game? (y/n): ").strip().lower()
                if answer == "y":
                    path = input("File name: ").strip()
                    if path == "":
                        path = "saved_game.txt"
                    moves = [col for player, col in game.history]
                    save_game(moves, path)
                    print(f"Saved to {path}.")

            elif choice == "2":
                path = input("File name to replay: ").strip()
                try:
                    moves = load_game(path)
                    board = replay_game(moves)
                except (OSError, ValueError, IndexError, TypeError):
                    board = None
                if board is None:
                    print("Couldn't replay that file. Check the name; "
                          "the file may be missing or damaged.")
                else:
                    print("\n" + render_board(board))
                    print(f"{len(moves)} moves. Result: "
                          f"{check_winner(board) or 'unfinished'}.")

            elif choice == "3":
                print("Goodbye!")
                break

            else:
                print("Please type 1, 2 or 3.")
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
