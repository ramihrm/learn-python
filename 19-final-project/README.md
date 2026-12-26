# Expense Register

## Project Description
A simple Python command-line application for recording expenses in cents. The program allows users to add expenses, calculate the total, and save data to a file.

## Requirements
- Add an expense with a positive amount in cents.
- Calculate the total of all expenses.
- Save expenses in a text file.
- Load saved expenses when the program starts.
- Validate user input.
- Handle invalid amounts and file errors.
- Provide a simple menu.

## Menu
- 1 — Add an expense.
- 2 — Show the total.
- 0 — Exit.

## Project Structure
- `main.py` — Main application.
- `expenses.txt` — Saved expense data.
- `test_main.py` — Tests.
- `README.md` — Project documentation.

## Functions
- `load(path)` — Loads expenses from a file.
- `save(path, expenses)` — Saves expenses to a file.
- `amount(text)` — Validates an amount.
- `total(expenses)` — Calculates the sum.
- `main()` — Runs the menu.

## Implementation Plan
- P01 — Create the expense data structure.
- P02 — Implement adding expenses.
- P03 — Implement calculating the total.
- P04 — Implement saving and loading data.
- P05 — Add validation and error handling.
- P06 — Integrate the menu, tests, and documentation.

## How to Run
```bash
cd 19-final-project
python3 main.py
```

## How to Test
```bash
cd 19-final-project
python3 test_main.py
```

Expected output:
```text
OK
```

## Testing
The tests cover:
- Invalid text input.
- Zero and negative amounts.
- A valid amount of 250 cents.
- An empty expense list.
- Calculating the total.
- Saving and loading data.

## Limitations
- Expenses are stored as integer cents.
- The program uses a text-based menu.
- Expenses have no categories or dates.
- The data file stores only amounts.

## Definition of Done
- Expenses can be added.
- The total is calculated correctly.
- Invalid amounts are rejected.
- Data persists between runs.
- File errors are handled.
- Tests pass.
- The README explains how to run and test the program.
