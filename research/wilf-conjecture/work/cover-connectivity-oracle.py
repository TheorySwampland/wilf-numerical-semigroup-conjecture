#!/usr/bin/env python3
"""Evaluate one fixed semigroup and peel its inexact PF support family.

The local bounds are the same mathematical recurrence as local-cover-check.py.
This module does not enumerate semigroups or modify the frozen verification.
"""

from __future__ import annotations

import argparse
from collections.abc import Iterable, Sequence
import json
from time import perf_counter

from verify_semigroup import Semigroup


def _submask(mask: int):
    current = mask
    while current:
        yield current
        current = (current - 1) & mask


def local_cover_state(
    generators: Sequence[int], *, seconds: float = 15.0
) -> dict:
    """Return exact supports and the existing two-sided local bounds.

    Supports are bit masks in the returned ``pf`` order. The exact supports
    determine the nonempty-intersection orders already used by the recurrence;
    their cardinalities are used only to check the resulting lower/upper bounds.
    Pair bounds use future ideal representatives, not exact intersection sizes.
    """
    if not 0 < seconds <= 15:
        raise ValueError("seconds must lie in (0, 15]")
    started = perf_counter()
    deadline = started + seconds
    semigroup = Semigroup.from_generators(tuple(generators))
    primitive = semigroup.generators
    pf = semigroup.pseudofrobenius
    gap = semigroup.gap_list
    support = {
        x: sum(1 << i for i, f in enumerate(pf) if f - x in semigroup)
        for x in gap
    }
    assert all(support.values())

    # The global S-minimal intersection basis can be computed once. Its
    # translates survive exactly when they are gaps; truncation creates no
    # new minimal element.
    pair_basis: dict[tuple[int, int], list[int]] = {}
    for i, p in enumerate(primitive):
        for j in range(i + 1, len(primitive)):
            q = primitive[j]
            candidate = sorted({
                max(
                    p + semigroup.apery[(residue - p) % semigroup.m],
                    q + semigroup.apery[(residue - q) % semigroup.m],
                )
                for residue in range(semigroup.m)
            })
            basis: list[int] = []
            for value in candidate:
                if not any(value - earlier in semigroup for earlier in basis):
                    basis.append(value)
            pair_basis[i, j] = basis

    lower: dict[int, int] = {}
    upper: dict[int, int] = {}
    mask_count = 1 << len(primitive)
    for x in reversed(gap):
        if perf_counter() > deadline:
            raise TimeoutError("The fixed local evaluation exceeded its budget")
        children = {
            i: x + p for i, p in enumerate(primitive)
            if x + p not in semigroup
        }
        if not children:
            assert x in pf and support[x].bit_count() == 1
            lower[x] = upper[x] = 1
            continue

        indices = list(children)
        eligible = sum(1 << i for i in indices)
        common = [0] * mask_count
        order = [0] * mask_count
        total_lower = [0] * mask_count
        best = 1
        masks = sorted(_submask(eligible))
        union = 0
        for y in children.values():
            union |= support[y]
        assert union == support[x]

        for mask in masks:
            bit = mask & -mask
            i = bit.bit_length() - 1
            rest = mask ^ bit
            child_support = support[children[i]]
            common[mask] = (
                child_support if not rest else common[rest] & child_support
            )
            total_lower[mask] = total_lower[rest] + lower[children[i]]
            if common[mask]:
                order[mask] = mask.bit_count()
            else:
                order[mask] = max(
                    order[mask ^ (1 << j)] for j in indices if mask >> j & 1
                )
            cap = order[mask]
            assert cap >= 1
            best = max(best, (total_lower[mask] + cap - 1) // cap)

        pair_lower: dict[tuple[int, int], int] = {}
        pair_upper: dict[tuple[int, int], int] = {}
        for i in indices:
            for j in indices:
                if i >= j:
                    continue
                future = [
                    x + value for value in pair_basis[i, j]
                    if x + value not in semigroup
                ]
                represented = 0
                for y in future:
                    assert y > children[i] and y > children[j]
                    represented |= support[y]
                intersection = support[children[i]] & support[children[j]]
                assert represented == intersection
                pair_lower[i, j] = max((lower[y] for y in future), default=0)
                pair_upper[i, j] = min(
                    sum(upper[y] for y in future),
                    upper[children[i]], upper[children[j]],
                )
                assert (
                    pair_lower[i, j]
                    <= intersection.bit_count()
                    <= pair_upper[i, j]
                )

        for mask in masks:
            selected = [i for i in indices if mask >> i & 1]
            bonferroni = total_lower[mask] - sum(
                pair_upper[i, j]
                for i in selected for j in selected if i < j
            )
            best = max(best, bonferroni)

        reached = {indices[0]}
        remaining = set(indices[1:])
        tree_weight = 0
        while remaining:
            weight, target = max(
                (pair_lower[min(i, j), max(i, j)], j)
                for i in reached for j in remaining
            )
            tree_weight += weight
            reached.add(target)
            remaining.remove(target)
        lower[x] = best
        upper[x] = min(
            sum(f >= x for f in pf),
            sum(upper[y] for y in children.values()) - tree_weight,
        )
        assert lower[x] <= support[x].bit_count() <= upper[x]

    return {
        "semigroup": semigroup,
        "pf": pf,
        "support": support,
        "lower": lower,
        "upper": upper,
        "elapsed_seconds": perf_counter() - started,
    }


def peel_support(support_masks: Iterable[int], vertices: Sequence[int]) -> dict:
    """Apply the leaf-attachment criterion to a fixed support family.

    A successful result includes a tree on ``vertices`` whose induced subgraph
    on every support is connected. Failure returns the remaining vertex set.
    It means this support family has no such tree, by the leaf-peeling criterion.
    """
    family = sorted(set(support_masks))
    count = len(vertices)
    active = (1 << count) - 1
    assert all(mask > 0 and mask & ~active == 0 for mask in family)
    attachment: list[tuple[int, int]] = []
    while active.bit_count() > 1:
        removable = None
        for i in range(count):
            if not active >> i & 1:
                continue
            possible = active ^ (1 << i)
            for mask in family:
                restricted = mask & active
                if restricted >> i & 1 and restricted.bit_count() >= 2:
                    possible &= restricted
            if possible:
                j = (possible & -possible).bit_length() - 1
                removable = i, j
                break
        if removable is None:
            break
        i, j = removable
        attachment.append((i, j))
        active ^= 1 << i

    success = active.bit_count() <= 1
    if success:
        for mask in family:
            induced_edges = sum(
                bool(mask >> i & 1) and bool(mask >> j & 1)
                for i, j in attachment
            )
            assert induced_edges == mask.bit_count() - 1
    return {
        "success": success,
        "attachment": [(vertices[i], vertices[j]) for i, j in attachment],
        "remaining": [vertices[i] for i in range(count) if active >> i & 1],
        "distinct_support_count": len(family),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("generators", nargs="+", type=int)
    parser.add_argument("--seconds", type=float, default=15.0)
    args = parser.parse_args()
    state = local_cover_state(args.generators, seconds=args.seconds)
    support, lower = state["support"], state["lower"]
    inexact = {x: mask for x, mask in support.items() if lower[x] < mask.bit_count()}
    result = peel_support(inexact.values(), state["pf"])
    result.update({
        "generator": list(state["semigroup"].generators),
        "inexact_gap_count": len(inexact),
        "local_overlap_lower_bound": sum(value - 1 for value in lower.values()),
        "actual_overlap": sum(mask.bit_count() - 1 for mask in support.values()),
        "elapsed_seconds": state["elapsed_seconds"],
    })
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
