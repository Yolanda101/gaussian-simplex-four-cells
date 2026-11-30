"""Certified search on the Gaussian quartile grid at rho=1/2 with even-sign symmetry.

Run next to check_product.py, whose interval arithmetic rounds outwards.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial

from check_product import I, pi, sqrt

CUTOFF = 12
SCALE = 10**13
BITS = tuple(product(range(2), repeat=3))
INDICES = tuple(product(range(4), repeat=3))


def exp_negative(x):
    """Alternating upper and lower Taylor sums for 0 <= x <= 1."""
    x = I(x)
    assert 0 <= x.lo <= x.hi < 1
    total = sum((-1)**k * x**k / factorial(k) for k in range(15))
    return I((total - x**15 / factorial(15)).lo, total.hi)


def cdf(x, phi0):
    """Enclose Phi(x) for rational x in (0,1)."""
    x = I(x)
    def term(k):
        return x**(2*k+1) / (2**k * factorial(k) * (2*k+1))
    total = sum((-1)**k * term(k) for k in range(15))
    return I(F(1, 2)) + phi0 * I((total - term(15)).lo, total.hi)


def hermite_boundary(x, density, cutoff):
    if x is None:
        return [I(0)] * cutoff
    sequence = [I(1), x]
    for n in range(1, cutoff - 1):
        sequence.append(x * sequence[-1] - n * sequence[-2])
    return [density * value for value in sequence]


def grid_weights(rho=F(1,2), cutoff=CUTOFF):
    zero = I(0)
    phi0 = 1 / sqrt(2*pi)
    quartile = I(F(67448975019, 10**11), F(67448975020, 10**11))
    assert cdf(quartile.lo, phi0).hi < F(3, 4) < cdf(quartile.hi, phi0).lo
    phi_q = phi0 * exp_negative(quartile**2 / 2)
    cuts = [(None, zero), (-quartile, phi_q), (zero, phi0), (quartile, phi_q), (None, zero)]
    boundaries = [hermite_boundary(x, density, cutoff) for x, density in cuts]
    moments = [[I(F(1,4))] + [a-b for a,b in zip(left, right)]
               for left, right in zip(boundaries, boundaries[1:])]
    def weighted_product(n, x, y):
        coefficient = rho**n / factorial(n)
        term = x * y
        return I(coefficient*term.lo, coefficient*term.hi)
    d = [[sum(weighted_product(n, x, y) for n,(x,y) in enumerate(zip(left, right)))
          for right in moments] for left in moments]
    # Round to fixed-point integers to accelerate the exhaustive part.
    weights = {}
    linear = {}
    for u in INDICES:
        for v in INDICES:
            mass = d[u[0]][v[0]] * d[u[1]][v[1]] * d[u[2]][v[2]]
            weights[u, v] = ((mass.lo*SCALE).__floor__(), (mass.hi*SCALE).__ceil__())
            first = sum(moments[i][1] * moments[j][1] for i,j in zip(u,v)) / 256
            linear[u,v] = ((first.lo*SCALE).__floor__(), (first.hi*SCALE).__ceil__())
    return weights, linear


def grid_index(mag, sign):
    # Sign bit 1 means negative. Magnitude bit 1 means outer quartile.
    return tuple(1-a if b else 2+a for a,b in zip(mag,sign))


def label(sign, choice):
    if sum(sign) % 2 == 0:
        return sign
    return tuple(s ^ (i == choice) for i,s in enumerate(sign))


def contributions(weights, first_mag, second_mag, first_choice, second_choice):
    lo, hi = 0, 0
    for first in BITS:
        for second in BITS:
            if label(first, first_choice) == label(second, second_choice):
                a,b = weights[grid_index(first_mag,first), grid_index(second_mag,second)]
                lo += a
                hi += b
    return lo, hi


def equivariant_upper(weights):
    """Maximize the rounded upper energy over all Klein-four equivariant maps."""
    even = [bits for bits in BITS if sum(bits) % 2 == 0]
    orbits = [(mag, parity) for mag in BITS for parity in range(2)]
    n = len(orbits)
    diagonal = 0
    edges = {}

    for i, (mag, parity) in enumerate(orbits):
        for j, (other_mag, other_parity) in enumerate(orbits[:i + 1]):
            difference_weights = [0] * 4
            for sign in BITS:
                if sum(sign) % 2 != parity:
                    continue
                for other_sign in BITS:
                    if sum(other_sign) % 2 != other_parity:
                        continue
                    # Toggle the first bit on odd orbits, to index both orbits by V.
                    delta = (sign[0] ^ other_sign[0] ^ parity ^ other_parity,
                             sign[1] ^ other_sign[1], sign[2] ^ other_sign[2])
                    pair = grid_index(mag, sign), grid_index(other_mag, other_sign)
                    difference_weights[even.index(delta)] += weights[pair][1]
            if i == j:
                diagonal += difference_weights[0]
            else:
                edges[i, j] = edges[j, i] = [2 * w for w in difference_weights]

    # Variable order only affects execution time. Favor strong edges to fixed variables.
    order = []
    while len(order) < n:
        def priority(i):
            return sum((100 if j in order else 1) * (max(edges[i,j])-min(edges[i,j]))
                       for j in range(n) if i != j)
        order.append(max((i for i in range(n) if i not in order), key=priority))
    edges = {(i,j): edges[order[i],order[j]] for i in range(n) for j in range(n) if i != j}
    undecided_pairs = [sum(max(edges[i,j]) for i in range(k,n) for j in range(k,i))
                       for k in range(n+1)]
    best = 0
    visits = 0

    def search(i, fixed, unaries):
        nonlocal best, visits
        visits += 1
        bound = fixed + undecided_pairs[i] + sum(max(u) for u in unaries)
        if bound <= best:
            return
        if i == n:
            best = fixed
            return
        for choice in range(1 if i == 0 else 4):
            next_unaries = []
            for j, unary in enumerate(unaries[1:], i + 1):
                pair = edges[i,j]
                next_unaries.append(tuple(unary[t] + pair[choice ^ t] for t in range(4)))
            search(i+1, fixed+unaries[0][choice], next_unaries)

    search(0, diagonal, [(0,0,0,0)] * n)
    return best, visits


def main():
    weights, linear = grid_weights()
    table = {}
    for i, first_mag in enumerate(BITS):
        for j in range(i + 1):
            second_mag = BITS[j]
            for a,b in product(range(3), repeat=2):
                lower,upper = contributions(weights, first_mag, second_mag, a, b)
                factor = 1 if i == j else 2
                table[i,j,a,b] = (factor*lower, factor*upper)
    pairs = [(i,j) for i in range(8) for j in range(i+1)]
    best_upper = best_lower = 0
    for choices in product(range(3), repeat=8):
        entries = [table[i,j,choices[i],choices[j]] for i,j in pairs]
        best_lower = max(best_lower, sum(lo for lo,hi in entries))
        best_upper = max(best_upper, sum(hi for lo,hi in entries))
    equivariant_best, visits = equivariant_upper(weights)
    assert best_upper == equivariant_best
    lower = F(best_lower, SCALE)
    # Every omitted three-dimensional Hermite product has degree >= CUTOFF+1.
    upper = F(best_upper, SCALE) + F(3, 4 * 2**(CUTOFF+1))
    assert upper < F(45967,100000)
    first_raw, visits_first = equivariant_upper(linear)
    a1 = F(first_raw, SCALE)
    print(f"Uniform first Hermite level <= {a1} ({float(a1):.11f}); {visits_first} nodes.")
    assert a1 < F(35320, 100000)
    coefficients = list(map(F, ["0.35320", "0.10132", "0.03848", "0.03377", "0.01739", "0.01801"]))
    half, end = F(1,2), F(11,20)
    lower_quadratic = F(1,4) + coefficients[0]*half + coefficients[1]*half**2
    assert lower_quadratic > upper
    def tetra_minorant(r):
        return F(1,4) + sum(c*r**j for j,c in enumerate(coefficients,1))
    def tetra_minorant_derivative(r):
        return sum(j*c*r**(j-1) for j,c in enumerate(coefficients,1))
    assert tetra_minorant_derivative(end) < F(3,4)
    assert tetra_minorant(end) > upper + F(3,4)*(end**2-half**2)
    print("The full family is strictly below the regular tetrahedron for 0 < rho <= 11/20.")

    print(f"All {3**8} parity corrections and all {4**15} equivariant cases "
          f"(modulo uniform shifts): best in [{float(lower):.10f}, {float(upper):.10f}].")
    print(f"Certified branch-and-bound visited {visits} partial assignments.")
    print(f"Exact rational interval: [{lower}, {upper}].")


if __name__ == "__main__":
    main()
