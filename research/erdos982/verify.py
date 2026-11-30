#!/usr/bin/env python3
"""Check the polynomial and local analytic coefficients in the conic proof.

Run with Python 3 and SymPy.
"""
from sympy import Matrix, expand, symbols, together


def squared_distance(first, second):
    return sum((left - right) ** 2 for left, right in zip(first, second))


def check_distance_polynomials():
    x, y, z, a, c, v, w, u, l, m = symbols("x y z a c v w u l m")

    def parabola(t):
        return t, t**2

    def laurent_conic(t):
        return a * (t + 1 / t) / 2, c * (t - 1 / t) / 2

    def chord_difference(curve):
        return squared_distance(curve(x), curve(y)) - squared_distance(curve(x), curve(z))

    parabola_polynomial = (y + z) * (1 + y**2 + z**2 - 2 * x**2) - 2 * x
    assert expand(chord_difference(parabola) - (y - z) * parabola_polynomial) == 0
    poly = expand(parabola_polynomial.subs({y: (v + w) / 2, z: (v - w) / 2}))
    discriminant = poly.coeff(x, 1) ** 2 - 4 * poly.coeff(x, 2) * poly.coeff(x, 0)
    assert expand(discriminant - 4 * ((1 + v**2) ** 2 + v**2 * w**2)) == 0

    conic_polynomial = 2 * u * (l * u - m) * x**2 - l * v * (u**2 - 1) * x + 2 * u * (m * u - l)
    specialization = {u: y * z, v: y + z, l: a**2 + c**2, m: a**2 - c**2}
    scaled_difference = -4 * (y * z) ** 2 * x * chord_difference(laurent_conic)
    residual = together(scaled_difference - (y - z) * conic_polynomial.subs(specialization))
    assert expand(residual.as_numer_denom()[0]) == 0

    discriminant = conic_polynomial.coeff(x, 1) ** 2 - 4 * conic_polynomial.coeff(x, 2) * conic_polynomial.coeff(x, 0)
    expected = l**2 * (u**2 - 1) ** 2 * v**2 - 16 * u**2 * (l * u - m) * (m * u - l)
    assert expand(discriminant - expected) == 0
    difference = expand(discriminant.subs(v**2, 4 * u))
    assert difference.coeff(u, 5) == 4 * l**2


def check_arc_coefficients():
    h, d, kappa, dkappa, ddkappa, a = symbols("h d kappa dkappa ddkappa a")
    # Orthonormal tangent and normal coordinates at the midpoint.
    first = Matrix([1, 0])
    second = Matrix([0, kappa])
    third = Matrix([-kappa**2, dkappa])
    fourth = Matrix([-3 * kappa * dkappa, ddkappa - kappa**3])
    chord = h * first + h**2 * second / 2 + h**3 * third / 6 + h**4 * fourth / 24
    squared_chord = expand(chord.dot(chord))
    assert squared_chord.coeff(h, 2) == 1
    assert squared_chord.coeff(h, 3) == 0
    assert squared_chord.coeff(h, 4) == -kappa**2 / 12
    assert squared_chord.coeff(h, 5) == -kappa * dkappa / 12
    divided_difference = expand((squared_chord.subs(h, d) - squared_chord.subs(h, -d)) / (2 * d))
    assert divided_difference.coeff(d, 4) == -kappa * dkappa / 12
    assert expand(divided_difference.coeff(d, 4) - 2 * (-kappa * dkappa / 24)) == 0

    # At order d^3, the quotient depends only on f_d = 4 A d^3.
    ratio = (1 + 4 * a * d**3) / (1 - 4 * a * d**3)
    assert ratio.series(d, 0, 5).removeO() == 1 + 8 * a * d**3
    # The log has the same cubic term, and -1/4 d_d^2 gives the linear term.
    assert -(8 * a * d**3).diff(d, 2) / 4 == -12 * a * d


if __name__ == "__main__":
    check_distance_polynomials()
    check_arc_coefficients()
    print("Verified both conic polynomials, both discriminants, and the arc-length coefficients.")
