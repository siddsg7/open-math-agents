#!/usr/bin/env python3
"""Exact interval certificate for the finite cases of the two-ring theorem."""

from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate
from math import gcd, isqrt
import sys


SCALE = 10**28
ONE = (SCALE, SCALE)
ZERO = (0, 0)


def ceildiv(numerator, denominator):
    return -(-numerator // denominator)


def exact(value):
    scaled = SCALE * value
    return scaled.numerator // scaled.denominator, ceildiv(scaled.numerator, scaled.denominator)


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def negate(interval):
    return -interval[1], -interval[0]


def multiply(left, right):
    products = [a * b for a in left for b in right]
    return min(products) // SCALE, ceildiv(max(products), SCALE)


def square(interval):
    lower, upper = interval
    floor = 0 if lower <= 0 <= upper else min(lower * lower, upper * upper)
    ceiling = max(lower * lower, upper * upper)
    return floor // SCALE, ceildiv(ceiling, SCALE)


def divide_integral(interval, positive_integer):
    return interval[0] // positive_integer, ceildiv(interval[1], positive_integer)


def divide_positive(numerator, denominator):
    assert numerator[0] >= 0 and denominator[0] > 0
    return (SCALE * numerator[0] // denominator[1],
            ceildiv(SCALE * numerator[1], denominator[0]))


def sqrt_interval(interval):
    lower, upper = interval
    assert upper >= 0
    return isqrt(SCALE * max(0, lower)), isqrt(SCALE * upper) + 1


def arctangent_reciprocal(denominator):
    terms = 27
    partial = sum(Fraction((-1)**j, (2*j+1) * denominator**(2*j+1))
                  for j in range(terms))
    error = Fraction(1, (2*terms+1) * denominator**(2*terms+1))
    return partial-error, partial


def machins_pi():
    low5, high5 = arctangent_reciprocal(5)
    low239, high239 = arctangent_reciprocal(239)
    low = 16*low5 - 4*high239
    high = 16*high5 - 4*low239
    assert 3 < low < high < Fraction(16, 5)
    return exact(low)[0], exact(high)[1]


PI = machins_pi()
# Truncate after power 2*TERMS. Taylor's remainder is at most this bound.
TERMS = 29
REMAINDER = Fraction(16, 5)**(2*TERMS+1)
for divisor in range(1, 2*TERMS+2):
    REMAINDER /= divisor
TAIL = exact(REMAINDER)[1]


@lru_cache(maxsize=None)
def cosine(numerator, denominator):
    """Enclose cos(pi*numerator/denominator) by scaled integers."""
    common = gcd(numerator, denominator)
    numerator //= common
    denominator //= common
    if numerator == 0:
        return ONE
    if numerator == denominator:
        return negate(ONE)
    if 2*numerator == denominator:
        return ZERO
    if 3*numerator == denominator:
        return exact(Fraction(1, 2))
    if 3*numerator == 2*denominator:
        return exact(Fraction(-1, 2))
    # Reflect large angles to keep intermediate Taylor terms small.
    if 2*numerator > denominator:
        return negate(cosine(denominator-numerator, denominator))
    x = divide_integral((PI[0]*numerator, PI[1]*numerator), denominator)
    x_squared = square(x)
    value, term = ONE, ONE
    for j in range(1, TERMS+1):
        term = divide_integral(multiply(term, x_squared), (2*j-1)*(2*j))
        value = add(value, term if j % 2 == 0 else negate(term))
    return value[0]-TAIL, value[1]+TAIL


def cosine_entries(order, angular_indices):
    return [(index, cosine(index, order)) for index in angular_indices]


def squared_chord(cosine_interval):
    return 2*(SCALE-cosine_interval[1]), 2*(SCALE-cosine_interval[0])


def outer_cross_roots(within, within_order, cross, cross_order):
    """Enclose the roots of t^2 - 2*cos(cross)*t + 1-chord^2 = 0."""
    i, within_cosine = within
    j, cross_cosine = cross
    double_c = 2*cross_cosine[0], 2*cross_cosine[1]
    if i*cross_order == j*within_order:
        # The endpoint t=1 is exact. Return the other root only.
        if 3*i == within_order:
            return ()
        return (add(double_c, negate(ONE)),)
    if 3*i == within_order:
        # The endpoint t=0 is exact. The remaining root is 2*cos(cross).
        return (double_c,)
    discriminant = add(square(cross_cosine), add(squared_chord(within_cosine), negate(ONE)))
    if discriminant[1] < 0:
        return ()
    radical = sqrt_interval(discriminant)
    return add(cross_cosine, negate(radical)), add(cross_cosine, radical)


def add_collision(events, left, right, roots, reciprocal=False):
    for lower, upper in roots:
        if reciprocal:
            if upper <= SCALE:
                continue
            lower, upper = divide_positive(ONE, (max(SCALE, lower), upper))
        if upper > 0 and lower < SCALE:
            events.append((max(lower, 0), min(upper, SCALE), left, right))


def minimum_certified(outer_order, inner_order, offset):
    """Lower bound valid for every open radius ratio 0 < r < 1."""
    outer = cosine_entries(outer_order, range(2, outer_order+1, 2))
    inner = cosine_entries(inner_order, range(2, inner_order+1, 2))
    cross_order = max(outer_order, inner_order)
    assert cross_order % min(outer_order, inner_order) == 0
    cross = cosine_entries(cross_order, range(offset, cross_order+1, 2))
    outer_end = len(outer)
    inner_end = outer_end + len(inner)
    total = inner_end + len(cross)
    events = []
    for outer_id, outer_entry in enumerate(outer):
        outer_index, outer_cosine = outer_entry
        for inner_id, (inner_index, inner_cosine) in enumerate(inner, outer_end):
            if outer_index*inner_order < inner_index*outer_order:
                ratio_squared = divide_positive(squared_chord(outer_cosine),
                                                squared_chord(inner_cosine))
                add_collision(events, outer_id, inner_id, (sqrt_interval(ratio_squared),))
        for cross_id, cross_entry in enumerate(cross, inner_end):
            add_collision(events, outer_id, cross_id,
                          outer_cross_roots(outer_entry, outer_order, cross_entry, cross_order))
    for inner_id, inner_entry in enumerate(inner, outer_end):
        for cross_id, cross_entry in enumerate(cross, inner_end):
            add_collision(events, inner_id, cross_id,
                          outer_cross_roots(inner_entry, inner_order, cross_entry, cross_order),
                          reciprocal=True)

    # An equality can occur only within its certified closed interval. Connected
    # components in the graph of possible equalities give a valid lower bound.
    events.sort()
    active = []
    minimum = total
    for lower, upper, left, right in events:
        active = [event for event in active if event[0] >= lower]
        active.append((upper, left, right))
        if total-len(active) >= minimum:
            continue
        parent = list(range(total))
        components = total
        for _, a, b in active:
            while parent[a] != a:
                a = parent[a]
            while parent[b] != b:
                b = parent[b]
            if a != b:
                parent[a] = b
                components -= 1
        minimum = min(minimum, components)
    return minimum


def primitive_costs():
    lengths = (perimeter for perimeter in range(2, 100)
               for x in range(1, perimeter) if gcd(x, perimeter) == 1
               for _ in range(2))
    costs = list(accumulate(lengths, initial=0))
    assert costs[-1] > 2197
    return costs


def main():
    cap_costs = primitive_costs()
    def cap(order):
        # Number of charged directions plus up to one point per curvature arc.
        return (bisect_right(cap_costs, order)-1) + 2

    equal_exceptions = [(m, m) for m in range(3, 2197) if m//2 < 3*cap(m)]
    unequal_exceptions = [(outer, inner) for outer in range(4, 729)
                          for inner in range(3, outer) if outer % inner == 0
                          and outer-cap(outer) < (outer+inner)//2]
    print(f'Bounds leave {len(equal_exceptions)} equal-order pairs and '
          f'{len(unequal_exceptions)} unequal-order pairs.', flush=True)
    failures = []
    checked = 0
    orders = equal_exceptions + unequal_exceptions + [(b, a) for a, b in unequal_exceptions]
    tight = []
    for outer, inner in orders:
        for offset in (0, 1):
            lower = minimum_certified(outer, inner, offset)
            target = (outer+inner)//2
            if lower < target:
                failure = outer, inner, offset, lower, target
                failures.append(failure)
                print(f'Uncertified (outer, inner, offset, lower, target) {failure}', flush=True)
            if lower == target:
                tight.append((outer, inner, offset, target))
            checked += 1
        if checked % 100 == 0:
            print(f'Checked {checked} radius families.', flush=True)
    print(f'Checked {checked} radius families. Uncertified cases {len(failures)}.', flush=True)
    print(f'Cases with lower certificate equal to the target {tight}.', flush=True)
    return bool(failures)


if __name__ == '__main__':
    sys.exit(main())
