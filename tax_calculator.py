#!/usr/bin/env python3
"""
Progressive Tax Bracket Calculator
-----------------------------------
Calculates US federal income tax owed under progressive ("stacked") tax
brackets, where only the income within each bracket is taxed at that
bracket's rate.

Usage:
    python3 tax_calculator.py                  # interactive prompt
    python3 tax_calculator.py --income 75000    # one-off calculation
    python3 tax_calculator.py --income 75000 --breakdown
"""

import argparse

# 2026 single-filer federal brackets: (ceiling of bracket, marginal rate).
# Each bracket's rate only applies to the income that falls within it.
BRACKETS = [
    (11_000, 0.10),
    (44_725, 0.12),
    (95_375, 0.22),
    (182_100, 0.24),
    (231_250, 0.32),
    (578_125, 0.35),
    (float("inf"), 0.37),
]


def taxes_due(income: float) -> float:
    """Return total tax owed under progressive (stacked) brackets.

    Raises:
        ValueError: if income is negative.
    """
    if income < 0:
        raise ValueError("Income cannot be negative.")

    owed = 0.0
    lower = 0
    for ceiling, rate in BRACKETS:
        if income <= lower:
            break
        taxable = min(income, ceiling) - lower
        owed += taxable * rate
        lower = ceiling
    return owed


def bracket_breakdown(income: float) -> list[tuple[float, float, float]]:
    """Return a list of (bracket_low, bracket_high, tax_owed_in_bracket) for display."""
    if income < 0:
        raise ValueError("Income cannot be negative.")

    rows = []
    lower = 0
    for ceiling, rate in BRACKETS:
        if income <= lower:
            break
        taxable = min(income, ceiling) - lower
        rows.append((lower, min(income, ceiling), taxable * rate))
        lower = ceiling
    return rows


def effective_rate(income: float) -> float:
    """Return the effective (overall) tax rate as a fraction of income."""
    if income <= 0:
        return 0.0
    return taxes_due(income) / income


def prompt_for_income() -> float:
    while True:
        raw = input("Enter the income to tax: ").strip().replace(",", "").replace("$", "")
        try:
            income = float(raw)
        except ValueError:
            print("Please enter a valid number (e.g. 75000 or 75,000.50).")
            continue
        if income < 0:
            print("Income cannot be negative.")
            continue
        return income


def print_breakdown(income: float) -> None:
    print(f"\nBreakdown for ${income:,.2f}:")
    for low, high, owed in bracket_breakdown(income):
        print(f"  ${low:>10,.2f} - ${high:<10,.2f}  ->  ${owed:>10,.2f}")


def main():
    parser = argparse.ArgumentParser(
        description="Calculate income tax owed under progressive US federal tax brackets."
    )
    parser.add_argument("--income", type=float, help="Income to calculate tax on.")
    parser.add_argument(
        "--breakdown", action="store_true", help="Show the amount owed in each bracket."
    )
    args = parser.parse_args()

    if args.income is not None:
        income = args.income
    else:
        income = prompt_for_income()

    try:
        owed = taxes_due(income)
    except ValueError as e:
        print(f"Error: {e}")
        return

    print(f"On ${income:,.2f}, you owe ${owed:,.2f} in taxes.")
    print(f"Effective tax rate: {effective_rate(income):.2%}")

    if args.breakdown:
        print_breakdown(income)


if __name__ == "__main__":
    main()
