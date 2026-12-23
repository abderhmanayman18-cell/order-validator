
# Order Validator

A Python project that validates orders, handles errors, classifies orders by total value, and summarizes order data.

## How to Run

Run the main program:

```bash
python main.py
```

Run the tests:

```bash
python checks.py
```

## Expected Output

The program checks 10 orders:
- Valid orders: 5
- Rejected orders: 5
- Paid revenue: 399.5
- Status counts: paid 2, shipped 1, pending 1, cancelled 1
- Order sizes: large 1, medium 1, small 3

## Project Files

- `validator.py`: Contains order validation, classification, and summary functions.
- `main.py`: Runs the order validation program and prints the report.
- `checks.py`: Tests the project functions.
- `README.md`: Explains the project.
- `.gitignore`: Excludes unnecessary and sensitive files from Git tracking.

## Debugging Note

I encountered an IndentationError in `validator.py` because the code was not indented correctly. I read the traceback in the VS Code Terminal, corrected the indentation, and ran the test again until it worked.

## AI Use

AI assistance was used to explain Python concepts, help debug errors, and review the project code.
