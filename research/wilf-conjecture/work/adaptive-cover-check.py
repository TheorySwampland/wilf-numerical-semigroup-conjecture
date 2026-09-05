#!/usr/bin/env python3
"""Exact leaf assignment by minimum cut on three fixed semigroups; no search."""

from __future__ import annotations

import argparse
from collections import Counter, deque
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
from time import process_time

from verify_semigroup import Semigroup


HERE = Path(__file__).resolve().parent
FIXED = ((72, 136, 137, 145), (89, 169, 170, 179), (181, 349, 350, 363))


class Flow:
    def __init__(self):
        self.adj = []
        self.label = []
        self.original = []

    def node(self, label):
        index = len(self.adj)
        self.adj.append([])
        self.label.append(label)
        return index

    def edge(self, source, target, capacity):
        assert capacity > 0
        forward = [target, len(self.adj[target]), capacity]
        backward = [source, len(self.adj[source]), 0]
        self.adj[source].append(forward)
        self.adj[target].append(backward)
        self.original.append((source, target, capacity, forward))

    def solve(self, source, sink, deadline):
        value = 0
        while True:
            if process_time() >= deadline:
                raise TimeoutError("fixed minimum-cut CPU deadline")
            level = [-1] * len(self.adj)
            level[source] = 0
            queue = deque([source])
            while queue:
                vertex = queue.popleft()
                for target, _, capacity in self.adj[vertex]:
                    if capacity and level[target] < 0:
                        level[target] = level[vertex] + 1
                        queue.append(target)
            if level[sink] < 0:
                break
            index = [0] * len(self.adj)

            def push(vertex, amount):
                if vertex == sink:
                    return amount
                while index[vertex] < len(self.adj[vertex]):
                    edge = self.adj[vertex][index[vertex]]
                    target, reverse, capacity = edge
                    if capacity and level[target] == level[vertex] + 1:
                        sent = push(target, min(amount, capacity))
                        if sent:
                            edge[2] -= sent
                            self.adj[target][reverse][2] += sent
                            return sent
                    index[vertex] += 1
                return 0

            while True:
                sent = push(source, 10**18)
                if not sent:
                    break
                value += sent
        reached = {source}
        queue = deque([source])
        while queue:
            vertex = queue.popleft()
            for target, _, capacity in self.adj[vertex]:
                if capacity and target not in reached:
                    reached.add(target)
                    queue.append(target)
        assert sink not in reached
        balance = [0] * len(self.adj)
        positive = []
        for u, v, capacity, edge in self.original:
            used = capacity - edge[2]
            assert 0 <= used <= capacity
            balance[u] += used
            balance[v] -= used
            if used:
                positive.append([u, v, used])
        assert balance[source] == value and balance[sink] == -value
        assert all(balance[v] == 0 for v in range(len(balance)) if v not in (source, sink))
        cut = sum(capacity for u, v, capacity, _ in self.original
                  if u in reached and v not in reached)
        assert cut == value
        return value, reached, {"value": value, "vertex": self.label,
                                "source_side": sorted(reached), "positive_flow": positive,
                                "cut_capacity": cut}


def fixed_pair(histogram, pf, a, b, deadline):
    """Each histogram row is (support bitmask, local lower, multiplicity)."""
    network = Flow()
    source, sink = network.node({"kind": "source"}), network.node({"kind": "sink"})
    leaves = {i: network.node({"kind": "leaf", "pf": f})
              for i, f in enumerate(pf) if i not in (a, b)}
    constant = a_only_mass = b_only_mass = 0
    for row, (mask, ell, count) in enumerate(histogram):
        delta = mask.bit_count() - ell
        if delta == 0:
            continue
        has_a, has_b = bool(mask >> a & 1), bool(mask >> b & 1)
        if has_a and has_b:
            continue
        if not has_a and not has_b:
            constant += count * delta
            continue
        relevant = [i for i in leaves if mask >> i & 1]
        if has_a:
            a_only_mass += count * delta
            aux = network.node({"kind": "a_only", "histogram_row": row})
            network.edge(source, aux, count * delta)
            for i in relevant:
                network.edge(aux, leaves[i], count)
        else:
            b_only_mass += count * delta
            aux = network.node({"kind": "b_only", "histogram_row": row})
            for i in relevant:
                network.edge(leaves[i], aux, count)
            network.edge(aux, sink, count * delta)
    value, reached, certificate = network.solve(source, sink, deadline)
    attach_a = [i for i in leaves if leaves[i] in reached]
    attach_b = [i for i in leaves if leaves[i] not in reached]
    X = sum(1 << i for i in attach_a)
    direct = 0
    for mask, ell, count in histogram:
        delta = mask.bit_count() - ell
        has_a, has_b = bool(mask >> a & 1), bool(mask >> b & 1)
        if has_a and has_b:
            term = 0
        elif not has_a and not has_b:
            term = delta
        elif has_a:
            term = min(delta, (mask & ~X & ~(1 << a)).bit_count())
        else:
            term = min(delta, (mask & X).bit_count())
        direct += count * term
    assert direct == constant + value
    assert value <= min(a_only_mass, b_only_mass)
    tree = [(a, b)] + [(a, i) for i in attach_a] + [(b, i) for i in attach_b]
    assert len(tree) == len(pf) - 1
    overlap = sum(count * (mask.bit_count() - 1) for mask, _, count in histogram)
    phi = sum(count * max(ell - 1, sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                                     for i, j in tree)) for mask, ell, count in histogram)
    assert overlap - phi == direct
    return {"center": [pf[a], pf[b]], "constant_loss": constant,
            "a_only_error_mass": a_only_mass, "b_only_error_mass": b_only_mass,
            "cut_value": value, "minimum_loss": direct,
            "improvement_over_better_endpoint_star": min(a_only_mass, b_only_mass) - value,
            "attach_a": [pf[i] for i in attach_a], "attach_b": [pf[i] for i in attach_b],
            "tree": [[pf[i], pf[j]] for i, j in tree], "network_certificate": certificate}


