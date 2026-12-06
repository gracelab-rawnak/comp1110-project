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
