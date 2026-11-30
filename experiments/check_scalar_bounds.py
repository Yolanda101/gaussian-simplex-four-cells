"""Rational interval checks for Radial-Labels.md and Quartile-Slabs.md.

Run python3 experiments/check_scalar_bounds.py from the project directory.
Only the local interval arithmetic and the Python standard library are used.
"""

from fractions import Fraction as F
from math import factorial
from pathlib import Path
from runpy import run_path


intervals = run_path(str(Path(__file__).with_name("check_product.py")))
I, pi, sqrt = intervals['I'], intervals['pi'], intervals['sqrt']


def exp_negative(x):
    """Enclose exp(-x) for 0 <= x <= 2 by two Taylor polynomials."""
    x = I(x)
    assert 0 <= x.lo <= x.hi <= 2
    low = sum((-1)**j * x**j / factorial(j) for j in range(22))
    high = low + x**22 / factorial(22)
    return I(low.lo, high.hi)


def normal_cdf(x):
    x = I(x)
    assert 0 <= x.lo <= x.hi <= 1

    def term(j):
        return x**(2*j+1) / (2**j * factorial(j) * (2*j+1))

    low = sum((-1)**j * term(j) for j in range(12))
    integral = I(low.lo, (low + term(12)).hi)
    return F(1,2) + integral / sqrt(2*pi)


def positive(name, value):
    assert value.lo > 0, name
    print(f'{name}: positive (lower endpoint {float(value.lo):.8f})')


if __name__ == '__main__':
    a0, a1 = F(67,100), F(68,100)
    c0, c1 = a0**2, a1**2
    b, d, e = F(7,10), F(9,10), F(91,100)
    positive('lower quantile bracket', F(3,4) - normal_cdf(a0))
    positive('upper quantile bracket', normal_cdf(a1) - F(3,4))

    first = 2*exp_negative(c1) / sqrt(1+b*b)**3
    second = (2*exp_negative(c1/(1+b*b)) / sqrt(1+d*d)**3
              * (1+2*c0*b*b/(1+d*d)))
    positive('radial derivative, first interval', first - 1/(pi*sqrt(1-b*b)))
    positive('radial derivative, second interval', second - 1/(pi*sqrt(1-d*d)))
    positive('radial endpoint sign', 2*d*exp_negative(c1/(1+d*d))/sqrt(1+d*d)-1)
    positive('radial perimeter gap', sqrt(2)*exp_negative(c1/2)-1)

    upper_k = exp_negative(c0/(1+b)) - exp_negative(c1/(2*(1-b*b)))
    positive('slab derivative, small interval', F(1,6)-upper_k)
    lower_ratio = pi*c0*b*exp_negative(c1/(2*(1-b*b)))/sqrt(1-b*b)**3
    positive('slab derivative, middle interval', lower_ratio-1)
    assert c1 / (2*(1-e*e)) < F(3,2)
    lower_k = exp_negative(c1/(1+e)) - exp_negative(c0/(2*(1-e*e)))
    positive('slab derivative, large interval', lower_k-F(1,2))
