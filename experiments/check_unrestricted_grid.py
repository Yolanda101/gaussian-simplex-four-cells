"""Certified upper bounds on all balanced 4x4x4 quartile-grid partitions."""
from fractions import Fraction as F
from itertools import combinations, product

from check_product import energy
from check_quartile_maps import CUTOFF, INDICES, SCALE, grid_weights


def magnitude_layer(cell):
    return sum(index in (0, 3) for index in cell)


def chamber_score(cell):
    return sum(a * b for a, b in zip((7, 4, 1), cell))


def reflections(cell):
    """Reflections across x_i=0 and x_i=+/-x_j, acting on cell indices."""
    for i in range(3):
        image = list(cell)
        image[i] = 3 - cell[i]
        yield tuple(image)
    for i, j in combinations(range(3), 2):
        image = list(cell)
        image[i], image[j] = cell[j], cell[i]
        yield tuple(image)
        image[i], image[j] = 3 - cell[j], 3 - cell[i]
        yield tuple(image)


def ordered_subsets(layer):
    cells = sorted((c for c in INDICES if magnitude_layer(c) == layer),
                   key=chamber_score, reverse=True)
    required = {c: tuple(y for y in reflections(c) if chamber_score(y) > chamber_score(c))
                for c in cells}
    result = []

    def extend(i, chosen):
        if i == len(cells):
            result.append(tuple(sorted(chosen)))
            return
        extend(i + 1, chosen)
        c = cells[i]
        if len(chosen) < 16 and all(y in chosen for y in required[c]):
            extend(i + 1, chosen | {c})

    extend(0, set())
    return result


def profile_maxima(weights, layers):
    def joint(left, right):
        return sum(weights[u,v][1] for u in left for v in right)

    internal = [[joint(x,x) for x in layer] for layer in layers]
    cross = {(i,j): [[2*joint(x,y) for y in layers[j]] for x in layers[i]]
             for i,j in combinations(range(4), 2)}
    last_by_size = [[d for d, subset in enumerate(layers[3]) if len(subset) == size]
                    for size in range(9)]
    best = {}
    shapes = 0
    for a, first in enumerate(layers[0]):
        for b, second in enumerate(layers[1]):
            for c, third in enumerate(layers[2]):
                left = 16 - len(first) - len(second) - len(third)
                if not 0 <= left <= 8:
                    continue
                profile = len(first), len(second), len(third), left
                base = (internal[0][a] + internal[1][b] + internal[2][c]
                        + cross[0,1][a][b] + cross[0,2][a][c] + cross[1,2][b][c])
                for d in last_by_size[left]:
                    shapes += 1
                    value = (base + internal[3][d] + cross[0,3][a][d]
                             + cross[1,3][b][d] + cross[2,3][c][d])
                    best[profile] = max(best.get(profile, 0), value)
    assert shapes == 9714 and len(best) == 729
    return best


def four_color_upper(best):
    capacities = (8,24,24,8)
    profiles = list(best.items())
    pairs = {}
    for i,(first, sx) in enumerate(profiles):
        for second, sy in profiles[i:]:
            xy = tuple(a+b for a,b in zip(first, second))
            if all(a <= b for a,b in zip(xy, capacities)):
                pairs[xy] = max(pairs.get(xy, 0), sx+sy)
    maximum = 0
    for profile, value in pairs.items():
        rest = tuple(a-b for a,b in zip(capacities, profile))
        if rest in pairs:
            maximum = max(maximum, value + pairs[rest])
    return F(maximum, SCALE)


def main():
    layers = [ordered_subsets(k) for k in range(4)]
    assert list(map(len, layers)) == [10,92,82,10]
    rho = F(1,2)
    truncated, linear = grid_weights(rho)
    upper = four_color_upper(profile_maxima(truncated, layers)) + F(3,4)*rho**(CUTOFF+1)
    first = four_color_upper(profile_maxima(linear, layers))
    assert upper == F(451115075413575,10**15)
    assert first == F(339301815072,10**12)
    print("All balanced 4x4x4 grid partitions: 9714 root-ordered single colors; 729 profiles.")
    print(f"Certified S(1/2) <= {float(upper):.15f} and a1 <= {float(first):.12f}.")
    coefficients = list(map(F, ["0.35320","0.10132","0.03848","0.03377","0.01739","0.01801"]))
    assert first < coefficients[0]
    assert upper < F(1,4) + coefficients[0]*rho + coefficients[1]*rho**2
    # Every value comes from a rational outward interval for the tetrahedron.
    minorants = [energy(k).lo for k in range(1,25)]
    assert all(x >= 0 for x in minorants)
    def tetra_lower(r):
        return F(1,4) + sum(c*r**k for k,c in enumerate(minorants,1))
    def curvature(r):
        return sum(k*(k-1)*c*r**(k-2) for k,c in enumerate(minorants,1) if k >= 2)
    anchors = [(F(i,100), 55) for i in range(55, 86, 5)]
    anchors += [(F(7,8), 100), (F(9,10), 100), (F(37,40), 100), (F(19,20), 180), (F(24,25), 180)]
    previous_r, previous_gap = rho, tetra_lower(rho) - upper
    for r, cutoff in anchors:
        weights, _ = grid_weights(r, cutoff)
        bound = four_color_upper(profile_maxima(weights, layers)) + F(3,4)*r**(cutoff+1)
        gap = tetra_lower(r) - bound
        chord_error = curvature(r)*(r-previous_r)**2 / 8
        assert min(previous_gap, gap) > chord_error
        print(f"rho = {float(r):.3f}, full-grid upper {float(bound):.10f}, "
              f"tetrahedral minorant {float(tetra_lower(r)):.10f}.")
        previous_r, previous_gap = r, gap
    print("All balanced quartile-grid partitions are strictly below the regular tetrahedron "
          "throughout 0 < rho <= 0.96.")



if __name__ == "__main__":
    main()
