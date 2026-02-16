import argparse
import sys


def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def main():
    parser = argparse.ArgumentParser(
        description="CLI Factorial Calculator",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        "number",
        type=int,
        help="The non-negative integer to compute the factorial for"
    )
    args = parser.parse_args()

    try:
        result = factorial(args.number)
        print(f"Factorial of {args.number} is {result}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
