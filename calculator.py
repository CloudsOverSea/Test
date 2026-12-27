"""Small calculator with a command-line interface."""

import argparse


def calculate(a: float, operator: str, b: float) -> float:
    """Apply one of four arithmetic operations to two numbers."""
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("Division by zero is not allowed")
        return a / b
    raise ValueError(f"Unsupported operator: {operator}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple arithmetic calculator")
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("operator", choices=["+", "-", "*", "/"], help="Operation")
    parser.add_argument("b", type=float, help="Second number")
    args = parser.parse_args()
    try:
        print(calculate(args.a, args.operator, args.b))
    except ValueError as exc:
        parser.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
