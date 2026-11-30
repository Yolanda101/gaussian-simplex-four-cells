"""Extend the full quartile-grid comparison to correlations arbitrarily close to one."""
from fractions import Fraction as F

from check_product import beta, pi
from check_unrestricted_grid import four_color_upper, ordered_subsets, profile_maxima
from quartile_angle_weights import angle_weights


def main():
    # The Gaussian rotation crossing bound for the tetrahedron is c * angle.
    slope = F(581, 1000)
    assert (6 * beta / pi**2).hi < slope
    start = F(9, 50)
    step = F(3, 400)
    stop = 2 * start
    assert start + 24 * step == stop
    assert 1 - stop**2 / 2 + stop**4 / 24 < F(24, 25)
    layers = [ordered_subsets(k) for k in range(4)]
    gaps = []
    for j in range(24):
        left = start + j * step
        upper = four_color_upper(profile_maxima(angle_weights(left), layers))
        # Grid stability decreases with angle. The tetrahedral lower line also decreases.
        gap = 1 - slope * (left + step) - upper
        assert gap > 0, (left, upper)
        gaps.append(gap)
    print(f"24 angle intervals verified, minimum certified endpoint margin {float(min(gaps)):.9f}.")
    print("Angle subadditivity extends the strict loss bound to 0 < theta <= 9/25.")
    print("Together with check_unrestricted_grid.py this covers every 0 < rho < 1.")


if __name__ == '__main__':
    main()
