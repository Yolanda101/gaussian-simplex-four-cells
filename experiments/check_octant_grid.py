"""Exhaust the balanced four-label partitions of the eight Gaussian octants."""

from collections import Counter
from fractions import Fraction


def matchings(vertices):
    """Generate unordered perfect matchings once each."""
    if not vertices:
        yield ()
        return
    first, *others = vertices
    for partner in others:
        remaining = [vertex for vertex in others if vertex != partner]
        for rest in matchings(remaining):
            yield ((first, partner), *rest)


def distance_spectrum(matching):
    return tuple(sorted(bin(a ^ b).count("1") for a, b in matching))


def agreement(distances, p):
    q = 1 - p
    return p**3 + sum(p ** (3 - d) * q**d for d in distances) / 4


def main():
    counts = Counter(distance_spectrum(m) for m in matchings(range(8)))
    assert sum(counts.values()) == 105
    best = (1, 1, 1, 1)
    runner_up = (1, 1, 1, 3)
    assert counts[best] == 9 and counts[runner_up] == 8
    assert (1, 1, 1, 2) not in counts
    for p in (Fraction(51, 100), Fraction(2, 3), Fraction(99, 100)):
        ranking = sorted(counts, key=lambda ds: agreement(ds, p), reverse=True)
        assert ranking[:2] == [best, runner_up]
        assert agreement(best, p) == p**2
        assert agreement(best, p) - agreement(runner_up, p) == (1 - p) * (2 * p - 1) / 4
    p = Fraction(2, 3)
    print("105 balanced octant matchings; 9 optimal and 8 runner-up.")
    print(f"rho = 1/2: maximum {agreement(best, p)}, runner-up {agreement(runner_up, p)}.")


if __name__ == "__main__":
    main()
