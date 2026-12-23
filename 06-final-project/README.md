# learn-python

## How to run

This project contains a simple Python calculator.

1. Open the project in GitHub Codespaces.
2. Open the terminal.
3. Run the following command:

python 03-arithmetic/calculator.py

4. Choose an option from the menu.
5. Enter two numbers.
6. Enter 0 to exit the program.

## Features

The calculator supports four operations:

1. Addition
2. Subtraction
3. Multiplication
4. Division

The menu repeats after each calculation.

Entering 0 exits the program.

The calculator also prevents division by zero.

## Limitations

- Users must enter numbers in the correct format.
- Letters entered instead of numbers may cause an error.
- The calculator performs one operation at a time.
- The calculator does not support advanced mathematics.

## Tests

Addition:
Input: 1, 5, 3
Output: 8.0

Subtraction:
Input: 2, 9, 4
Output: 5.0

Multiplication:
Input: 3, 4, 5
Output: 20.0

Division:
Input: 4, 10, 2
Output: 5.0

Division by zero:
Input: 4, 10, 0
Output: Cannot divide by zero

Exit:
Input: 0
Result: Program stops.