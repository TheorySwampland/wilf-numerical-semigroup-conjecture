"""Explore exact single-point flips of fixed cyclic downset transversals."""

from __future__ import annotations

import argparse
import heapq
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path


def shifted(x, i, amount):
    return x[:i] + (x[i] + amount,) + x[i + 1:]


def check_points(B, m, u):
    d = len(u)
    assert len(B) == m
    assert len({sum(a * b for a, b in zip(x, u)) % m for x in B}) == m
    assert all(len(x) == d and all(a >= 0 for a in x) for x in B)
    assert (0,) * d in B
    assert all(tuple(int(i == j) for i in range(d)) in B for j in range(d))
    assert all(shifted(x, i, -1) in B for x in B for i, a in enumerate(x) if a)


def evaluate(B, m, u):
    d = len(u)
    order = sorted(B, key=lambda x: (-sum(x), x))
    height, boundary = {}, {}
    for x in order:
        children = [shifted(x, i, 1) for i in range(d)]
        height[x] = max((height[y] + 1 for y in children if y in B), default=0)
        boundary[x] = sum(x[i] + 1 for i, y in enumerate(children) if y not in B)
    C = sum(boundary[x] * height[x] for x in B)
    mass = sorted(boundary.values(), reverse=True)
    assert sum(mass) == d * m
    Rsort = sum(i * b for i, b in enumerate(mass))
    Q = (d - 1) * m * (m - 1) // 2
    labels = {x: sum(a * b for a, b in zip(x, u)) % m for x in B}
    hist = [0] * m
    for x in B:
        hist[labels[x]] = boundary[x]
    R = [sum(b * ((-r) % m) for r, b in enumerate(hist))]
    for r in range(1, m):
        R.append(R[-1] + d * m - m * hist[r])
    assert all((Q - r) % m == 0 for r in R)
    H = [(Q - r) // m for r in R]
    return {"C": C, "R_sort": Rsort, "Q": Q, "rounded_margin": C - (Q - Rsort) // m, "raw_sorting_margin": Rsort + m * C - Q, "minimum_C_minus_H": C - max(H), "max_degree": max(map(sum, B)), "degree_histogram": dict(Counter(map(sum, B))), "R": R, "H": H, "point_data": [{"x": x, "b": boundary[x], "h": height[x]} for x in sorted(B)]}


def flip_edges(B, m, u):
    d = len(u)
    by_residue = {sum(a * b for a, b in zip(x, u)) % m: x for x in B}
    maxima = {x for x in B if sum(x) >= 2 and all(shifted(x, i, 1) not in B for i in range(d))}
    outside = {shifted(x, i, 1) for x in B for i in range(d)} - B
    edges = []
    minimal_outside = 0
    for q in sorted(outside):
        predecessors = [shifted(q, i, -1) for i, a in enumerate(q) if a]
        if not all(x in B for x in predecessors):
            continue
        minimal_outside += 1
        p = by_residue[sum(a * b for a, b in zip(q, u)) % m]
        if p in maxima and p not in predecessors:
            edges.append((p, q))
    return edges, {"removable_maximum_count": len(maxima), "minimal_outside_count": minimal_outside, "legal_edge_count": len(edges)}


def walk_dicts(obj, trail=""):
    if isinstance(obj, dict):
        yield trail, obj
        for key, value in obj.items():
            yield from walk_dicts(value, trail + "/" + key)
    elif isinstance(obj, list):
        for i, value in enumerate(obj):
            yield from walk_dicts(value, trail + "/" + str(i))


def load_sources(work, base):
    sources, seen, rejected = [], set(), Counter()
    for name in ["modular-adversary.json", "maximal-residue-search.json", "sorting-adversary.json", "rounded-adversary.json"]:
        for trail, item in walk_dicts(json.loads((work / name).read_text())):
            if not all(k in item for k in ["m", "u", "B"]):
                continue
            m, u, B = item["m"], item["u"], frozenset(tuple(x) for x in item["B"])
            weights = item.get("weights", item.get("cost"))
            if not (m <= 120 and 3 <= len(u) <= 8):
                rejected["dimension_or_multiplicity"] += 1
                continue
            if weights is None or any(w <= m or w % m != r for w, r in zip(weights, u)):
                rejected["not_actual_congruent_cost"] += 1
                continue
            key = m, tuple(u), B
            if key in seen:
                rejected["duplicate_source"] += 1
                continue
            try:
                check_points(B, m, u)
            except AssertionError:
                rejected["inactive_axis_or_invalid_points"] += 1
                continue
            if not (max(weights) < 2 * min(weights) and len(set(u)) == len(u)):
                if base.minimal_generators(m, list(weights)) != sorted([m] + weights):
                    rejected["nonprimitive_generator"] += 1
                    continue
            assert base.representative(m, u, weights) == B
            seen.add(key)
            sources.append({"source_file": name, "source_path": trail, "m": m, "u": u, "weights": weights, "B": B})
    return sources, dict(rejected)


def exact_certificate(index, source, B, data, parent):
    m, u = source["m"], source["u"]
    check_points(B, m, u)
    for row in data["point_data"]:
        x = tuple(row["x"])
        h = max(sum(y) - sum(x) for y in B if all(a >= b for a, b in zip(y, x)))
        assert h == row["h"]
    for r in range(m):
        R = sum(row["b"] * ((r - sum(a * b for a, b in zip(row["x"], u))) % m) for row in data["point_data"])
        assert R == data["R"][r]
    path = []
    here = B
    while parent[(index, here)] is not None:
        previous, p, q = parent[(index, here)]
        assert here == previous - {p} | {q}
        assert sum(p) >= 2 and all(shifted(p, i, 1) not in previous for i in range(len(u)))
        assert all(shifted(q, i, -1) in previous - {p} for i, a in enumerate(q) if a)
        assert sum(a * b for a, b in zip(p, u)) % m == sum(a * b for a, b in zip(q, u)) % m
        check_points(previous, m, u)
        path.append({"removed": p, "added": q})
        here = previous
    assert here == source["B"]
    path.reverse()
    return {"source_index": index, "m": m, "u": u, "source_weights": source["weights"], "source_B": sorted(source["B"]), "flip_path": path, "B": sorted(B), **data, "verification": "all path point sets, removals, additions, residues, active units, direct upper heights, and all residue targets checked exactly", "cost_realizability": "not tested for any changed shape"}


def run(args):
    started = time.process_time()
    wall = time.monotonic()
    work = Path(args.work).resolve()
    sys.path.insert(0, str(work))
    import modular_adversary as base
    sources, rejected = load_sources(work, base)
    heap, parent, metrics, stats = [], {}, {}, []
    serial = 0
    best = None
    candidate = None
    for i, source in enumerate(sources):
        B, m, u = source["B"], source["m"], source["u"]
        data = evaluate(B, m, u)
        edges, edge_stat = flip_edges(B, m, u)
        stats.append({"source_index": i, "source_file": source["source_file"], "source_path": source["source_path"], "m": m, "d": len(u), "source_rounded_margin": data["rounded_margin"], "source_minimum_C_minus_H": data["minimum_C_minus_H"], "source_edge": edge_stat, "visited": 1, "expanded": 0, "directed_edges": 0, "maximum_depth": 0})
        parent[(i, B)], metrics[(i, B)] = None, data
        heapq.heappush(heap, (data["rounded_margin"] / m, serial, i, B, 0))
        serial += 1
    while heap and time.process_time() - started < args.seconds - 1:
        _, _, i, B, depth = heapq.heappop(heap)
        source = sources[i]
        m, u = source["m"], source["u"]
        edges, _ = flip_edges(B, m, u)
        stats[i]["expanded"] += 1
        stats[i]["directed_edges"] += len(edges)
        for p, q in edges:
            new = B - {p} | {q}
            if (i, new) in parent:
                continue
            check_points(new, m, u)
            data = evaluate(new, m, u)
            parent[(i, new)] = B, p, q
            metrics[(i, new)] = data
            stats[i]["visited"] += 1
            stats[i]["maximum_depth"] = max(stats[i]["maximum_depth"], depth + 1)
            key = data["rounded_margin"] / m, data["minimum_C_minus_H"] / m
            if best is None or key < best[0]:
                best = key, i, new
            if data["rounded_margin"] < 0 or data["minimum_C_minus_H"] < 0:
                candidate = i, new
                break
            heapq.heappush(heap, (key[0], serial, i, new, depth + 1))
            serial += 1
        if candidate:
            break
    saved = None
    if candidate or best:
        i, B = candidate if candidate else best[1:]
        saved = exact_certificate(i, sources[i], B, metrics[(i, B)], parent)
    pending = Counter(i for _, _, i, _, _ in heap)
    for i, row in enumerate(stats):
        row["pending"] = pending[i]
        row["component_fully_explored"] = pending[i] == 0 and not candidate
    report = {"source_files": ["modular-adversary.json", "maximal-residue-search.json", "sorting-adversary.json", "rounded-adversary.json"], "source_rejection_counts": rejected, "source_count": len(sources), "source_summary": stats, "visited_states": len(parent), "distinct_labeled_point_sets": len({(sources[i]["m"], tuple(sources[i]["u"]), B) for i, B in parent}), "expanded_states": sum(row["expanded"] for row in stats), "directed_edges": sum(row["directed_edges"] for row in stats), "candidate_found": candidate is not None, "rounded_failure_found": saved is not None and saved["rounded_margin"] < 0, "C_less_than_H_found": saved is not None and saved["minimum_C_minus_H"] < 0, "all_source_components_exhausted": not heap and not candidate, "certificate": saved, "cpu_seconds_including_verification": round(time.process_time() - started, 6), "wall_seconds": round(time.monotonic() - wall, 6), "cpu_limit_seconds": args.seconds}
    assert report["cpu_seconds_including_verification"] < args.seconds
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "certificate"}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", default="research/wilf-conjecture/work")
    parser.add_argument("--seconds", type=float, default=20)
    parser.add_argument("--output", default="/private/tmp/wilf-transversal-flip.json")
    run(parser.parse_args())
