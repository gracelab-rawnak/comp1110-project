# Foursight
Interactive app: Terminal-based Connect Four Game
Team: Zohair Rehan, Ahmed Aaqil, Rawnak — COMP 1110, Fall 2026
Repository: https://github.com/gracelab-rawnak/comp1110-project

# Description
Foursight is a connect 4 game made in Python that you can play in any coding software. It is made for anyone who likes puzzles or games, as well as anyone learning about python. You can play against a computer opponent, check who won, save games to a file, and replay past games. 
The code is split into clear parts for the game board rules, the computer's choices, the text display, and saving/loading files, all put together in one main file. Players pick a column to drop their piece, try to beat a computer that looks for ways to win or block them, save moves to a text file, and watch a saved game play back.

# The Files
project.py — Runs the main menu and game loop in main(), and holds the functions for board moves, computer turns, reading user input, printing the board, and saving or loading games.

test_project.py — Holds pytest tests that check if each function works right.

requirements.txt — Lists the extra tools needed to run the project and tests, like pytest.

data/ — Folder for saved game files (or sample move lists) used when saving or replaying games.
