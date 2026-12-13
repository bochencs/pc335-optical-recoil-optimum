"""Construct a rational LDL^T decomposition at the first admissible score tick."""

import json
from fractions import Fraction
from math import isqrt
from pathlib import Path


def main():
    scale = 10**6
    ticks = isqrt(48 * scale**2 // 49) + 1
    bound = Fraction(ticks, scale)
    energy = ((357, -126, 0, 0), (-126, 168, 0, 0),
              (0, 0, 574, -168), (0, 0, -168, 126))
    twice_impulse = ((0, 0, -1, 3), (0, 0, -4, 0),
                     (-1, -4, 0, 0), (3, 0, 0, 0))
    residual = [[bound * entry / 600 - Fraction(coupling, 10)
                 for entry, coupling in zip(row, flux)]
                for row, flux in zip(energy, twice_impulse)]
    squares = []
    for index in range(4):
        pivot = residual[index][index]
        if pivot <= 0:
            raise ArithmeticError("Nonpositive LDL pivot")
        form = [entry / pivot for entry in residual[index]]
        squares.append({"weight": str(pivot), "form": list(map(str, form))})
        residual = [[entry - pivot * left * right for entry, right in zip(row, form)]
                    for row, left in zip(residual, form)]
    if any(map(any, residual)):
        raise ArithmeticError("Incomplete decomposition")
    output = Path(__file__).resolve().parent / "submission" / "certificate.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps({"squares": squares}, indent=2) + "\n", encoding="utf-8")
    print(f"C = {bound}; {len(squares)} positive pivots; score = {ticks}")


if __name__ == "__main__":
    main()
