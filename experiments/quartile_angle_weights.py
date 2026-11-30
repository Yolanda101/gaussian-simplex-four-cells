"""Outward transition probabilities on the Gaussian quartile grid, rho=cos(theta).

All bounds use integer or rational arithmetic.  The angle is in radians.
Successive calls share integral prefixes at a spacing of 1/4096.
"""
from fractions import Fraction as F

from check_product import I, pi, sqrt
from check_quartile_maps import INDICES, SCALE, cdf


UNIT = 10**24
STEPS = 4096
QUARTILE = I(F(67448975019, 10**11), F(67448975020, 10**11))
PHI_ZERO = 1 / sqrt(2*pi)
assert cdf(QUARTILE.lo, PHI_ZERO).hi < F(3, 4) < cdf(QUARTILE.hi, PHI_ZERO).lo
assert 1 < 5 * (QUARTILE**2 / 2).lo


def ceiling(n, d):
    return -(-n // d)


def fixed(x):
    return (x.lo * UNIT).__floor__(), (x.hi * UNIT).__ceil__()


Q_SQUARED = fixed(QUARTILE**2)


def cos_bounds(t):
    """Alternating cosine truncations at degrees 24 and 26, on [0, 3/2]."""
    t_lo, t_hi = fixed(I(t))
    square_lo = t_lo*t_lo // UNIT
    square_hi = ceiling(t_hi*t_hi, UNIT)
    term_lo = term_hi = low = high = UNIT
    for n in range(1, 14):
        divisor = UNIT * (2*n) * (2*n-1)
        term_lo = term_lo * square_lo // divisor
        term_hi = ceiling(term_hi * square_hi, divisor)
        if n % 2:
            low -= term_hi
            if n != 13:
                high -= term_lo
        else:
            low += term_lo
            high += term_hi
    return max(0, low), min(UNIT, high)


def exp_neg(x_lo, x_hi):
    """Bound exp(-x), using e>2 for the tail and seven squarings otherwise."""
    if x_lo >= 80*UNIT:
        return 0, 1  # 2**80 > UNIT
    crosses_tail = x_hi > 80*UNIT
    x_hi = min(x_hi, 80*UNIT)
    y_lo, y_hi = x_lo // 128, ceiling(x_hi, 128)
    term_lo = term_hi = low = high = UNIT
    for n in range(1, 20):
        term_lo = term_lo * y_lo // (n*UNIT)
        term_hi = ceiling(term_hi * y_hi, n*UNIT)
        if n % 2:
            low -= term_hi
            if n != 19:
                high -= term_lo
        else:
            low += term_lo
            high += term_hi
    low = max(0, low)
    for _ in range(7):
        low, high = low*low // UNIT, ceiling(high*high, UNIT)
    return (0 if crosses_tail else low), min(UNIT, high)


def exponential_ratio(den_lo, den_hi):
    """Bound exp(-q²/den), assigning the value zero when den=0."""
    q_lo, q_hi = Q_SQUARED
    if den_hi == 0:
        return 0, 0
    x_lo = q_lo * UNIT // den_hi
    x_hi = ceiling(q_hi*UNIT, den_lo) if den_lo else 81*UNIT
    return exp_neg(x_lo, x_hi)


def integrands(t):
    cos_lo, cos_hi = cos_bounds(t)
    sin_sq_lo = UNIT - ceiling(cos_hi*cos_hi, UNIT)
    sin_sq_hi = UNIT - cos_lo*cos_lo // UNIT
    return (exponential_ratio(UNIT+cos_lo, UNIT+cos_hi),
            exponential_ratio(UNIT-cos_hi, UNIT-cos_lo),
            exponential_ratio(2*sin_sq_lo, 2*sin_sq_hi))


_nodes = [integrands(F(0))]
_sums = [((0, 0), (0, 0), (0, 0))]


def angular_integrals(theta):
    """Integrals for equal, opposite, and mixed finite nonzero/zero cuts.

    Each integrand is exp(-A/u²), where A=q²/2>1/5 and u is sin(t),
    sin(t/2), or cos(t/2).  For w=A/u² and |u'|, |u''|<=1,
    |f''| <= (4w³+6w²)e^-w/A + 2w^(3/2)e^-w/sqrt(A) < 200.
    Indeed w^j e^-w <= j! and w^(3/2) <= 1+w².  At u=0 the
    function extends smoothly by zero.  The composite trapezoid error
    is therefore <= 200 theta / (12 STEPS²), also for a short final step.
    """
    full = (theta * STEPS).__floor__()
    while len(_nodes) <= full:
        next_values = integrands(F(len(_nodes), STEPS))
        _sums.append(tuple((s[0]+a[0]+b[0], s[1]+a[1]+b[1])
                           for s, a, b in zip(_sums[-1], _nodes[-1], next_values)))
        _nodes.append(next_values)
    end_width = theta - F(full, STEPS)
    final = integrands(theta) if end_width else _nodes[full]
    error = 200*theta / (12*STEPS**2)
    integrals = []
    for s, a, b in zip(_sums[full], _nodes[full], final):
        lo = F(s[0], 2*STEPS*UNIT) + end_width * F(a[0]+b[0], 2*UNIT)
        hi = F(s[1], 2*STEPS*UNIT) + end_width * F(a[1]+b[1], 2*UNIT)
        integrals.append(I(max(0, lo-error), min(theta, hi+error)))
    return integrals


def one_dimensional(theta):
    """The 4-by-4 joint quartile transition masses, in units of UNIT.

    For finite cuts a,b, differentiating the bivariate Gaussian CDF in
    rho gives its joint density at (a,b). This follows by integrating
    the density identity ∂_rho phi_rho = ∂_x∂_y phi_rho over the two
    lower half-lines. At rho=cos(t), d rho/dt cancels the prefactor
    1/sin(t), and the value at t=0 is min(Phi(a),Phi(b)).
    """
    theta = F(theta)
    if not 0 < theta <= F(3, 2):
        raise ValueError("angle must be in (0, 3/2] radians")
    same, opposite, mixed = angular_integrals(theta)
    def corner(i, j):
        marginal = I(F(min(i, j), 4))
        if i in (0, 4) or j in (0, 4):
            return marginal
        if i == j:
            integral = I(theta) if i == 2 else same
        else:
            integral = mixed if 2 in (i, j) else opposite
        return marginal - integral/(2*pi)
    corners = [[corner(i, j) for j in range(5)] for i in range(5)]
    masses = []
    for i in range(4):
        row = []
        for j in range(4):
            lo, hi = fixed(corners[i+1][j+1] + corners[i][j]
                           - corners[i+1][j] - corners[i][j+1])
            row.append((max(0, lo), min(UNIT//4, hi)))
        masses.append(row)
    return masses


def angle_weights(theta):
    """Enclose all three-coordinate masses at rho=cos(theta), scaled by SCALE."""
    masses = one_dimensional(theta)
    weights = {}
    divisor = UNIT**3
    for u in INDICES:
        for v in INDICES:
            a, b, c = (masses[i][j] for i, j in zip(u, v))
            weights[u, v] = (a[0]*b[0]*c[0]*SCALE // divisor,
                             ceiling(a[1]*b[1]*c[1]*SCALE, divisor))
    return weights
