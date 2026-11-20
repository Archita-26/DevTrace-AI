"""
Test suite for TicTacToe game engine.
3 tests pass, 1 test fails due to the anti-diagonal check bug.
"""

from benchmarks.tic_tac_toe.game import TicTacToe


def test_valid_move():
    game = TicTacToe()
    assert game.make_move(0, 0) is True
    assert game.current_player == "O"
    assert game.make_move(0, 0) is False  # Cannot move on occupied cell


def test_row_win():
    game = TicTacToe()
    game.make_move(0, 0)  # X
    game.make_move(1, 0)  # O
    game.make_move(0, 1)  # X
    game.make_move(1, 1)  # O
    game.make_move(0, 2)  # X (completes row 0)
    assert game.check_winner() == "X"


def test_column_win():
    game = TicTacToe()
    game.make_move(0, 1)  # X
    game.make_move(0, 0)  # O
    game.make_move(1, 1)  # X
    game.make_move(1, 0)  # O
    game.make_move(2, 1)  # X (completes col 1)
    assert game.check_winner() == "X"


def test_anti_diagonal_win():
    # Anti-diagonal: (0, 2), (1, 1), (2, 0)
    game = TicTacToe()
    game.make_move(0, 2)  # X
    game.make_move(0, 0)  # O
    game.make_move(1, 1)  # X
    game.make_move(0, 1)  # O
    game.make_move(2, 0)  # X (completes anti-diagonal)

    # Due to the index bug in check_winner, this returns None instead of 'X'!
    assert game.check_winner() == "X"
