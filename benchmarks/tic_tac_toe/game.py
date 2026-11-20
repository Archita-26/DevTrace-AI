"""
Tic Tac Toe Game Engine for DevTrace AI Benchmarking.
Manages a 3x3 board, player turns, and win detection with a diagonal evaluation bug.
"""

from typing import List, Optional


class TicTacToe:
    """Implements 3x3 Tic Tac Toe game rules and state."""

    def __init__(self):
        self.board: List[List[str]] = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player: str = "X"

    def make_move(self, row: int, col: int) -> bool:
        """Places current player mark at (row, col) and toggles turn."""
        if not (0 <= row < 3 and 0 <= col < 3):
            raise IndexError("Move out of bounds (must be 0, 1, or 2)")
        if self.board[row][col] != " ":
            return False

        self.board[row][col] = self.current_player
        self.current_player = "O" if self.current_player == "X" else "X"
        return True

    def check_winner(self) -> Optional[str]:
        """
        Evaluates rows, columns, and diagonals for a winning player.
        Returns 'X', 'O', or None if no winner yet.

        BUG: The anti-diagonal check (top-right to bottom-left) has a typo:
        It checks board[0][2] == board[1][1] == board[2][2] (wrong index)
        instead of checking board[0][2] == board[1][1] == board[2][0]!
        """
        # 1. Check Rows
        for r in range(3):
            if self.board[r][0] != " " and self.board[r][0] == self.board[r][1] == self.board[r][2]:
                return self.board[r][0]

        # 2. Check Columns
        for c in range(3):
            if self.board[0][c] != " " and self.board[0][c] == self.board[1][c] == self.board[2][c]:
                return self.board[0][c]

        # 3. Check Main Diagonal (top-left to bottom-right)
        if self.board[0][0] != " " and self.board[0][0] == self.board[1][1] == self.board[2][2]:
            return self.board[0][0]

        # 4. Check Anti-Diagonal (top-right to bottom-left)
        # BUG: Typo compares board[2][2] instead of board[2][0]
        if self.board[0][2] != " " and self.board[0][2] == self.board[1][1] == self.board[2][2]:
            return self.board[0][2]

        return None

    def is_full(self) -> bool:
        """Returns True if all cells are filled."""
        return all(cell != " " for row in self.board for cell in row)
