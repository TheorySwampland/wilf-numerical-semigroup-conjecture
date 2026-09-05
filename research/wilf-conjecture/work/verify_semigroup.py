#!/usr/bin/env python3
"""Exact, dependency-free enumeration and checks for numerical semigroups.

Run with ``uv run verify_semigroup.py --max-genus 20 --output verification.json``.
Integer bit k of ``gaps`` is one exactly when k is outside the semigroup.
No external tables, semigroup libraries, or floating-point arithmetic are used.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from functools import cached_property
from heapq import heappop, heappush
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import platform
import sys
from time import perf_counter
from typing import Iterable, Iterator


def _bits(mask: int) -> Iterator[int]:
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


@dataclass(frozen=True)
class Semigroup:
    """A cofinite set represented by its gaps; public constructors validate it.

    ``Semigroup(mask)`` itself is deliberately unchecked for fast tree traversal.
    Use ``from_gaps`` for arbitrary input.
    """

    gaps: int

    @classmethod
    def from_gaps(cls, gaps: Iterable[int]) -> Semigroup:
        mask = 0
        for gap in gaps:
            if not isinstance(gap, int) or gap <= 0:
                raise ValueError("gaps must be positive integers")
            mask |= 1 << gap
        result = cls(mask)
        if not result.is_closed():
            raise ValueError("the proposed gaps do not define a semigroup")
        return result

    @classmethod
    def from_generators(cls, generators: Iterable[int]) -> Semigroup:
        values = tuple(sorted(set(generators)))
        if not values or any(not isinstance(x, int) or x <= 0 for x in values):
            raise ValueError("generators must be positive integers")
        if gcd(*values) != 1:
            raise ValueError("generators must have gcd one")
        m = values[0]
        # Dijkstra computes the least reachable integer in each residue class.
        distances: list[int | None] = [None] * m
        distances[0] = 0
        queue = [(0, 0)]
        while queue:
            distance, residue = heappop(queue)
            if distances[residue] != distance:
                continue
            for value in values:
                candidate = distance + value
                target = candidate % m
                if distances[target] is None or candidate < distances[target]:
                    distances[target] = candidate
                    heappush(queue, (candidate, target))
        mask = 0
        for residue, first in enumerate(distances):
            assert first is not None
            for gap in range(residue, first, m):
                mask |= 1 << gap
        return cls(mask)

    def __contains__(self, value: int) -> bool:
        return value >= 0 and not (self.gaps >> value) & 1

    @property
    def gap_list(self) -> tuple[int, ...]:
        return tuple(_bits(self.gaps))

    @property
    def c(self) -> int:
        return self.gaps.bit_length()

    @property
    def g(self) -> int:
        return self.gaps.bit_count()

    @cached_property
    def m(self) -> int:
        forbidden = self.gaps | 1
        first = (forbidden + 1) & ~forbidden
        return first.bit_length() - 1

    @cached_property
    def generator_mask(self) -> int:
        if not self.gaps:
            return 1 << 1
        bound = self.c + self.m
        positive = ((1 << bound) - 1) & ~self.gaps & ~1
        decomposable = 0
        # Each positive decomposition x=a+b has a<=x/2 after swapping.
        for a in _bits(positive & ((1 << ((bound - 1) // 2 + 1)) - 1)):
            decomposable |= positive << a
        return positive & ~decomposable

    @cached_property
    def generators(self) -> tuple[int, ...]:
        return tuple(_bits(self.generator_mask))

    @property
    def e(self) -> int:
        return self.generator_mask.bit_count()

    @property
    def L(self) -> int:
        """The cardinality of the left part, including 0 when c>0."""
        return self.c - self.g

    @property
    def left(self) -> tuple[int, ...]:
        return tuple(_bits(((1 << self.c) - 1) & ~self.gaps))

    @cached_property
    def apery(self) -> tuple[int, ...]:
        result = [0]
        for residue in range(1, self.m):
            value = residue
            while (self.gaps >> value) & 1:
                value += self.m
            result.append(value)
        return tuple(result)

    @cached_property
    def kunz(self) -> tuple[int, ...]:
        """Coordinates x_1,...,x_(m-1), omitting x_0=0."""
        return tuple((value - residue) // self.m
                     for residue, value in enumerate(self.apery) if residue)

    @property
    def wilf(self) -> int:
        return self.e * self.L - self.c

    @cached_property
    def pseudofrobenius(self) -> tuple[int, ...]:
        """Positive-gap PF numbers; returns () for N by this convention."""
        return tuple(f for f in self.gap_list
                     if all(f + p in self for p in self.generators))

    def is_closed(self) -> bool:
        if self.gaps < 0 or self.gaps & 1:
            return False
        positive = ((1 << self.c) - 1) & ~self.gaps & ~1
        return all(not (positive << a) & self.gaps for a in _bits(positive))

    def children(self) -> Iterator[Semigroup]:
        effective = self.generator_mask & ~((1 << self.c) - 1)
        for generator in _bits(effective):
            yield Semigroup(self.gaps | (1 << generator))

    def record(self) -> dict:
        return {"gaps": list(_bits(self.gaps)), "generators": list(self.generators),
                "m": self.m, "e": self.e, "c": self.c, "g": self.g,
                "L": self.L, "apery": list(self.apery), "kunz": list(self.kunz),
                "wilf": self.wilf}


def iter_semigroups(max_genus: int) -> Iterator[Semigroup]:
    """Yield every semigroup of genus <=max_genus exactly once, depth first."""
    if max_genus < 0:
        return
    pending = [Semigroup(0)]
    while pending:
        semigroup = pending.pop()
        yield semigroup
        if semigroup.g < max_genus:
            pending.extend(semigroup.children())


def brute_force_semigroups(max_genus: int) -> set[int]:
    """Independent gap-subset enumeration, intended only for small genus.

    Uses F<=2g-1: the involution n -> F-n injects nongaps in [0,F]
    into gaps, whence F+1<=2g. Closure is checked directly by all sums.
    """
    result = {0}
    for genus in range(1, max_genus + 1):
        for gaps in combinations(range(1, 2 * genus), genus):
            gap_set = set(gaps)
            conductor = gaps[-1] + 1
            nongaps = [a for a in range(1, conductor) if a not in gap_set]
            if all(a + b not in gap_set for a in nongaps for b in nongaps):
                result.add(sum(1 << gap for gap in gaps))
    return result


def verify_invariants(semigroup: Semigroup) -> None:
    """Check exact identities, Kunz inequalities, closure, and Wilf."""
    s = semigroup
    assert s.is_closed(), s.record()
    assert s.L == len(s.left)
    assert s.m <= s.g + 1 and s.c <= 2 * s.g
    assert 1 <= s.e <= s.m
    assert s.g == sum(s.kunz)
    assert 2 * sum(s.apery) == s.m * (2 * s.g + s.m - 1)
    assert s.c == max(s.apery) - s.m + 1
    x = (0,) + s.kunz
    for i in range(1, s.m):
        assert x[i] >= 1
        for j in range(i, s.m):
            residue = i + j
            assert x[i] + x[j] + residue // s.m >= x[residue % s.m]
    assert s.wilf >= 0, s.record()


def run_verification(max_genus: int, crosscheck_genus: int) -> dict:
    start = perf_counter()
    crosscheck_genus = min(crosscheck_genus, max_genus)
    brute = brute_force_semigroups(crosscheck_genus)
    tree_small: set[int] = set()
    stats = [{"genus": g, "count": 0, "equality_count": 0,
              "min_wilf": None, "max_wilf": None,
              "min_positive_wilf": None, "max_conductor": 0}
             for g in range(max_genus + 1)]
    equality_patterns: dict[str, int] = {}
    exceptional_equalities = []
    samples: dict[str, dict] = {}
    type_bound_first_genus: int | None = None
    type_bound_first_examples: list[dict] = []
    total = 0
    for s in iter_semigroups(max_genus):
        verify_invariants(s)
        total += 1
        if s.g <= crosscheck_genus:
            assert s.gaps not in tree_small, "duplicate tree node"
            tree_small.add(s.gaps)
            assert Semigroup.from_generators(s.generators) == s
        # Once a failure is found, larger genera cannot improve its minimum.
        # The explicit cap avoids spending resources on an optional search.
        if s.g <= min(max_genus, 10) and (
                type_bound_first_genus is None or s.g <= type_bound_first_genus):
            if len(s.pseudofrobenius) > s.e - 1:
                if type_bound_first_genus is None or s.g < type_bound_first_genus:
                    type_bound_first_genus = s.g
                    type_bound_first_examples.clear()
                type_bound_first_examples.append(
                    s.record() | {"PF": list(s.pseudofrobenius),
                                  "type": len(s.pseudofrobenius)})
        row = stats[s.g]
        row["count"] += 1
        row["max_conductor"] = max(row["max_conductor"], s.c)
        delta = s.wilf
        if row["min_wilf"] is None or delta < row["min_wilf"]:
            row["min_wilf"] = delta
        if row["max_wilf"] is None or delta > row["max_wilf"]:
            row["max_wilf"] = delta
        if delta > 0 and (row["min_positive_wilf"] is None
                          or delta < row["min_positive_wilf"]):
            row["min_positive_wilf"] = delta
        if not delta:
            row["equality_count"] += 1
            if s.c == 0:
                pattern = "N"
            elif s.e == 2:
                pattern = "embedding_dimension_2"
            elif s.c % s.m == 0 and all(a % s.m == 0 for a in s.left):
                pattern = "multiples_only_below_conductor"
            else:
                pattern = "other"
                exceptional_equalities.append(s.record())
            equality_patterns[pattern] = equality_patterns.get(pattern, 0) + 1
            samples.setdefault("equality_" + pattern, s.record())
            if s.e > 2 and s.c > s.m:
                samples.setdefault("equality_e_gt_2_c_gt_m", s.record())
        if delta == 1:
            samples.setdefault("wilf_1", s.record())
        if s.c == 2 * s.g and s.e > 2:
            samples.setdefault("max_conductor_e_gt_2", s.record())
        if total % 100000 == 0:
            print(f"checked {total:,} semigroups in {perf_counter() - start:.1f}s",
                  file=sys.stderr, flush=True)
    assert tree_small == brute, {
        "missing_from_tree": sorted(brute - tree_small),
        "extra_in_tree": sorted(tree_small - brute)}
    return {"scope": {"max_genus": max_genus, "total_semigroups": total,
                      "independent_gap_subset_crosscheck_max_genus": crosscheck_genus,
                      "independent_gap_subset_crosscheck_count": len(brute)},
            "method": "exact integer gap-bitmask semigroup tree; all nodes checked",
            "checks": ["direct additive closure", "L=c-g", "m<=g+1", "c<=2g",
                       "1<=e<=m", "g=sum(Kunz)", "Apery genus sum",
                       "c=max(Apery)-m+1", "all Kunz inequalities", "eL-c>=0",
                       "independent gap-subset enumeration agrees exactly",
                       "Dijkstra reconstruction from generators on crosscheck range"],
            "environment": {"python": platform.python_version(),
                            "platform": platform.platform()},
            "elapsed_seconds": round(perf_counter() - start, 3),
            "by_genus": stats, "equality_pattern_count": equality_patterns,
            "equality_outside_observed_patterns": exceptional_equalities,
            "type_greater_than_e_minus_one": {
                "search_max_genus": min(max_genus, 10),
                "first_genus": type_bound_first_genus,
                "all_examples_at_first_genus": sorted(
                    type_bound_first_examples, key=lambda row: row["generators"])},
            "sample": samples}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-genus", type=int, default=20)
    parser.add_argument("--crosscheck-genus", type=int, default=8)
    parser.add_argument("--output", type=Path, default=Path("verification.json"))
    args = parser.parse_args()
    if args.max_genus < 0 or args.crosscheck_genus < 0:
        parser.error("genus bounds must be nonnegative")
    result = run_verification(args.max_genus, args.crosscheck_genus)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["scope"], indent=2))
    print(f"all checks passed; elapsed {result['elapsed_seconds']:.3f}s")


if __name__ == "__main__":
    main()
