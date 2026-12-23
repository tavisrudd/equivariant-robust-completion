#!/usr/bin/env python3
"""Compute the configurations of the empty-fixed-line figure in figure.js.

Invariant eight-arcs of PG(2,25) with two fixed points, normalized as in
Proposition 5.3: A=[0:0:1], B=[0:1:0] and the pair [1:w:w], [1:-w:-w] with
w^2=2, plus two further conjugate pairs. Everything is computed from the
definitions in exact arithmetic. The configurations are illustrations; the
paper prints none. The script also checks the statements of the paper that
concern this profile: the minimum 32, the five orbit sizes of the equality
cases, E=17, M=12, N=10, the balance on every empty line and B>=18.

  python3 carrier_data.py            rewrite the data block of figure.js
  python3 carrier_data.py --check    fail if the block is not what this computes
"""
import argparse
import itertools
import json
from pathlib import Path

P = 5
FIGURE = Path(__file__).with_name('figure.js')
BEGIN, END = '// data:begin (carrier_data.py)\n', '// data:end\n'


# F_25 = F_5[w]/(w^2-2); the element a+bw is the integer a+5b.
def add(x, y):
    return (x % P + y % P) % P + P * ((x // P + y // P) % P)


def neg(x):
    return (-(x % P)) % P + P * ((-(x // P)) % P)


def mul(x, y):
    a, b, c, d = x % P, x // P, y % P, y // P
    return (a * c + 2 * b * d) % P + P * ((a * d + b * c) % P)


ADD = [[add(x, y) for y in range(25)] for x in range(25)]
MUL = [[mul(x, y) for y in range(25)] for x in range(25)]
NEG = [neg(x) for x in range(25)]
INV = [0] + [next(y for y in range(25) if mul(x, y) == 1) for x in range(1, 25)]
CONJ = [x % P + P * ((-(x // P)) % P) for x in range(25)]


def normal(v):
    lead = next((c for c in v if c), 0)
    if not lead:
        raise ValueError('zero vector')
    k = INV[lead]
    return tuple(MUL[k][c] for c in v)


def cross(u, v):
    def minor(i, j):
        return ADD[MUL[u[i]][v[j]]][NEG[MUL[u[j]][v[i]]]]
    return normal((minor(1, 2), minor(2, 0), minor(0, 1)))


def on(point, line):
    return not ADD[ADD[MUL[point[0]][line[0]]][MUL[point[1]][line[1]]]][MUL[point[2]][line[2]]]


def phi(point):
    return tuple(CONJ[c] for c in point)


POINTS = sorted({normal(v) for v in itertools.product(range(25), repeat=3) if any(v)})
FIXED = [p for p in POINTS if phi(p) == p]
# One representative for each nonfixed conjugate pair.
PAIRS = sorted({min(p, phi(p)) for p in POINTS if phi(p) != p})
FIXED_LINES = FIXED  # a fixed line has coordinates in F_5
ON_LINE = {l: [q for q in PAIRS if on(q, l)] for l in FIXED_LINES}

W = P  # the element w
A, B = (0, 0, 1), (0, 1, 0)
STANDARD = min((1, W, W), phi((1, W, W)))


def lines_through(points):
    return {(i, j): cross(points[i], points[j]) for i, j in itertools.combinations(range(len(points)), 2)}


def is_arc(points):
    return all(not on(points[k], line)
               for (i, j), line in lines_through(points).items() for k in range(j + 1, len(points)))


def expand(chosen):
    """A, B, then each chosen pair as a point and its conjugate."""
    return [A, B] + [p for q in chosen for p in (q, phi(q))]


def analyse(chosen):
    """Legal pairs of the arc, and the account of every empty fixed line."""
    arc = expand(chosen)
    secants = lines_through(arc)
    covered = [line for line in secants.values()]
    # Definition 2.1, directly: the two new points are off the arc and the enlarged set is an arc.
    legal = {q for q in PAIRS
             if q not in arc and phi(q) not in arc
             and not any(on(q, l) or on(phi(q), l) for l in covered)
             and not any(on(x, cross(q, phi(q))) for x in arc)}
    # Secant orbits that are not fixed.
    orbits, seen = [], set()
    for (i, j), line in secants.items():
        if phi(line) == line or line in seen:
            continue
        seen |= {line, phi(line)}
        centre = cross(line, phi(line))
        orbits.append(dict(ends=(i, j), line=line, centre=centre))
    empty = [l for l in FIXED_LINES if not any(on(x, l) for x in arc)]
    carriers = []
    for l in empty:
        candidates = ON_LINE[l]
        assert len(candidates) == 10
        charged = [[] for _ in candidates]
        invisible = []
        for n, orbit in enumerate(orbits):
            if on(orbit['centre'], l):
                invisible.append(n)
                continue
            q = cross(orbit['line'], l)
            charged[candidates.index(min(q, phi(q)))].append(n)
        survivors = sum(not c for c in charged)
        redundancy = sum(max(len(c) - 1, 0) for c in charged)
        assert survivors + len(orbits) == 10 + len(invisible) + redundancy, 'eq:linewise-balance'
        assert {q for q, c in zip(candidates, charged) if not c} == {q for q in candidates if q in legal}
        carriers.append(dict(line=l, candidates=candidates, charged=charged,
                             invisible=invisible, survivors=survivors, redundancy=redundancy))
    total = sum(c['survivors'] for c in carriers)
    assert total == len(legal)
    assert len(empty) == 17 and len(orbits) == 12
    b = sum(len(c['invisible']) for c in carriers)
    r = sum(c['redundancy'] for c in carriers)
    assert total + 17 * 12 == 17 * 10 + b + r and b >= 18, 'eq:aggregate'
    for n, orbit in enumerate(orbits):
        i, j = orbit['ends']
        if i >= 2:  # joins two different selected pairs
            assert sum(n in c['invisible'] for c in carriers) >= 3, 'eq:cross-invisible'
    return dict(arc=arc, orbits=orbits, carriers=carriers, L=total, B=b, R=r)


def rows():
    """Every normalized arc through the standard pair, with its number of legal pairs."""
    fresh = [q for q in PAIRS if q != STANDARD and is_arc([A, B, STANDARD, phi(STANDARD), q, phi(q)])]
    base = [A, B, STANDARD, phi(STANDARD)]
    # Bit n of a mask stands for PAIRS[n]; a secant or a selected mate line forbids pairs.
    cache = {}

    def forbidden(x, y):
        key = (x, y) if x < y else (y, x)
        if key not in cache:
            line = cross(x, y)
            mate = line == phi(line)
            cache[key] = sum(1 << n for n, q in enumerate(PAIRS) if on(q, line) or on(phi(q), line)) , mate
        return cache[key][0]

    mates = {}

    def shadow(x):
        """Pairs whose mate line passes through x."""
        if x not in mates:
            mates[x] = sum(1 << n for n, q in enumerate(PAIRS) if on(x, cross(q, phi(q))))
        return mates[x]

    everything = (1 << len(PAIRS)) - 1
    for u, v in itertools.combinations(fresh, 2):
        arc = base + [u, phi(u), v, phi(v)]
        if not is_arc(arc):
            continue
        mask = 0
        for x, y in itertools.combinations(arc, 2):
            mask |= forbidden(x, y)
        for x in arc:
            mask |= shadow(x)
        yield (STANDARD, u, v), bin(everything & ~mask).count('1')


def act(y, z, point):
    """The projectivity g_{y,z} of equation (5.3)."""
    a, b, c, d = y % P, y // P, z % P, z // P
    ib, idd = pow(b, -1, P), pow(d, -1, P)
    X, Y, Z = point
    return normal((X, ADD[MUL[(-a * ib) % P][X]][MUL[ib][Y]], ADD[MUL[(-c * idd) % P][X]][MUL[idd][Z]]))


def orbit_sizes(minimal):
    """Sizes of the G-orbits of the equality cases, as eight-point sets."""
    nonreal = [a + P * b for a in range(P) for b in range(1, P)]
    images = {}

    def image(y, z):
        if (y, z) not in images:
            images[y, z] = {p: act(y, z, p) for p in POINTS}
        return images[y, z]

    group = [image(y, z) for y in nonreal for z in nonreal]
    remaining = {frozenset(expand(c)) for c in minimal}
    sizes, covered = [], set()
    for chosen in minimal:
        start = frozenset(expand(chosen))
        if start in covered:
            continue
        orbit = {frozenset(g[p] for p in start) for g in group}
        covered |= orbit
        sizes.append(len(orbit))
    assert remaining <= covered
    return sorted(sizes), len(covered)


def element(x):
    a, b = x % P, x // P
    if not b:
        return str(a)
    w = ('' if b == 1 else str(b)) + 'ω'
    return w if not a else f'{a}+{w}'


def show(v):
    return '[' + ':'.join(element(c) for c in v) + ']'


NAMES = ['A', 'B', 'P₁', 'P̄₁', 'P₂', 'P̄₂', 'P₃', 'P̄₃']
CONJUGATE = [0, 1, 3, 2, 5, 4, 7, 6]


def record(chosen):
    data = analyse(chosen)
    secants = []
    for orbit in data['orbits']:
        i, j = orbit['ends']
        k, m = sorted((CONJUGATE[i], CONJUGATE[j]))
        secants.append(dict(name=NAMES[i] + NAMES[j], mate=NAMES[k] + NAMES[m], centre=show(orbit['centre'])))
    return dict(L=data['L'], B=data['B'], R=data['R'],
                points=[[n, show(p)] for n, p in zip(NAMES, data['arc'])],
                secants=secants,
                lines=[dict(line=show(c['line']),
                            candidates=[[show(q), show(phi(q))] for q in c['candidates']],
                            charged=c['charged'], invisible=c['invisible']) for c in data['carriers']])


def compute():
    found = list(rows())
    least = min(n for _, n in found)
    assert least == 32, least
    minimal = [c for c, n in found if n == least]
    sizes, union = orbit_sizes(minimal)
    assert sizes == [200, 200, 400, 400, 400] and union == 1600, (sizes, union)
    # Three illustrations: the first equality case, then the first cases with one more pair and with eight more.
    shown = [record(next(c for c, n in found if n == want)) for want in (32, 33, 40)]
    assert [c['L'] for c in shown] == [32, 33, 40]
    return shown


def block(data):
    return BEGIN + 'const CARRIER = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n' + END


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    text = FIGURE.read_text()
    head, rest = text.split(BEGIN)
    fresh = head + block(compute()) + rest.split(END)[1]
    if args.check:
        if fresh != text:
            raise SystemExit('figure.js does not hold the computed data')
        print('carrier data: PASS')
    else:
        FIGURE.write_text(fresh)


if __name__ == '__main__':
    main()
