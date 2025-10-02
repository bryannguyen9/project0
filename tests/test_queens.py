# test_queens.py
#
# ICS 33 Fall 2025
# Project 0: History of Modern
#
# Unit tests for the QueensState class in "queens.py".
#
# Docstrings are not required in your unit tests, though each test does need to have
# a name that clearly indicates its purpose.  Notice, for example, that the provided
# test method is named "test_queen_count_is_zero_initially" instead of something generic
# like "test_queen_count", since it doesn't entirely test the "queen_count" method,
# but instead focuses on just one aspect of how it behaves.  You'll want to do likewise.

from queens import QueensState, Position, DuplicateQueenError, MissingQueenError
import unittest



class TestQueensState(unittest.TestCase):
    def test_queen_count_is_zero_initially(self):
        state = QueensState(8, 8)
        self.assertEqual(state.queen_count(), 0)

    def test_queens_is_empty_initially(self):
        state = QueensState(8, 8)
        self.assertEqual(state.queens(), [])

    def test_has_queen_is_false_initially(self):
        state = QueensState(8, 8)
        self.assertFalse(state.has_queen(Position(0, 0)))

    def test_with_queens_added_increases_count_and_contains_positions(self):
        state = QueensState(8, 8)
        added = [Position(0, 0), Position(2, 3)]
        new_state = state.with_queens_added(added)

        # immutability test
        self.assertEqual(state.queen_count(), 0)
        self.assertEqual(set(state.queens()), set())

        # new state has queens
        self.assertEqual(new_state.queen_count(), 2)
        self.assertEqual(set(new_state.queens()), set(added))
        self.assertTrue(new_state.has_queen(Position(0, 0)))
        self.assertTrue(new_state.has_queen(Position(2, 3)))

    def test_with_queens_added_raises_on_duplicate_existing(self):
        state = QueensState(8, 8).with_queens_added([Position(4, 5)])
        with self.assertRaises(DuplicateQueenError):
            state.with_queens_added([Position(4, 5)])

    def test_with_queens_added_raises_on_duplicate_in_input_list(self):
        state = QueensState(8, 8)
        with self.assertRaises(DuplicateQueenError):
            state.with_queens_added([Position(1, 1), Position(1, 1)])

    def test_with_queens_removed_raises_on_duplicate_positions_in_input(self):
        base = QueensState(8, 8).with_queens_added([Position(3, 3)])
        with self.assertRaises(MissingQueenError):
            base.with_queens_removed([Position(3, 3), Position(3, 3)])

    def test_queens_returns_copy_not_alias(self):
        base = QueensState(8, 8).with_queens_added([Position(0, 0)])
        lst = base.queens()
        lst.clear()  # mutate the list we got back
        self.assertEqual(set(base.queens()), {Position(0, 0)})

    def test_with_queens_removed_decreases_count_and_immutability(self):
        base = QueensState(8, 8).with_queens_added([Position(0, 0), Position(7, 7)])
        self.assertEqual(set(base.queens()), {Position(0, 0), Position(7, 7)})
        new_state = base.with_queens_removed([Position(0, 0)])

        # original is unchanged
        self.assertEqual(set(base.queens()), {Position(0, 0), Position(7, 7)})

        # new state reflects removal
        self.assertEqual(set(new_state.queens()), {Position(7, 7)})
        self.assertFalse(new_state.has_queen(Position(0, 0)))

    def test_with_queens_removed_raises_on_missing(self):
        base = QueensState(8, 8).with_queens_added([Position(0, 1)])
        with self.assertRaises(MissingQueenError):
            base.with_queens_removed([Position(1, 1)])  # not present

    def test_any_queens_unsafe_false_with_zero_or_one_queen(self):
        empty = QueensState(8, 8)
        self.assertFalse(empty.any_queens_unsafe())

        one = empty.with_queens_added([Position(3, 4)])
        self.assertFalse(one.any_queens_unsafe())

    def test_any_queens_unsafe_true_same_row(self):
        s = QueensState(8, 8).with_queens_added([Position(2, 1), Position(2, 6)])
        self.assertTrue(s.any_queens_unsafe())

    def test_any_queens_unsafe_true_same_column(self):
        s = QueensState(8, 8).with_queens_added([Position(1, 3), Position(6, 3)])
        self.assertTrue(s.any_queens_unsafe())

    def test_any_queens_unsafe_true_diagonal(self):
        s = QueensState(8, 8).with_queens_added([Position(1, 1), Position(3, 3)])
        self.assertTrue(s.any_queens_unsafe())

    def test_any_queens_unsafe_false_when_all_safe(self):
        s = QueensState(4, 4).with_queens_added(
            [Position(0, 2), Position(1, 0), Position(2, 3), Position(3, 1)]
        )
        self.assertFalse(s.any_queens_unsafe())

if __name__ == '__main__':
    unittest.main()
