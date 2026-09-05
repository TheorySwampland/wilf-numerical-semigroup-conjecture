"""Exact checks for the independent-factorization relaxation and its boundary."""

from collections import Counter
from hashlib import sha256
from itertools import permutations, product
import argparse
import json
from pathlib import Path
from time import process_time


def closure(generators, limit):
    reached = [False] * (limit + 1)
    reached[0] = True
    for value in range(1, limit + 1):
        reached[value] = any(value >= p and reached[value - p] for p in generators)
    return reached


def family(q):
    a = 7 * q + 1
    generators = [4 * q, 5 * q, 6 * q, 7 * q, a]
    maximum = q * (a + 3)
    reached = closure(generators, maximum + a)
    conductor = max(i for i, yes in enumerate(reached) if not yes) + 1
    assert conductor == 7 * q * q - 3 * q
    assert all(reached[conductor:conductor + a])
    genus = sum(not reached[i] for i in range(conductor))
    assert genus == (7 * q * q - q) // 2
    for p in generators:
        assert not closure([other for other in generators if other != p], p)[p]
    actual_apery = [next(w for w in range(r, maximum + 1, a) if reached[w])
                    for r in range(a)]
    base_apery = [0, *range(4, a), a + 1, a + 2, a + 3]
    assert sorted(actual_apery) == [q * n for n in base_apery]
    assert len({q * n % a for n in base_apery}) == a
    wilf = 5 * (conductor - genus) - conductor
    assert wilf == (21 * q * q - 19 * q) // 2 > 0

    # Costs depend only on which of the four generator thresholds s crosses.
    # Dynamic programming uses all factorizations, without any shared choice.
    optimum = {}
    for cutoff in range(5):
        costs = [int(i >= cutoff) for i in range(4)]
        dp = [a + 4] * (a + 4)
        dp[0] = 0
        for n in range(1, a + 4):
            dp[n] = min((dp[n - p] + costs[i]
                         for i, p in enumerate((4, 5, 6, 7)) if n >= p),
                        default=a + 4)
        for n in base_apery:
            s = (q * n - conductor) % a
            if sum(q * p <= s for p in (4, 5, 6, 7)) == cutoff:
                optimum[s] = dp[n]
    assert set(optimum) == set(range(a))
    for k in range(4):
        for j in range(q):
            assert optimum[k * q + j] == q - j
    assert optimum[4 * q] == 0
    for j in range(1, q):
        assert optimum[4 * q + j] == int((q - j) % 4 != 1)
    assert all(optimum[s] == 0 for s in range(5 * q, a))
    relaxed = sum(optimum.values())
    expected = 2 * q * q + 3 * q - 1 - (q + 2) // 4
    assert relaxed == expected
    deficit = genus - relaxed
    assert deficit == (3 * q * q - 7 * q + 2) // 2 + (q + 2) // 4 > 0
    return {"q": q, "generators": generators, "a": a, "M": maximum,
            "c": conductor, "g": genus, "n": conductor - genus, "W": wilf,
            "independent_minimum": relaxed, "relaxation_deficit": deficit,
            "low_threshold_sum": sum(optimum[s] for s in range(4 * q)),
            "middle_threshold_sum": sum(optimum[s] for s in range(4 * q, 5 * q)),
            "high_threshold_sum": sum(optimum[s] for s in range(5 * q, a))}


def all_sections_at_q2():
    weights = (8, 10, 12, 14)
    a, conductor, genus = 15, 22, 13
    reached = closure((*weights, a), 51)
    values = sorted(next(w for w in range(r, 37, a) if reached[w]) for r in range(a))
    facts = {w: [] for w in values}
    for point in product(*(range(36 // p + 1) for p in weights)):
        value = sum(x * p for x, p in zip(point, weights))
        if value in facts:
            facts[value].append(point)

    def score(w, point):
        return sum(point[i] * int((w - conductor) % a < weights[i]) for i in range(4))

    independent = {w: min(facts[w], key=lambda p: (score(w, p), p)) for w in values}
    ascending = {w: min(facts[w]) for w in values}
    assert sum(score(w, p) for w, p in independent.items()) == 12
    assert sum(score(w, p) for w, p in ascending.items()) == genus
    assert [w for w in values if independent[w] != ascending[w]] == [32]
    assert independent[32] == (4, 0, 0, 0)
    assert ascending[32] == (0, 2, 1, 0)
    assert independent[24] == (0, 0, 2, 0)
    assert (3, 0, 0, 0) != independent[24]

    # The least value first order ensures every required predecessor is settled.
    selected = {}
    section = []

    def visit(index, total):
        if index == len(values):
            section.append((total, tuple(selected[w] for w in values)))
            return
        w = values[index]
        for point in facts[w]:
            valid = True
            for i, p in enumerate(weights):
                if point[i]:
                    predecessor = list(point)
                    predecessor[i] -= 1
                    if selected.get(w - p) != tuple(predecessor):
                        valid = False
                        break
            if valid:
                selected[w] = point
                visit(index + 1, total + score(w, point))
                del selected[w]

    visit(0, 0)
    histogram = dict(sorted(Counter(total for total, _ in section).items()))
    assert histogram == {13: 1, 14: 9, 15: 13, 16: 5}
    lex_section = {
        tuple(min(facts[w], key=lambda p: tuple(p[i] for i in order)) for w in values)
        for order in permutations(range(4))
    }
    assert len(lex_section) == 13
    assert lex_section <= {points for _, points in section}
    assert sum(points not in lex_section for _, points in section) == 15
    assert min(total for total, points in section if points not in lex_section) == 14
    for total, points in section:
        lookup = dict(zip(values, points))
        # Paper lower bound: selecting the zero-cost 32 forces the extra cost at 24.
        assert score(32, lookup[32]) + score(24, lookup[24]) >= 3
        assert total >= genus
    return {"a": a, "weights": weights, "c": conductor, "g": genus,
            "apery": values, "factorization_count": {w: len(facts[w]) for w in values},
            "independent_minimum": 12,
            "independent_choice": [independent[w] for w in values],
            "ascending_choice": [ascending[w] for w in values],
            "lower_section_count": len(section), "lower_U_histogram": histogram,
            "coordinate_order_count": 24, "lex_distinct_section_count": len(lex_section),
            "nonlex_lower_section_count": 15, "nonlex_lower_U_minimum": 14}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = process_time()
    data = {
        "scope": "Eight fixed family members and all lower factorization sections of one small semigroup; no semigroup search.",
        "family": [family(q) for q in (2, 3, 4, 5, 8, 16, 32, 64)],
        "small_section_classification": all_sections_at_q2(),
        "all_checks_passed": True,
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "cpu_seconds": process_time() - started,
    }
    args.output.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({key: data[key] for key in ("all_checks_passed", "cpu_seconds", "source_sha256")}))


if __name__ == "__main__":
    main()
