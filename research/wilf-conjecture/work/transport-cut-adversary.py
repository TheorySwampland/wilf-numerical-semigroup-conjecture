"""Check ancestor Hall cuts on stored semigroups and coordinate orders.

One process; exact arithmetic; no generator mutation or semigroup random scan.
The cheap test constructs H legal geometric units. Only an unsuccessful cheap
test invokes the complete reference flow. A final independent flow and cut
certificate is reconstructed for the saved case.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import runpy
import time

import modular_adversary as base

WORK = Path(__file__).resolve().parent
REFERENCE = WORK / "carry_transport_check.py"
REF = runpy.run_path(str(REFERENCE))
FILES = ["carry-transport-verification.json", "carry-adversary-verification.json",
         "higher-degree-bound-verification.json", "modular-adversary.json",
         "maximal-residue-search.json", "sorting-adversary.json", "rounded-adversary.json",
         "carry-bound-verification.json", "transversal-flip.json"]


def dictionaries(value, path=""):
    if isinstance(value, dict):
        yield path, value
        for key, item in value.items():
            yield from dictionaries(item, path + "/" + key)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from dictionaries(item, path + "/" + str(i))


def load_sources():
    sources, seen, rejected = [], set(), Counter()
    for name in FILES:
        for path, item in dictionaries(json.loads((WORK / name).read_text())):
            if "m" not in item:
                continue
            m = item["m"]
            weights = item.get("weights", item.get("cost"))
            if not isinstance(m, int) or not isinstance(weights, list):
                continue
            if not 2 <= m <= 200 or not 3 <= len(weights) <= 32:
                rejected["scope"] += 1
                continue
            if any(not isinstance(w, int) or w <= m for w in weights) or math.gcd(m, *weights) != 1:
                rejected["not_multiplicity_costs"] += 1
                continue
            key = m, tuple(weights)
            if key in seen:
                rejected["duplicate_generator_order"] += 1
                continue
            if len(set(w % m for w in weights)) != len(weights):
                rejected["duplicate_generator_residue"] += 1
                continue
            if max(weights) >= 2 * min(weights):
                if base.minimal_generators(m, weights) != sorted([m] + weights):
                    rejected["nonprimitive"] += 1
                    continue
            seen.add(key)
            sources.append({"source_file": name, "source_path": path, "m": m,
                            "weights": weights, "stored_H": item.get("H_actual", item.get("H", 0))})
    # A saved changed point set is separately treated as an abstract transversal.
    abstract = json.loads((WORK / "transversal-flip.json").read_text())["certificate"]
    return sources, abstract, dict(rejected)


def orders(weights, rng, random_count):
    weights = tuple(weights)
    d = len(weights)
    result, seen = [], set()

    def append(order):
        order = tuple(order)
        if order not in seen:
            seen.add(order)
            result.append(order)

    append(weights)
    append(sorted(weights))
    append(sorted(weights, reverse=True))
    for shift in range(1, d):
        append(weights[shift:] + weights[:shift])
    for i in range(d):
        for j in range(i + 1, d):
            order = list(weights)
            order[i], order[j] = order[j], order[i]
            append(order)
    if d <= 7:
        for order in itertools.permutations(weights):
            append(order)
    else:
        for _ in range(random_count):
            order = list(weights)
            rng.shuffle(order)
            append(order)
    return result


def all_H(B, boundary, m, u):
    d = len(u)
    histogram = [0] * m
    for p in B:
        histogram[base.residue(p, u, m)] = boundary[p]
    R = [sum(b * ((-r) % m) for r, b in enumerate(histogram))]
    for r in range(1, m):
        R.append(R[-1] + d * m - m * histogram[r])
    Q = (d - 1) * m * (m - 1) // 2
    assert all((Q - value) % m == 0 for value in R)
    return [(Q - value) // m for value in R]


def greedy_units(B, boundary, height, positive, needed):
    remaining = {(y, level): boundary[y] for y in B if boundary[y]
                 for level in range(1, height[y] + 1)}
    slots = sorted(remaining, key=lambda slot: (-sum(slot[0]), -slot[1], slot[0]))
    value = 0
    delivery = []
    for tip in sorted(positive, key=lambda p: (sum(p), p)):
        demand = positive[tip]
        for y, level in slots:
            if not remaining[y, level] or not REF["below"](y, tip) or level > sum(tip) - sum(y):
                continue
            amount = min(demand, remaining[y, level], needed - value)
            if amount:
                remaining[y, level] -= amount
                demand -= amount
                value += amount
                delivery.append({"source": y, "level": level, "tip": tip, "amount": amount})
            if not demand or value == needed:
                break
        if value == needed:
            break
    return value, delivery


def check_target(B, boundary, height, m, u, target, expected_H):
    positive, negative, G, values, fibers = REF["fiber_demand"](B, u, m, target)
    root = m - 1 - target
    A, P = root + negative, sum(positive.values())
    assert P - A == G - root == expected_H
    C = sum(boundary[p] * height[p] for p in B)
    value, delivery = greedy_units(B, boundary, height, positive, expected_H)
    full = None
    if value < expected_H:
        full = REF["ancestor_transport"](B, boundary, height, positive, A)
        value = full["maximum_geometric_integer_flow"]
    return {"target": target, "H": expected_H, "C": C, "P": P, "N_Psi": negative,
            "root_pool": root, "A": A, "geometric_flow_lower_bound": value,
            "candidate_holds": value >= expected_H, "full_flow_used": full is not None,
            "reference_full_flow": full, "positive": positive, "nonzero_fiber": fibers,
            "greedy_delivery": delivery}


class Dinic:
    def __init__(self, size):
        self.graph = [[] for _ in range(size)]

    def edge(self, source, target, capacity):
        forward = [target, capacity, len(self.graph[target]), capacity]
        reverse = [source, 0, len(self.graph[source]), 0]
        self.graph[source].append(forward)
        self.graph[target].append(reverse)
        return source, len(self.graph[source]) - 1

    def maximum(self, source, sink):
        total = 0
        while True:
            depth = [-1] * len(self.graph)
            depth[source] = 0
            queue = deque([source])
            while queue:
                node = queue.popleft()
                for target, capacity, _, _ in self.graph[node]:
                    if capacity and depth[target] < 0:
                        depth[target] = depth[node] + 1
                        queue.append(target)
            if depth[sink] < 0:
                return total
            cursor = [0] * len(self.graph)

            def send(node, amount):
                if node == sink:
                    return amount
                while cursor[node] < len(self.graph[node]):
                    edge = self.graph[node][cursor[node]]
                    target, capacity, reverse, _ = edge
                    if capacity and depth[target] == depth[node] + 1:
                        moved = send(target, min(amount, capacity))
                        if moved:
                            edge[1] -= moved
                            self.graph[target][reverse][1] += moved
                            return moved
                    cursor[node] += 1
                return 0

            while True:
                amount = send(source, 10 ** 18)
                if not amount:
                    break
                total += amount


def independent_certificate(saved):
    started = time.process_time()
    B, m, u, target = saved["B"], saved["m"], saved["u"], saved["target"]
    d = len(u)
    base.verify(B, m, u)
    assert all(tuple(int(i == j) for i in range(d)) in B for j in range(d))
    actual = saved["scope"] == "actual canonical Apéry"
    if actual:
        weights = saved["weights"]
        assert base.representative(m, u, weights) == B
        apery = [sum(x * w for x, w in zip(p, weights)) for p in B]
        assert all(w in apery and not any(x > 0 and y > 0 and x + y == w for x in apery for y in apery)
                   for w in weights)
        assert saved["actual_target"] == max(apery) % m
    boundary = {p: sum(p[i] + 1 for i in range(d) if REF["increment"](p, i) not in B) for p in B}
    height = {p: max(sum(q) - sum(p) for q in B if all(x <= y for x, y in zip(p, q))) for p in B}
    positive, negative = Counter(), 0
    phi = lambda p: sum(x * v for x, v in zip(p, u)) % m
    for i in range(d):
        for origin in sorted(p for p in B if p[i] == 0):
            length = 0
            while REF["increment"](origin, i, length + 1) in B:
                length += 1
            tip = REF["increment"](origin, i, length)
            prefix = origin[:i] + (0,) * (d - i)
            q, s = (target - phi(prefix)) % m, (target - phi(tip)) % m
            psi = 0
            for k in range(length):
                beta = phi((0,) * i + (k,) + origin[i + 1:])
                psi += int(q < beta) - int(beta >= m - s)
            positive[tip] += max(0, psi)
            negative += max(0, -psi)
    positive = Counter({p: amount for p, amount in positive.items() if amount})
    assert positive == saved["positive"] and negative == saved["N_Psi"]
    tips = sorted(positive)
    supplies = [(p, level) for p in sorted(B) if boundary[p]
                for level in range(1, height[p] + 1)]
    source, sink = 0, len(supplies) + len(tips) + 1
    graph = Dinic(sink + 1)
    P = sum(positive.values())
    links = {}
    for j, (p, level) in enumerate(supplies, 1):
        graph.edge(source, j, boundary[p])
        for k, tip in enumerate(tips, len(supplies) + 1):
            if all(x <= y for x, y in zip(p, tip)) and level <= sum(tip) - sum(p):
                links[p, level, tip] = graph.edge(j, k, P + 1)
    for k, tip in enumerate(tips, len(supplies) + 1):
        graph.edge(k, sink, positive[tip])
    flow = graph.maximum(source, sink)
    reachable = {source}
    queue = [source]
    for node in queue:
        for adjacent, capacity, _, _ in graph.graph[node]:
            if capacity and adjacent not in reachable:
                reachable.add(adjacent)
                queue.append(adjacent)
    unmatched_side = [tip for k, tip in enumerate(tips, len(supplies) + 1) if k not in reachable]
    ideal = {p for p in B if any(all(x <= y for x, y in zip(p, tip)) for tip in unmatched_side)}
    ideal_height = {p: max(sum(q) - sum(p) for q in ideal if all(x <= y for x, y in zip(p, q))) for p in ideal}
    capacity = sum(boundary[p] * ideal_height[p] for p in ideal)
    demand = sum(positive[p] for p in ideal)
    Delta = P - flow
    assert Delta == demand - capacity
    assert all(REF["increment"](p, i, -1) in ideal for p in ideal for i, x in enumerate(p) if x)
    delivered, used, received = [], Counter(), Counter()
    for (p, level, tip), (node, position) in links.items():
        edge = graph.graph[node][position]
        amount = edge[3] - edge[1]
        if amount:
            assert amount > 0 and level <= sum(tip) - sum(p)
            used[p, level] += amount
            received[tip] += amount
            delivered.append({"source": p, "level": level, "tip": tip, "amount": amount})
    assert sum(used.values()) == sum(received.values()) == flow
    assert all(amount <= boundary[p] for (p, _), amount in used.items())
    assert all(amount <= positive[p] for p, amount in received.items())
    A = m - 1 - target + negative
    H = P - A
    C = sum(boundary[p] * height[p] for p in B)
    R = sum(boundary[p] * ((target - phi(p)) % m) for p in B)
    Q = (d - 1) * m * (m - 1) // 2
    assert Q - R == m * H and (H, C, A) == (saved["H"], saved["C"], saved["A"])
    verify_cpu = time.process_time() - started
    assert verify_cpu < 2
    return {"scope": saved["scope"], "m": m, "u": u, "weights": saved.get("weights"),
            "target": target, "actual_target": saved.get("actual_target"),
            "target_is_actual": actual and target == saved["actual_target"],
            "B": sorted(B), "C": C, "H": H, "R": R, "Q": Q, "P": P,
            "N_Psi": negative, "A": A, "maximum_geometric_flow": flow,
            "Delta": Delta, "Delta_minus_A": Delta - A, "H_le_C": H <= C,
            "true_lower_ideal": sorted(ideal), "ideal_is_proper": ideal != B,
            "ideal_demand": demand, "ideal_capacity_with_original_boundary": capacity,
            "positive_demand": [{"tip": p, "amount": positive[p]} for p in tips],
            "point_data": [{"p": p, "b_B": boundary[p], "h_B": height[p],
                            "h_D": ideal_height.get(p)} for p in sorted(B)],
            "optimal_integral_flow": delivered, "nonzero_fiber": saved["nonzero_fiber"],
            "source_index": saved.get("source_index"), "flip_path": saved.get("flip_path"),
            "verification_cpu_seconds": round(verify_cpu, 6),
            "optimality_certificate": "feasible integral flow plus exact matching lower-ideal deficit",
            "all_point_support_primitive_demand_flow_and_cut_checks_passed": True}


def run(args):
    started, wall = time.process_time(), time.monotonic()
    rng = random.Random(args.seed)
    sources, abstract, rejected = load_sources()
    schedule = [orders(source["weights"], rng, args.random_orders) for source in sources]
    seen_orders, seen_shapes = set(), set()
    counts = Counter()
    best = failure = None
    completed = [0] * len(sources)
    stop_state = None
    actual_pending = True

    def evaluate_shape(B, m, u, metadata):
        nonlocal best, failure, stop_state
        base.verify(B, m, u)
        assert all(tuple(int(i == j) for i in range(len(u))) in B for j in range(len(u)))
        key = m, tuple(u), frozenset(B)
        if key in seen_shapes:
            counts["duplicate_labeled_shapes"] += 1
            return
        seen_shapes.add(key)
        boundary, height = REF["geometry"](B, len(u))
        H = all_H(B, boundary, m, u)
        counts["labeled_shapes"] += 1
        counts["target_residues_classified"] += m
        automatic = sum(h <= 0 for h in H)
        counts["H_nonpositive_automatic_pass"] += automatic
        counts["target_residues_covered"] += automatic
        mixed_axes = {i for p in B if sum(x > 0 for x in p) >= 2
                      for i, x in enumerate(p) if x}
        q, k = len(mixed_axes), len(u) - len(mixed_axes)
        if k >= max(0, q - 1):
            # The parallel analytic Hall audit proves Delta <= root_pool for
            # a q-dimensional core plus at least q-1 independent pure axes,
            # in every coordinate order. This is a theorem skip, not a flow.
            positive_count = sum(h > 0 for h in H)
            counts["core_plus_pure_axes_theorem_pass"] += positive_count
            counts["target_residues_covered"] += positive_count
            return
        actual = metadata.get("actual_target")
        targets = ([actual] if actual is not None and H[actual] > 0 else [])
        targets += [r for r in range(m) if H[r] > 0 and r != actual]
        for target in targets:
            stop_state = {**metadata, "target": target, "target_completed": False,
                          "remaining_positive_targets": targets[targets.index(target):]}
            if time.process_time() - started >= args.search_seconds:
                return
            counts["positive_H_transport_evaluations"] += 1
            counts["actual_positive_H_evaluations"] += int(target == actual)
            result = check_target(B, boundary, height, m, u, target, H[target])
            counts["target_residues_covered"] += 1
            stop_state["target_completed"] = True
            stop_state["remaining_positive_targets"] = targets[targets.index(target) + 1:]
            counts["full_reference_flow_evaluations"] += int(result["full_flow_used"])
            saved = {"B": B, "m": m, "u": list(u), **metadata, **result}
            if best is None or (saved["H"], saved["P"], -saved["C"]) > (best["H"], best["P"], -best["C"]):
                best = saved
            if not result["candidate_holds"]:
                failure = saved
                print(json.dumps({"counterexample_found": True, **{k: saved[k] for k in ["m", "target", "H", "C", "P", "A"]}}), flush=True)
                return

    # Round-robin coordinate orders put every original stored source first.
    for round_index in range(max(map(len, schedule), default=0)):
        for source_index, source in enumerate(sources):
            if round_index >= len(schedule[source_index]):
                continue
            if time.process_time() - started >= args.actual_seconds or failure:
                break
            weights = schedule[source_index][round_index]
            key = source["m"], weights
            completed[source_index] += 1
            if key in seen_orders:
                counts["duplicate_generator_orders"] += 1
                continue
            seen_orders.add(key)
            B, apery = REF["canonical_apery"](source["m"], weights)
            counts["canonical_order_evaluations"] += 1
            metadata = {"scope": "actual canonical Apéry", "source_index": source_index,
                        "coordinate_order_index": round_index, "weights": list(weights),
                        "actual_target": max(apery) % source["m"]}
            stop_state = metadata
            evaluate_shape(B, source["m"], [w % source["m"] for w in weights], metadata)
        if time.process_time() - started >= args.actual_seconds or failure:
            break
    else:
        actual_pending = False
    # The saved legal flip result is a separately identified abstract source.
    if not failure and time.process_time() - started < args.search_seconds and abstract is not None:
        B = {tuple(p) for p in abstract["B"]}
        evaluate_shape(B, abstract["m"], abstract["u"], {"scope": "abstract stored cyclic transversal", "source_file": "transversal-flip.json"})
    abstract_pending = False
    if not failure and time.process_time() - started < args.search_seconds:
        flip_module = runpy.run_path(str(WORK / "transversal-flip.py"))
        queue, visited = deque(), set()
        for source_index, source in enumerate(sources):
            m, weights = source["m"], source["weights"]
            if m > 120 or len(weights) > 8:
                continue
            u = tuple(w % m for w in weights)
            B, _ = REF["canonical_apery"](m, weights)
            B = frozenset(B)
            key = m, u, B
            if key not in visited:
                visited.add(key)
                queue.append((source_index, m, u, B, []))
        while queue and not failure and time.process_time() - started < args.search_seconds:
            source_index, m, u, B, path = queue.popleft()
            counts["abstract_component_states_expanded"] += 1
            metadata = {"scope": "abstract fixed-label flip component", "source_index": source_index,
                        "flip_path": path}
            evaluate_shape(B, m, u, metadata)
            if failure:
                break
            edges, _ = flip_module["flip_edges"](B, m, u)
            counts["abstract_component_directed_edges"] += len(edges)
            for removed, added in edges:
                following = B - {removed} | {added}
                key = m, u, following
                if key not in visited:
                    visited.add(key)
                    queue.append((source_index, m, u, following,
                                  path + [{"removed": removed, "added": added}]))
        counts["abstract_component_states_discovered"] = len(visited)
        counts["abstract_component_queue_remaining"] = len(queue)
        abstract_pending = bool(queue)
    search_cpu = time.process_time() - started
    checked = independent_certificate(failure or best) if failure or best else None
    report = {"seed": args.seed, "source_files": FILES, "source_rejection_counts": rejected,
              "source_sha256": {name: hashlib.sha256((WORK / name).read_bytes()).hexdigest() for name in FILES},
              "random_order_proposals_per_large_dimension_source": args.random_orders,
              "source": sources, "scheduled_order_count": list(map(len, schedule)),
              "completed_order_count": completed, "counts": dict(counts),
              "actual_coordinate_phase_cpu_limit": args.actual_seconds,
              "search_cpu_limit": args.search_seconds, "search_cpu_seconds": round(search_cpu, 6),
              "process_cpu_seconds_including_verification": round(time.process_time() - started, 6),
              "wall_seconds": round(time.monotonic() - wall, 6), "total_cpu_limit": args.total_seconds,
              "transport_cut_failure_found": failure is not None,
              "stop_reason": "transport_cut_failure" if failure else ("search_cpu_limit" if abstract_pending else
                                ("actual_phase_limit_then_abstract_components_exhausted" if actual_pending else "finite_schedule_exhausted")),
              "complete_stop_state": {"last_work_item": stop_state, "random_state_after_schedule": rng.getstate(),
                                      "actual_order_schedule_pending": actual_pending,
                                      "abstract_component_queue_pending": abstract_pending,
                                      "continuation_checkpoint": "The source hashes, schedule seed, completed per-source order counts, last target status, and deterministic FIFO expansion count specify the exact replay prefix; replay reconstructs any pending frontier."},
              "certificate": checked, "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "reference_sha256": hashlib.sha256(REFERENCE.read_bytes()).hexdigest()}
    assert report["process_cpu_seconds_including_verification"] < args.total_seconds
    Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k not in ["source", "certificate", "complete_stop_state"]}), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertion checks are required; do not run with -O or PYTHONOPTIMIZE.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20260906)
    parser.add_argument("--search-seconds", type=float, default=22.5)
    parser.add_argument("--actual-seconds", type=float, default=12)
    parser.add_argument("--total-seconds", type=float, default=25)
    parser.add_argument("--random-orders", type=int, default=256)
    parser.add_argument("--output", default=str(Path(__file__).with_suffix(".json")))
    args = parser.parse_args()
    if not 0 < args.actual_seconds <= args.search_seconds < args.total_seconds <= 25:
        parser.error("require 0 < actual-seconds <= search-seconds < total-seconds <= 25")
    run(args)