def abstract_separation(deadline):
    pf = tuple(range(1, 8))
    masks = [sum(1 << i for i in range(start, start + 3)) for start in range(5)]
    histogram = [(mask, 2, 1) for mask in masks]
    best = 5
    for a, b in combinations(range(7), 2):
        cut_result = fixed_pair(histogram, pf, a, b, deadline)
        leaves = [i for i in range(7) if i not in (a, b)]
        brute = 5
        for assignment in range(1 << len(leaves)):
            tree = [(a, b)] + [(a if assignment >> k & 1 else b, i)
                               for k, i in enumerate(leaves)]
            loss = sum(2 - max(1, sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                                     for i, j in tree)) for mask in masks)
            brute = min(brute, loss)
        assert cut_result["minimum_loss"] == brute
        best = min(best, brute)
    star = min(sum(not (mask >> center & 1) for mask in masks) for center in range(7))
    path = [(i, i + 1) for i in range(6)]
    path_loss = sum(2 - max(1, sum(bool(mask >> i & 1) and bool(mask >> j & 1)
                                for i, j in path)) for mask in masks)
    assert (star, best, path_loss) == (2, 1, 0)
    return {"scope": "abstract seven-vertex interval supports; no semigroup realization claimed",
            "support": [[pf[i] for i in range(7) if mask >> i & 1] for mask in masks],
            "local_lower": 2, "best_star_loss": star, "best_double_center_loss": best,
            "path_loss": path_loss, "center_pair_count": 21,
            "assignment_count": 21 * 32}


