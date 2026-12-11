Progressive Tax Bracket Calculator

A command-line tool that calculates US federal income tax owed under progressive ("stacked") tax brackets — where each bracket's rate only applies to the slice of income that falls within it, not your whole income.

What it demonstrates
Algorithm design: correctly implementing marginal tax brackets, a classic "deceptively simple, easy to get wrong" problem.
Unit testing: 10 tests covering edge cases (zero income, exact bracket boundaries, negative input, high income spanning multiple brackets) using Python's built-in unittest.
Input validation: handles bad input (text, negative numbers, $ and comma-formatted numbers) without crashing.
CLI design: works both interactively and as a one-off command via argparse, with an optional detailed breakdown view.
Requirements
Python 3.10+
No third-party dependencies — standard library only
Usage

Interactive:

bash
python3 tax_calculator.py

One-off calculation:

bash
python3 tax_calculator.py --income 75000

With a full bracket-by-bracket breakdown:

bash
python3 tax_calculator.py --income 75000 --breakdown

Example output:

On $75,000.00, you owe $11,807.50 in taxes.
Effective tax rate: 15.74%

Breakdown for $75,000.00:
  $      0.00 - $11,000.00   ->  $  1,100.00
  $ 11,000.00 - $44,725.00   ->  $  4,047.00
  $ 44,725.00 - $75,000.00   ->  $  6,660.50
Running the tests
bash
python3 -m unittest test_tax_calculator -v
Notes
Brackets reflect 2026 single-filer federal rates and are easy to swap out for a different filing status or tax year by editing the BRACKETS list.
This is an educational tool, not tax advice.
