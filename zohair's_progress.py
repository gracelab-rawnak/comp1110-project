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