def load_optimized():
    spec = importlib.util.spec_from_file_location("optimized_cover_boundary", HERE / "optimized-cover-boundary.py")
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def fixed_semigroup(P, optimized, deadline):
    s = Semigroup.from_generators(P)
    lower, upper = optimized.local_bounds(s, deadline)
    pf = s.pseudofrobenius
    support = {x: sum(1 << i for i, f in enumerate(pf) if f - x in s) for x in s.gap_list}
    assert all(1 <= lower[x] <= mask.bit_count() <= upper[x] for x, mask in support.items())
    counted = Counter((mask, lower[x]) for x, mask in support.items())
    histogram = [(mask, ell, count) for (mask, ell), count in sorted(counted.items())]
    best_star_loss = min(sum(mask.bit_count() - lower[x] for x, mask in support.items()
                             if not mask >> i & 1) for i in range(len(pf)))
    F_index = len(pf) - 1
    assert pf[F_index] == s.c - 1
    F_star_loss = sum(mask.bit_count() - lower[x] for x, mask in support.items()
                      if not mask >> F_index & 1)
    record, best, best_F = [], None, None
    center_pairs = [(F_index, b) for b in range(F_index)] + list(combinations(range(F_index), 2))
    for a, b in center_pairs:
        pair = fixed_pair(histogram, pf, a, b, deadline)
        pair["wilf_bound"] = s.wilf - pair["minimum_loss"]
        # Audit the exact threshold gain relative to the F-star.
        gain = F_star_loss - pair["minimum_loss"]
        if a == F_index:
            Z = sum(1 << pf.index(f) for f in pair["attach_b"])
            threshold_gain = 0
            for x, mask in support.items():
                selected = (mask & Z).bit_count()
                if not mask >> F_index & 1 and mask >> b & 1:
                    threshold_gain += max(0, selected - lower[x] + 1)
                elif mask >> F_index & 1 and not mask >> b & 1:
                    threshold_gain -= min(mask.bit_count() - lower[x], selected)
            assert threshold_gain == gain
            if best_F is None or pair["minimum_loss"] < best_F["minimum_loss"]:
                best_F = pair
        pair["gain_over_frobenius_star"] = gain
        if best is None or pair["minimum_loss"] < best["minimum_loss"]:
            best = pair
        record.append({key: value for key, value in pair.items() if key != "network_certificate"})
    assert best["minimum_loss"] <= best_star_loss
    assert best_F["minimum_loss"] <= best_star_loss
    inexact = [mask for x, mask in support.items() if lower[x] < mask.bit_count()]
    weights = {(i, j): sum(bool(mask >> i & 1) and bool(mask >> j & 1) for mask in inexact)
               for i, j in combinations(range(len(pf)), 2)}
    defect = sum(mask.bit_count() - 1 for mask in inexact) - optimized.mst(range(len(pf)), weights)[0]
    floor_loss = (defect + len(pf) - 3) // (len(pf) - 2)
    assert floor_loss <= best["minimum_loss"]
    B = {x for x in s.gap_list if s.c - 1 - x not in s}
    paired_demand = sum(1 + support[x].bit_count() - lower[x] for x in B)
    assert (s.e - 2) * s.L - paired_demand == s.wilf - F_star_loss
    best_a, best_b = (pf.index(f) for f in best["center"])
    a_only = [(mask, mask.bit_count() - ell) for mask, ell, _ in histogram
              if ell < mask.bit_count() and mask >> best_a & 1 and not mask >> best_b & 1]
    b_only = [(mask, mask.bit_count() - ell) for mask, ell, _ in histogram
              if ell < mask.bit_count() and mask >> best_b & 1 and not mask >> best_a & 1]
    pairwise_slack = min(((a_mask & b_mask).bit_count() - da - db + 1
                         for a_mask, da in a_only for b_mask, db in b_only), default=None)
    return {"generator": list(s.generators), "type": len(pf), "pf": list(pf),
            "e": s.e, "n": s.L, "g": s.g, "wilf": s.wilf,
            "frobenius_center": pf[-1], "F_secondary_center_count": len(pf) - 1,
            "center_pair_count": len(record),
            "best_star_loss": best_star_loss, "best_star_wilf_bound": s.wilf - best_star_loss,
            "frobenius_star_loss": F_star_loss, "paired_demand": paired_demand,
            "nongap_budget": (s.e - 2) * s.L,
            "best_fixed_F_double_center": best_F, "best_double_center": best,
            "strict_endpoint_star_improvement_pair_count": sum(
                row["improvement_over_better_endpoint_star"] > 0 for row in record),
            "maximum_endpoint_star_improvement": max(
                row["improvement_over_better_endpoint_star"] for row in record),
            "best_pair_minimum_pairwise_saturation_slack": pairwise_slack,
            "full_tree_optimum_interval": [best["wilf_bound"], s.wilf - floor_loss],
            "connectivity_defect": defect, "all_center_pair": record,
            "support_histogram": [{"mask": mask, "local_lower": ell, "gap_count": count}
                                  for mask, ell, count in histogram]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=float, default=10)
    parser.add_argument("--output", type=Path, default=HERE / "adaptive-cover-verification.json")
    args = parser.parse_args()
    if not __debug__:
        parser.error("this verification requires enabled assertions")
    if not 0 < args.seconds <= 10:
        parser.error("CPU budget must lie in (0, 10]")
    started = process_time()
    deadline = started + args.seconds - 0.03
    optimized = load_optimized()
    result = {"scope": "three fixed semigroups; all unordered center pairs, each leaf assignment optimized by cut",
              "cpu_limit_seconds": args.seconds,
              "abstract_separation": abstract_separation(deadline),
              "fixed": [fixed_semigroup(P, optimized, deadline) for P in FIXED],
              "source_sha256": {name: sha256((HERE / name).read_bytes()).hexdigest()
                                for name in (Path(__file__).name, "optimized-cover-boundary.py",
                                             "verify_semigroup.py")}}
    result["verification_cpu_seconds"] = process_time() - started
    assert result["verification_cpu_seconds"] <= args.seconds
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"verification_cpu_seconds": result["verification_cpu_seconds"],
                      "fixed": [{"generator": row["generator"],
                                 "best_star_wilf_bound": row["best_star_wilf_bound"],
                                 "center": row["best_double_center"]["center"],
                                 "double_center_wilf_bound": row["best_double_center"]["wilf_bound"],
                                 "double_center_loss": row["best_double_center"]["minimum_loss"],
                                 "full_tree_optimum_interval": row["full_tree_optimum_interval"]}
                                for row in result["fixed"]]}, indent=2))


if __name__ == "__main__":
    main()
