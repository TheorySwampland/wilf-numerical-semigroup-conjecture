"""Independent fixed-certificate audit; no import of the author's checker."""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
from time import process_time
import json
import signal


if not __debug__:
    raise SystemExit('Python optimization would disable certificate assertions')
signal.setitimer(signal.ITIMER_PROF, 2)
started = process_time()
root = Path('research/wilf-conjecture/work')
source = root / 'coherent-family-check.py'
certificate = root / 'coherent-family-verification.json'
report = json.loads(certificate.read_text())
assert sha256(source.read_bytes()).hexdigest() == report['source_sha256']
weights = (4, 5, 6, 7)


def wt(v):
    return sum(a * b for a, b in zip(v, weights))


points = sorted((x for x in product(*(range(42 // p + 1) for p in weights))
                 if wt(x) <= 42), key=lambda x: (wt(x), x))
index = {x: i for i, x in enumerate(points)}
by_weight = defaultdict(list)
proper = {}
for x in points:
    i = index[x]
    by_weight[wt(x)].append(i)
    proper[i] = sum(1 << index[y] for y in product(*(range(t + 1) for t in x))
                    if y != x)


def add_degree(masks, n):
    return [mask | (1 << i) for mask in masks for i in by_weight[n]
            if proper[i] & mask == proper[i]]


def decode(mask):
    return tuple(x for i, x in enumerate(points) if mask & (1 << i))


def apery(q):
    a = 7 * q + 1
    return {0, *range(4, a), a + 1, a + 2, a + 3}


def margin(section, q):
    a = 7 * q + 1
    return sum(sum(x for p, x in zip(weights, v) if p * q > (q * (n + 4)) % a)
               for n, v in section.items() if n in apery(q)) - (7 * q * q - q) // 2


masks = [1 << index[(0, 0, 0, 0)]]
counts = []
small_result = {}
for n in range(1, 43):
    if n > 3:
        masks = add_degree(masks, n)
    counts.append([n, len(masks)])
    if n in (14, 21, 28, 35):
        q = n // 7
        candidates = masks[:]
        for extra in range(n + 2, n + 5):
            candidates = add_degree(candidates, extra)
        rows = [{wt(x): x for x in decode(mask)} for mask in candidates]
        hist = Counter(margin(row, q) for row in rows)
        small_result[q] = {'sections': len(rows), 'histogram': dict(sorted(hist.items()))}
        if q >= 3:
            authored = next(r for r in report['small_case'] if r['q'] == q)
            assert Counter({int(k): v for k, v in authored['margin_histogram'].items()}) == hist
            assert {frozenset(row.values()) for row in rows} == {
                frozenset(tuple(x) for x in row) for row in authored['all_sections']}
assert counts == report['prefix_count']
assert {frozenset(decode(mask)) for mask in masks} == {
    frozenset(tuple(x) for x in row['prefix']) for row in report['certificate']}


def mul(left, right):
    out = Counter()
    for a, x in left.items():
        for b, y in right.items():
            out[a + b] += x * y
    return Counter({a: x for a, x in out.items() if x})


summary = defaultdict(Counter)
constant_one = 0
for row in report['certificate']:
    chosen = {tuple(x) for x in row['prefix']}
    mask = sum(1 << index[x] for x in chosen)
    forbidden = [x for i, x in enumerate(points)
                 if x not in chosen and proper[i] & mask == proper[i]]
    assert set(forbidden) == {tuple(x) for x in row['minimal_forbidden']}
    # Inclusion-exclusion over monomial multiples, independent of column Hilbert sums.
    lcm_coeff = Counter({(0, 0, 0, 0): 1})
    for f in forbidden:
        extra = Counter()
        for v, coefficient in lcm_coeff.items():
            extra[tuple(max(a, b) for a, b in zip(v, f))] -= coefficient
        lcm_coeff.update(extra)
        lcm_coeff = Counter({v: c for v, c in lcm_coeff.items() if c})
    numerator = Counter()
    for v, c in lcm_coeff.items():
        numerator[wt(v)] += c
    expected = Counter({0: 1, 1: -1, 4: 1})
    for p in weights:
        expected = mul(expected, {0: 1, p: -1})
    assert mul(numerator, {0: 1, 1: -1}) == expected
    # Rebuild columns by testing divisibility of every point through the last
    # forbidden exponent, after which the truth value is constant on that axis.
    axis, p = row['axis'], row['axis_weight']
    caps = [min((f[i] for f in forbidden if f[i] and sum(bool(t) for t in f) == 1),
                default=None) for i in range(4)]
    assert caps == row['pure_caps'] and caps.count(None) == 1 and caps[axis] is None
    assert p == weights[axis]
    limit = max(f[axis] for f in forbidden)
    columns = {}
    for base in product(*(range(cap) if cap is not None else [0] for cap in caps)):
        alive = []
        for k in range(limit + 1):
            v = list(base)
            v[axis] = k
            alive.append(not any(all(a <= b for a, b in zip(f, v)) for f in forbidden))
        assert alive == sorted(alive, reverse=True)
        if alive[0]:
            columns[base] = None if alive[-1] else sum(alive)
    assert columns == {tuple(c['base']): c['height'] for c in row['columns']}
    finite = [wt(base) + p * k for base, height in columns.items()
              if height is not None for k in range(height)]
    assert max(finite, default=-1) == row['finite_point_max_weight'] <= 42

    def lookup(n):
        choices = []
        for base, height in columns.items():
            distance = n - wt(base)
            if distance < 0 or distance % p:
                continue
            k = distance // p
            if height is not None and k >= height:
                continue
            v = list(base)
            v[axis] = k
            choices.append(tuple(v))
        assert len(choices) == 1
        return choices[0]

    for x in chosen:
        assert lookup(wt(x)) == x

    def block(h, k):
        return sum(x for coin, x in zip(weights, lookup(7 * h + k - 3)) if coin > k)

    period = [sum(block(h, k) for k in range(7)) - (7 * h - 4)
              for h in range(7, 7 + p)]
    assert period == row['period_excess']
    delta = sum(period) - 7 * (p > 4)
    assert delta == row['margin_increment'] >= 0
    initial = []
    for q in range(6, 6 + p):
        value = margin({n: lookup(n) for n in apery(q)}, q)
        assert value >= 1
        assert margin({n: lookup(n) for n in apery(q + p)}, q + p) == value + delta
        initial.append({'q': q, 'margin': value})
    assert initial == row['initial_margin']
    summary[p][delta] += 1
    constant_one += delta == 0 and all(x['margin'] == 1 for x in initial)

assert constant_one >= 1
elapsed = process_time() - started
signal.setitimer(signal.ITIMER_PROF, 0)
result = {'author_source_sha256': report['source_sha256'],
          'author_certificate_sha256': sha256(certificate.read_bytes()).hexdigest(),
          'audit_source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
          'cpu_seconds': elapsed, 'prefix_count': len(masks), 'small': small_result,
          'inclusion_exclusion_identity_count': len(report['certificate']),
          'period_increment_count': {p: dict(v) for p, v in summary.items()},
          'constant_margin_one_sections': constant_one,
          'all_checks_passed': True}
Path('/private/tmp/review-coherent-family-audit.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
