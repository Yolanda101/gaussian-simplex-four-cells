"""Outward rational interval certificate for tetrahedron vs balanced binary cuts.

All assertions below use integer or fractional arithmetic. Decimal printouts
are for display only. Run with Python 3.9+ using the standard library.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt

SCALE = 10**32


class I:
    def __init__(self, lo, hi=None):
        if isinstance(lo, I):
            self.lo, self.hi = lo.lo, lo.hi
            return
        lo, hi = F(lo), F(lo if hi is None else hi)
        assert lo <= hi
        self.lo = F((lo * SCALE).__floor__(), SCALE)
        self.hi = F((hi * SCALE).__ceil__(), SCALE)

    def __add__(self, x):
        x = I(x)
        return I(self.lo + x.lo, self.hi + x.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, x):
        return self + (-I(x))

    def __rsub__(self, x):
        return I(x) + (-self)

    def __mul__(self, x):
        x = I(x)
        corners = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return I(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = I(x)
        assert x.lo * x.hi > 0
        return self * I(1/x.hi, 1/x.lo)

    def __rtruediv__(self, x):
        return I(x) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        if n == 0:
            return I(1)
        if n % 2:
            return I(self.lo**n, self.hi**n)
        lower_abs = 0 if self.lo <= 0 <= self.hi else min(abs(self.lo), abs(self.hi))
        return I(lower_abs**n, max(abs(self.lo), abs(self.hi))**n)


def sqrt(x):
    x = I(x)
    assert x.lo >= 0
    a = isqrt((x.lo * SCALE**2).__floor__())
    b = isqrt((x.hi * SCALE**2).__floor__())
    return I(F(a, SCALE), F(b+1, SCALE))


def atan(x):
    x = I(x)
    assert 0 < x.lo <= x.hi < 1
    total = sum(((-1)**j) * x**(2*j+1) / (2*j+1) for j in range(26))
    next_term = x**53 / 53
    return I(total.lo, (total + next_term).hi)


pi = 16*atan(F(1,5)) - 4*atan(F(1,239))
root2 = sqrt(2)
beta = pi/4 + atan((root2-1)/(root2+1))
sin_beta, cos_beta = sqrt(F(2,3)), sqrt(F(1,3))
normalization = sqrt(2*pi)**3
cache = lru_cache(maxsize=None)


@cache
def angular(i, j):
    if i % 2:
        return I(0)
    if i >= 2:
        boundary = 2*sin_beta**(i-1)*cos_beta**(j+1)
        return ((i-1)*angular(i-2,j) - boundary) / (i+j)
    if j >= 2:
        boundary = 2*sin_beta*cos_beta**(j-1)
        return ((j-1)*angular(0,j-2) + boundary) / j
    return 2*(beta if j == 0 else sin_beta)


@cache
def radial(m):
    if m == 0:
        return I(1)
    if m == 1:
        return sqrt(pi/2)
    return m*radial(m-2)


@cache
def face_moment(a,b,c):
    return ((-1)**b * angular(a+b,c) * radial(a+b+c)
            / (normalization * root2**(a+b)))


def hermite(n):
    for h in range(n//2+1):
        coefficient = (-1)**h*factorial(n)//(factorial(h)*2**h*factorial(n-2*h))
        yield n-2*h, coefficient


@cache
def face(a,b,c):
    return sum(u*v*w*face_moment(i,j,k)
               for i,u in hermite(a) for j,v in hermite(b) for k,w in hermite(c))


def cell(a,b,c):
    if a == b == c == 0:
        return I(F(1,4))
    if a == 0:
        return cell(b,c,a)
    return (face(a-1,b,c)+face(a-1,c,b))/root2


def energy(j):
    total = I(0)
    for a in range(j+1):
        for b in range(j-a+1):
            c = j-a-b
            total += cell(a,b,c)**2 / (factorial(a)*factorial(b)*factorial(c))
    return 4*total


if __name__ == '__main__':
    lower = list(map(F, ['0.35320','0.10132','0.03848','0.03377','0.01739','0.01801']))
    quadrant = [1/pi, 1/pi**2, 1/(6*pi), 1/(3*pi**2), 3/(40*pi), 8/(45*pi**2)]
    for j, m in enumerate(lower, 1):
        actual = energy(j)
        assert actual.lo > m
        if j > 1:
            assert m <= quadrant[j-1].lo
        print(f'level {j}: tetrahedron {float(actual.lo):.10f}, rational minorant {m}')
    cutoff = F(23,27)
    polynomial = F(1,4) + sum(m*cutoff**j for j,m in enumerate(lower,1))
    gap = polynomial - (6*beta/pi - 1)**2
    assert gap.lo > F(8,10000)
    print(f'Certified endpoint gap > 0.0008 (approx. {float(gap.lo):.10f}).')
