# Python Calculator

A minimal command-line calculator supporting addition, subtraction, multiplication and division.

## Usage

Requires Python 3.9+; no third-party dependencies.

```bash
python calculator.py 8 / 2
python calculator.py 2 + 3
python calculator.py 4 '*' 5
```

Quote `*` to prevent shell wildcard expansion.

## Tests

```bash
python -m unittest -v
```

Division by zero and unsupported operators raise clear errors.
