"""Independent exact proof from the initial fields, including saturation and SOS."""

import json
from fractions import Fraction
from itertools import permutations
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def observations(state):
    energy = impulse = Fraction(0)
    for offset, decay, frequency, sign in [(0, -3, 4, -1), (2, -4, 3, 1)]:
        real, imag = state[offset:offset + 2]
        rate, omega = Fraction(decay, 5), Fraction(frequency, 5)
        magnetic = sign * (rate * real + omega * imag)
        pol_real, pol_imag = -1 - rate**2 + omega**2, 2 * rate * omega
        polarization = pol_real * real - pol_imag * imag
        current = pol_real * (rate * real - omega * imag) - pol_imag * (omega * real + rate * imag)
        energy += (real**2 + magnetic**2 + (polarization**2 + current**2) * Fraction(25, 48)) / 4
        impulse += state[2 - offset] * magnetic / 2
    return energy, impulse


def quadratic_forms():
    basis = [tuple(int(row == col) for col in range(4)) for row in range(4)]
    diagonal = list(map(observations, basis))
    forms = []
    for index in (0, 1):
        matrix = []
        for row, first in enumerate(basis):
            values = []
            for col, second in enumerate(basis):
                pair = observations(tuple(left + right for left, right in zip(first, second)))
                values.append((pair[index] - diagonal[row][index] - diagonal[col][index]) / 2)
            matrix.append(values)
        forms.append(matrix)
    return forms


def determinant(energy, impulse):
    coefficients = [0] * 5
    for order in permutations(range(4)):
        inversions = sum(left > right for pos, left in enumerate(order) for right in order[pos + 1:])
        poly = [(-1)**inversions]
        for row, col in enumerate(order):
            product = [0] * (len(poly) + 1)
            for degree, value in enumerate(poly):
                product[degree] -= 2 * impulse[row][col] * value
                product[degree + 1] += energy[row][col] * value
            poly = product
        coefficients = [left + right for left, right in zip(coefficients, poly)]
    return coefficients


def dot(row, vector):
    return sum(entry * value for entry, value in zip(row, vector))


def check_spectrum(energy, impulse):
    for start in (0, 2):
        diagonal = energy[start][start]
        require(diagonal > 0 and diagonal * energy[start + 1][start + 1] > energy[start][start + 1]**2,
                "Nonpositive energy block")
    require(all(not entry for row in energy[:2] for entry in row[2:]), "Energy couples branches")
    expected = [48**2, 0, -2 * 48 * 49, 0, 49**2]
    require([160000 * value for value in determinant(energy, impulse)] == expected, "Wrong determinant")
    for sign in (1, -1):
        for real, radical in [((30, 0, 0, 0), (0, 0, 9 * sign, 37 * sign)),
                              ((0, 15, 0, 0), (0, 0, -6 * sign, -8 * sign))]:
            for mass, flux in zip(energy, impulse):
                require(14 * dot(flux, real) == 12 * sign * dot(mass, radical), "Real part failed")
                require(14 * dot(flux, radical) == 4 * sign * dot(mass, real), "Radical part failed")
    print("U positive definite; det(CU-2J) = (49 C^2 - 48)^2 / 160000")
    print("At C = +/-4 sqrt(3)/7: (30,0,+/-9 sqrt(3),+/-37 sqrt(3)) and")
    print("(0,15,-/+6 sqrt(3),-/+8 sqrt(3)) span the respective nullspaces.")


def check_certificate(energy, impulse):
    path = Path(__file__).resolve().parent / "submission" / "certificate.json"
    gram = [[0] * 4 for _ in range(4)]
    terms = json.loads(path.read_bytes())["squares"]
    require(1 <= len(terms) <= 12, "Invalid square count")
    for term in terms:
        weight = Fraction(term["weight"])
        form = list(map(Fraction, term["form"]))
        require(weight > 0 and len(form) == 4, "Invalid square")
        for row, left in enumerate(form):
            for col, right in enumerate(form):
                gram[row][col] += weight * left * right
    bound = (gram[0][0] + 2 * impulse[0][0]) / energy[0][0]
    require(bound == Fraction(989744, 10**6), "Wrong bound")
    for row in range(4):
        for col in range(4):
            require(gram[row][col] == bound * energy[row][col] - 2 * impulse[row][col], "SOS mismatch")
    require(49 * 989743**2 < 48 * 10**12 < 49 * 989744**2, "Score bracket failed")
    print(f"Exact SOS for C = {bound}; sharp continuous constant lies strictly between ticks 989743 and 989744.")
    print("Global minimum integer score: 989744")


if __name__ == "__main__":
    energy_matrix, impulse_matrix = quadratic_forms()
    check_spectrum(energy_matrix, impulse_matrix)
    check_certificate(energy_matrix, impulse_matrix)
