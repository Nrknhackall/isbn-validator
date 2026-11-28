"""Validate ISBN-10 and ISBN-13 check digits."""

from __future__ import annotations

import argparse
import json
import sys


def normalize(value: str) -> str:
    return "".join(char for char in value if char not in " -\t\r\n")


def validate(value: str) -> dict[str, object]:
    number = normalize(value)
    result: dict[str, object] = {"input": value, "normalized": number, "type": None, "valid": False, "reason": "unsupported length"}
    if len(number) == 10:
        result["type"] = "ISBN-10"
        if not (number[:9].isdigit() and (number[9].isdigit() or number[9] in "Xx")):
            result["reason"] = "ISBN-10 must contain nine digits followed by a digit or X"
            return result
        digits = [int(char) for char in number[:9]] + [10 if number[9] in "Xx" else int(number[9])]
        valid = sum((10 - index) * digit for index, digit in enumerate(digits)) % 11 == 0
        result.update(valid=valid, reason="valid check digit" if valid else "ISBN-10 check digit mismatch")
        return result
    if len(number) == 13:
        result["type"] = "ISBN-13"
        if not number.isdigit():
            result["reason"] = "ISBN-13 must contain thirteen digits"
            return result
        if not number.startswith(("978", "979")):
            result["reason"] = "ISBN-13 must start with 978 or 979"
            return result
        total = sum(int(digit) * (1 if index % 2 == 0 else 3) for index, digit in enumerate(number[:12]))
        valid = (10 - total % 10) % 10 == int(number[12])
        result.update(valid=valid, reason="valid check digit" if valid else "ISBN-13 check digit mismatch")
        return result
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate ISBN-10 and ISBN-13 check digits offline.")
    parser.add_argument("isbn", nargs="+", help="one or more ISBN values")
    args = parser.parse_args(argv)
    results = [validate(value) for value in args.isbn]
    json.dump(results, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0 if all(item["valid"] for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
