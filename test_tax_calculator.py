"""Unit tests for tax_calculator.py."""

import unittest

from tax_calculator import taxes_due, effective_rate, bracket_breakdown


class TestTaxesDue(unittest.TestCase):
    def test_zero_income(self):
        self.assertEqual(taxes_due(0), 0.0)

    def test_within_first_bracket(self):
        # $5,000 entirely in the 10% bracket
        self.assertAlmostEqual(taxes_due(5_000), 500.0)

    def test_exactly_on_bracket_boundary(self):
        # $11,000 is exactly the ceiling of the first bracket
        self.assertAlmostEqual(taxes_due(11_000), 11_000 * 0.10)

    def test_spans_two_brackets(self):
        # $15,000 = $11,000 at 10% + $4,000 at 12%
        expected = 11_000 * 0.10 + 4_000 * 0.12
        self.assertAlmostEqual(taxes_due(15_000), expected)

    def test_high_income_hits_top_bracket(self):
        # $600,000 should include tax at the top 37% rate
        income = 600_000
        owed = taxes_due(income)
        # Sanity check: owed should be less than a flat 37% of total income
        self.assertLess(owed, income * 0.37)
        # And more than taxing everything at the lowest rate
        self.assertGreater(owed, income * 0.10)

    def test_negative_income_raises(self):
        with self.assertRaises(ValueError):
            taxes_due(-100)


class TestEffectiveRate(unittest.TestCase):
    def test_zero_income_zero_rate(self):
        self.assertEqual(effective_rate(0), 0.0)

    def test_effective_rate_below_top_marginal_rate(self):
        # Effective rate should always be lower than the top marginal
        # bracket rate someone's income reaches into.
        rate = effective_rate(100_000)
        self.assertLess(rate, 0.22)  # top bracket touched here is 22%
        self.assertGreater(rate, 0.0)


class TestBracketBreakdown(unittest.TestCase):
    def test_breakdown_sums_to_total(self):
        income = 50_000
        rows = bracket_breakdown(income)
        total_from_rows = sum(owed for _, _, owed in rows)
        self.assertAlmostEqual(total_from_rows, taxes_due(income))

    def test_breakdown_covers_full_income(self):
        income = 50_000
        rows = bracket_breakdown(income)
        # The last row's high value should equal the income itself
        self.assertAlmostEqual(rows[-1][1], income)


if __name__ == "__main__":
    unittest.main()
