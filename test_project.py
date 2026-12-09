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


# Rawnak's tests

from project import (opponent, winning_move, count_winning_moves,
                     allows_double_threat, safe_moves, score_window,
                     evaluate_board, choose_move)


def empty():
    """Return a fresh empty board for the tests below."""
    return [["."] * 7 for _ in range(6)]


def trap_board():
    """Return a board where O playing column 3 lets X win on row 4."""
    board = empty()
    board[5][0] = "O"
    board[5][1] = "O"
    board[5][2] = "X"
    for col in range(3):
        board[4][col] = "X"
    return board


def test_opponent():
    """Each piece maps to the other one."""
    assert opponent("X") == "O"
    assert opponent("O") == "X"


def test_winning_move():
    """Finds a horizontal win, and returns None when there is none."""
    board = empty()
    for col in range(3):
        board[5][col] = "O"
    assert winning_move(board, "O") == 3
    assert winning_move(board, "X") is None
    assert winning_move(empty(), "O") is None


def test_count_winning_moves():
    """An open three on the bottom row has two winning ends."""
    board = empty()
    for col in range(1, 4):
        board[5][col] = "X"
    assert count_winning_moves(board, "X") == 2
    assert count_winning_moves(empty(), "X") == 0


def test_allows_double_threat():
    """Letting X build an open three loses; an empty board doesn't."""
    board = empty()
    board[5][2] = "X"
    board[5][3] = "X"
    assert allows_double_threat(board, "O") is True
    assert allows_double_threat(empty(), "O") is False


def test_safe_moves():
    """Never play under a square the opponent needs to win."""
    assert 3 not in safe_moves(trap_board(), "O")
    assert safe_moves(empty(), "O") == [0, 1, 2, 3, 4, 5, 6]


def test_score_window():
    """Each kind of window gets its documented score."""
    assert score_window(["O", "O", "O", "O"], "O") == 100
    assert score_window(["O", "O", "O", "."], "O") == 5
    assert score_window(["O", "O", ".", "."], "O") == 2
    assert score_window(["X", "X", "X", "."], "O") == -4
    assert score_window(["O", "X", ".", "."], "O") == 0


def test_evaluate_board():
    """A centre piece scores higher than a corner piece."""
    centre = empty()
    centre[5][3] = "O"
    corner = empty()
    corner[5][0] = "O"
    assert evaluate_board(centre, "O") > evaluate_board(corner, "O")
    assert evaluate_board(empty(), "O") == 0


def test_choose_move():
    """Win first, then block, then avoid traps, then prefer the centre."""
    board = empty()
    for col in range(3):
        board[5][col] = "O"
    assert choose_move(board, "O") == 3
    board = empty()
    for col in range(3):
        board[5][col] = "X"
    assert choose_move(board, "O") == 3
    assert choose_move(trap_board(), "O") != 3
    assert choose_move(empty(), "O") == 3
    full = [["X"] * 7 for _ in range(6)]
    assert choose_move(full, "O") is None
