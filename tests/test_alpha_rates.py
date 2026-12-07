"""Tests for the alpha component's seat-count pricing bands.

Test plan: docs/plans/item-1-alpha-rates/item-1-alpha-rates-test-plan-0.0.1.md
"""

import unittest

from src.alpha.rates import band_for_seats


class BandForSeatsTest(unittest.TestCase):
    """Verify the seat-count-to-band mapping and its boundaries."""

    def test_starter_band(self):
        # Seat counts 1 through 9: lower edge, an interior value, upper edge.
        for seats in (1, 5, 9):
            with self.subTest(seats=seats):
                self.assertEqual(band_for_seats(seats), "starter")

    def test_team_band(self):
        # Seat counts 10 through 49: lower edge, an interior value, upper edge.
        for seats in (10, 25, 49):
            with self.subTest(seats=seats):
                self.assertEqual(band_for_seats(seats), "team")

    def test_enterprise_band(self):
        # Seat counts of 50 or more: the lower edge and a value well above it.
        for seats in (50, 500):
            with self.subTest(seats=seats):
                self.assertEqual(band_for_seats(seats), "enterprise")

    def test_seat_count_below_one_is_rejected(self):
        # Below the valid range: the largest invalid value and values past it.
        for seats in (0, -1, -250):
            with self.subTest(seats=seats):
                with self.assertRaises(ValueError):
                    band_for_seats(seats)

    def test_band_changes_only_at_the_stated_boundaries(self):
        # Across the valid range, the band may change only entering 10 and 50.
        # An off-by-one in either comparison moves a transition and fails here.
        transitions = {
            seats
            for seats in range(2, 61)
            if band_for_seats(seats) != band_for_seats(seats - 1)
        }
        self.assertEqual(transitions, {10, 50})


if __name__ == "__main__":
    unittest.main()
