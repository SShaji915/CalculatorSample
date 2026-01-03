# CalculatorSample

This is a simple calculator written in Python. It performs basic arithmetic operations (addition, subtraction, multiplication, division) using two user-provided numbers and a user-selected operation.

---

## Features

- Prompts the user for two numbers (cast to `int`).
- Supports four operations: `+`, `-`, `*`, `/`.
- Prevents division by zero and prints a message.

---

## Installation

No installation is required. Clone or download the repository and run the script using the system Python interpreter.

```bash
python CalculatorSample.py
```

## Usage

1. Run `python CalculatorSample.py`.
2. Enter the first number when prompted.
3. Enter the second number when prompted.
4. Enter an operation from: `/`, `*`, `+`, `-`.

Example session:

```
Type any number: 10
Type another number: 5
Choose an operation: /, *, +, -
/
2.0
```

---
## Behavior

- Inputs are converted to integers with `int()`. Non-integer input (for example, `3.5` or `abc`) will raise a `ValueError`.
- Division uses Python's `/` operator; dividing two integers may produce a floating-point result (e.g., `10 / 5` yields `2.0`).
- If the second number is `0` and the selected operation is division (`/`), the script prints `Cannot divide by zero, enter a different number.` and does not raise an exception.
- Invalid operation characters cause the script to print an instruction message and exit.

---
## Possible improvements

- Currently converts inputs to `int`; consider supporting floats to allow non-integer arithmetic.

## Contributing

Contributions are welcome. Suggestions:
- Add float input support and input validation.
- Allow program to perform order of operations if needed.

## License

Specify a license if you intend to publish or distribute this project.
