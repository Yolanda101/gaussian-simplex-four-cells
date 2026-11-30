"""Exact rational bounds for the four intervals in the median-ball comparison."""

from fractions import Fraction as Q
from math import factorial


def exp_minus_lower(x):
    return sum((-x) ** j / factorial(j) for j in range(12))


def sin_lower(x):
    return sum((-1) ** j * x ** (2 * j + 1) / factorial(2 * j + 1) for j in range(4))


def gaussian_radial_integral(a, last):
    return sum((-a / 2) ** j / (factorial(j) * (2 * j + 3)) for j in range(last + 1))


def decimal_floor(value, places=5):
    return (value.numerator * 10**places // value.denominator) / 10**places


def main():
    pi_lower = Q(314159, 100000)
    pi_upper = Q(314160, 100000)
    # Machin's identity pi = 16 arctan(1/5) - 4 arctan(1/239).
    def arctan_partial(x, last):
        return sum((-1) ** j * x ** (2 * j + 1) / (2 * j + 1) for j in range(last + 1))

    assert pi_lower < 16 * arctan_partial(Q(1, 5), 7) - 4 * arctan_partial(Q(1, 239), 2)
    assert 16 * arctan_partial(Q(1, 5), 6) - 4 * arctan_partial(Q(1, 239), 1) < pi_upper
    a_lower, a_upper = Q(236, 100), Q(237, 100)
    assert 8 * a_lower**3 * gaussian_radial_integral(a_lower, 12) ** 2 < pi_lower
    assert 8 * a_upper**3 * gaussian_radial_integral(a_upper, 11) ** 2 > pi_upper
    print("Squared median is strictly between 2.36 and 2.37.")
    intervals = [
        (Q(3, 5), Q(13, 20), Q(71, 100)),
        (Q(13, 20), Q(3, 4), Q(85, 100)),
        (Q(3, 4), Q(9, 10), Q(113, 100)),
        (Q(9, 10), Q(1), None),
    ]
    for left, right, asin_upper in intervals:
        factor = a_lower / left + 1 - 1 / left**2
        assert factor > 0
        lower = factor * exp_minus_lower(a_upper / (1 + left))
        if asin_upper is None:
            upper = Q(2, 3)
        else:
            assert asin_upper < pi_lower / 2 and sin_lower(asin_upper) > right
            upper = (1 + 2 * asin_upper / pi_lower) / 3
        assert lower > upper
        print(f"[{left}, {right}]  gap > {decimal_floor(lower - upper):.5f}")


if __name__ == "__main__":
    main()
