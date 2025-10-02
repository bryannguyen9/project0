# queens.py
#
# ICS 33 Fall 2025
# Project 0: History of Modern
#
# A module containing tools that could assist in solving variants of the
# well-known "n-queens" problem.  Note that we're only implementing one part
# of the problem: immutably managing the "state" of the board (i.e., which
# queens are arranged in which cells).  The rest of the problem -- determining
# a valid solution for it -- is not our focus here.
#
# Your goal is to complete the QueensState class described below, though
# you'll need to build it incrementally, as well as test it incrementally by
# writing unit tests in test_queens.py.  Make sure you've read the project
# write-up before you proceed, as it will explain the requirements around
# following (and documenting) an incremental process of solving this problem.
#
# DO NOT MODIFY THE Position NAMEDTUPLE OR THE PROVIDED EXCEPTION CLASSES.

from collections import namedtuple
from typing import Self



Position = namedtuple('Position', ['row', 'column'])

# Ordinarily, we would write docstrings within classes or their methods.
# Since a namedtuple builds those classes and methods for us, we instead
# add the documentation by hand afterward.
Position.__doc__ = 'A position on a chessboard, specified by zero-based row and column numbers.'
Position.row.__doc__ = 'A zero-based row number'
Position.column.__doc__ = 'A zero-based column number'



class DuplicateQueenError(Exception):
    """An exception indicating an attempt to add a queen where one is already present."""

    def __init__(self, position: Position):
        """Initializes the exception, given a position where the duplicate queen exists."""
        self._position = position


    def __str__(self) -> str:
        return f'duplicate queen in row {self._position.row} column {self._position.column}'



class MissingQueenError(Exception):
    """An exception indicating an attempt to remove a queen where one is not present."""

    def __init__(self, position: Position):
        """Initializes the exception, given a position where a queen is missing."""
        self._position = position


    def __str__(self) -> str:
        return f'missing queen in row {self._position.row} column {self._position.column}'



class QueensState:
    """Immutably represents the state of a chessboard being used to assist in
    solving the n-queens problem."""

    def __init__(self, rows: int, columns: int):
        """Initializes the chessboard to have the given numbers of rows and columns,
        with no queens occupying any of its cells."""
        self._rows = int(rows)
        self._columns = int(columns)
        self._queens: frozenset[Position] = frozenset()


    def queen_count(self) -> int:
        """Returns the number of queens on the chessboard."""
        return len(self._queens)


    def queens(self) -> list[Position]:
        """Returns a list of the positions in which queens appear on the chessboard,
        arranged in no particular order."""
        return list(self._queens)


    def has_queen(self, position: Position) -> bool:
        """Returns True if a queen occupies the given position on the chessboard, or
        False otherwise."""
        return position in self._queens


    def any_queens_unsafe(self) -> bool:
        """Returns True if any queens on the chessboard are unsafe (i.e., they can
        be captured by at least one other queen on the chessboard), or False otherwise."""
        if len(self._queens) <= 1:
            return False

        row_count: dict[int, int] = {}
        col_count: dict[int, int] = {}
        d1_count: dict[int, int] = {}
        d2_count: dict[int, int] = {}

        for queen in self.queens():
            row, col = queen.row, queen.column
            row_count[row] = row_count.get(row, 0) + 1
            col_count[col] = col_count.get(col, 0) + 1
            d1_count[row - col] = d1_count.get(row - col, 0) + 1
            d2_count[row + col] = d2_count.get(row + col, 0) + 1

        return (
            any(v > 1 for v in row_count.values()) or
            any(v > 1 for v in col_count.values()) or
            any(v > 1 for v in d1_count.values()) or
            any(v > 1 for v in d2_count.values())
        )


    def with_queens_added(self, positions: list[Position]) -> Self:
        """Builds a new QueensState with queens added in the given positions,
        without modifying 'self' in any way.  Raises a DuplicateQueenError when
        there is already a queen in at least one of the given positions."""
        # check duplicates
        for p in positions:
            if p in self._queens:
                raise DuplicateQueenError(p)

        # check duplications in positions list
        seen: set[Position] = set()
        for p in positions:
            if p in seen:
                raise DuplicateQueenError(p)
            seen.add(p)

        new_state = QueensState(self._rows, self._columns)
        new_state._queens = frozenset(self._queens.union(positions))
        return new_state


    def with_queens_removed(self, positions: list[Position]) -> Self:
        """Builds a new QueensState with queens removed from the given positions,
        without modifying 'self' in any way.  Raises a MissingQueenError when there
        is no queen in at least one of the given positions."""
        remaining_queens = set(self._queens)

        for p in positions:
            if p not in remaining_queens:
                raise MissingQueenError(p)
            remaining_queens.remove(p)

        new_state = QueensState(self._rows, self._columns)
        new_state._queens = frozenset(remaining_queens)
        return new_state
