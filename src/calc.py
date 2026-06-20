"""Tiny calculator CLI used as pincer's integration testbed."""
from __future__ import annotations

import argparse
import sys
from typing import Iterable


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    # Seeded issue #1: division by zero raises ZeroDivisionError uncaught.
    return a / b


def mean(values: Iterable[float]) -> float:
    values = list(values)
    if not values:
        raise ValueError("mean requires at least one value")
    return sum(values) / len(values)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="calc")
    parser.add_argument("op", choices=["add", "sub", "mul", "div", "mean"])
    parser.add_argument("values", nargs="+", type=float)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.op == "mean":
        print(mean(args.values))
        return 0
    if len(args.values) != 2:
        print("error: binary ops take exactly 2 values", file=sys.stderr)
        return 2
    a, b = args.values
    result = {"add": add, "sub": subtract, "mul": multiply, "div": divide}[args.op](a, b)
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
