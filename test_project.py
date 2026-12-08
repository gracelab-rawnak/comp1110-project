# Zohairs Test 
import pytest
from project import parse_move, render_board, replay_game, save_game, load_game, legal_moves, drop_piece


def test_parse_move():
    empty_board = [["."] * 7 for _ in range(6)]
    assert parse_move("4", empty_board) == 3
    assert parse_move(" 4 ", empty_board) == 3
    assert parse_move("1", empty_board) == 0
    assert parse_move("7", empty_board) == 6
    assert parse_move("0", empty_board) is None
    assert parse_move("8", empty_board) is None
    assert parse_move("-1", empty_board) is None
    assert parse_move("abc", empty_board) is None
    assert parse_move("4.5", empty_board) is None
    assert parse_move("", empty_board) is None
    full_board = [["X"] * 7 for _ in range(6)]
    assert parse_move("4", full_board) is None


def test_render_board():
    empty_board = [["."] * 7 for _ in range(6)]
    rendered = render_board(empty_board)
    lines = rendered.split("\n")
    assert len(lines) == 7
    assert lines[-1] == "1 2 3 4 5 6 7"
    board_with_piece = drop_piece(empty_board, 0, "X")
    rendered_piece = render_board(board_with_piece)
    piece_lines = rendered_piece.split("\n")
   assert piece_lines[5].startswith("X")


def test_replay_game(): 
    empty_board = [["."] * 7 for _ in range(6)]
    assert replay_game([]) == empty_board
    board = replay_game([3, 3])
    assert board[5][3] == "X"
    assert board[4][3] == "0"


def test_save_and_load_game(tmp_path):
    file_path = tmp_path / "test_game.txt"
    moves_to_save = [3, 4, 3]

  
    save_game(moves_to_save, file_path)

    loaded_moves = load_game(file_path)
    assert loaded_moves == moves_to_save

    missing_path = tmp_path / "nonexistent.txt"
    assert load_game(missing_path) is None



#Aaqils Test

# 1st function test

def test_drop_piece():
    """Tests normal move, stacking, and full column."""

    # Empty board
    board = [["." for _ in range(7)] for _ in range(6)]

    # Test 1: piece should fall to the bottom
    new_board = drop_piece(board, 0, "x")
    assert new_board[5][0] == "x"

    # Test 2: second piece should stack above the first
    new_board = drop_piece(new_board, 0, "o")
    assert new_board[4][0] == "o"

    # Test 3: column is full so function should return None
    full_board = [["." for _ in range(7)] for _ in range(6)]
    for row in range(6):
        full_board[row][0] = "x"

    assert drop_piece(full_board, 0, "o") is None


test_drop_piece()
print("test_drop_piece passed")

#2nd function test

def test_legal_moves():
    """Tests empty board, partially full board, and full board."""

    # Test 1: all columns should be legal on an empty board
    board = [["." for _ in range(7)] for _ in range(6)]
    assert legal_moves(board) == [0, 1, 2, 3, 4, 5, 6]

    # Test 2: fill column 0 completely
    for row in range(6):
        board[row][0] = "x"

    assert legal_moves(board) == [1, 2, 3, 4, 5, 6]

    # Test 3: board completely full
    full_board = [["x" for _ in range(7)] for _ in range(6)]
    assert legal_moves(full_board) == []


test_legal_moves()
print("test_legal_moves passed")

#3rd function test

def test_check_winner():
    """Tests all winner conditions plus draw and no winner."""

    # Test 1: horizontal win
    board = [["." for _ in range(7)] for _ in range(6)]
    for col in range(4):
        board[5][col] = "x"

    assert check_winner(board) == "x"

    # Test 2: vertical win
    board = [["." for _ in range(7)] for _ in range(6)]
    for row in range(2, 6):
        board[row][0] = "o"

    assert check_winner(board) == "o"

    # Test 3: diagonal down-right win
    board = [["." for _ in range(7)] for _ in range(6)]
    board[2][0] = "x"
    board[3][1] = "x"
    board[4][2] = "x"
    board[5][3] = "x"

    assert check_winner(board) == "x"

    # Test 4: diagonal up-right win
    board = [["." for _ in range(7)] for _ in range(6)]
    board[5][0] = "o"
    board[4][1] = "o"
    board[3][2] = "o"
    board[2][3] = "o"

    assert check_winner(board) == "o"

    # Test 5: nobody has won yet
    board = [["." for _ in range(7)] for _ in range(6)]
    assert check_winner(board) is None


test_check_winner()
print("test_check_winner passed")


#Board  class test

def test_board_class():
    """Tests Board methods."""

    b = Board()

    # Test 1: drop should succeed
    assert b.drop(0, "x") == True

    # Test 2: piece should appear in bottom row
    assert b.grid[5][0] == "x"

    # Test 3: legal_moves should include column 0
    # because it is not full yet
    assert 0 in b.legal_moves()

    # Test 4: create a horizontal win
    b = Board()
    b.drop(0, "x")
    b.drop(1, "x")
    b.drop(2, "x")
    b.drop(3, "x")

    assert b.winner() == "x"


test_board_class()
print("test_board_class passed")
