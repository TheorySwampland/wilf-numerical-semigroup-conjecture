#!/usr/bin/env python3
"""Bounded all-target audit of genuine largest-generator Apéry sections."""

if not __debug__:
    raise RuntimeError("Assertions are required; do not run with -O or -OO.")

import hashlib
import heapq
import json
import math
from pathlib import Path
import random
import resource
import time


ROOT = Path(__file__).resolve().parent
SEED = 2026090612
SEARCH_CPU = 20.0
HARD_CPU = 25
AUXILIARY_COUNT = 24
FLIP_SECTION_CAP = 160
FLIP_MODULUS_CAP = 250


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def shift(x, i, delta):
    return x[:i] + (x[i] + delta,) + x[i + 1:]


def true_data(generators):
    generators = tuple(sorted(generators))
    assert len(set(generators)) == len(generators)
    assert math.gcd(*generators) == 1
    a = generators[-1]
    # Each listed generator must be primitive, using a separate closure for it.
    for excluded in generators:
        member = bytearray(excluded + 1)
        member[0] = 1
        for n in range(1, excluded + 1):
            member[n] = any(n >= z and member[n-z] for z in generators if z != excluded)
        assert not member[excluded], (generators, excluded)
    weights = generators[:-1]
    infinity = 10**30
    apery = [infinity] * a
    apery[0] = 0
    queue = [(0, 0)]
    while queue:
        value, residue = heapq.heappop(queue)
        if value != apery[residue]:
            continue
        for weight in weights:
            next_value = value + weight
            next_residue = next_value % a
            if next_value < apery[next_residue]:
                apery[next_residue] = next_value
                heapq.heappush(queue, (next_value, next_residue))
    assert max(apery) < infinity
    return {"generators": generators, "a": a, "weights": weights,
            "apery": apery, "values": sorted(apery),
            "g": sum(w // a for w in apery)}


def ordered_section(data, auxiliary=None, reverse=False):
    weights = data["weights"]
    d = len(weights)
    selected = {0: (0,) * d}
    if auxiliary is None:
        key = (lambda x: x[::-1]) if reverse else (lambda x: x)
    else:
        assert len(auxiliary) == d and min(auxiliary) > 0
        key = lambda x: (sum(v*z for v, z in zip(auxiliary, x)), x)
    for value in data["values"][1:]:
        options = [shift(selected[value-w], i, 1)
                   for i, w in enumerate(weights) if value-w in selected]
        assert options
        selected[value] = min(options, key=key)
    return frozenset(selected.values())


def measure(data, section):
    a, weights, g = data["a"], data["weights"], data["g"]
    d = len(weights)
    assert len(section) == a and (0,) * d in section
    assert all(tuple(int(j == i) for j in range(d)) in section for i in range(d))
    by_value = {}
    boundary = [0] * a
    initial = 0
    for x in section:
        assert len(x) == d and all(isinstance(t, int) and t >= 0 for t in x)
        assert all(shift(x, i, -1) in section for i in range(d) if x[i])
        value = sum(z*w for z, w in zip(x, weights))
        assert value not in by_value
        by_value[value] = x
        residue = value % a
        boundary[residue] = sum(x[i]+1 for i in range(d) if shift(x, i, 1) not in section)
        initial += sum(x[i] for i, w in enumerate(weights) if (-value) % a >= a-w)
    assert sorted(by_value) == data["values"]
    assert sum(boundary) == d*a
    all_u = [initial]
    for residue in range(1, a):
        all_u.append(all_u[-1] + d - boundary[residue])
    assert all_u[0] == all_u[-1] + d - boundary[0]
    assert sum(all_u) == sum(data["apery"])
    minimum = min(all_u)
    return {"minimum_U": minimum, "margin": minimum-g,
            "minimum_target": all_u.index(minimum),
            "actual_target": max(data["apery"]) % a,
            "actual_U": all_u[max(data["apery"]) % a],
            "maximum_degree": max(map(sum, section)),
            "all_U": all_u, "boundary_by_residue": boundary}


def exact_neighbors(data, section):
    """Single-point replacements of the SAME INTEGER weight, in fixed order."""
    d, weights = len(data["weights"]), data["weights"]
    selected = {sum(v*w for v, w in zip(x, weights)): x for x in section}
    outside = {shift(x, i, 1) for x in section for i in range(d)} - section
    for added in sorted(outside):
        value = sum(v*w for v, w in zip(added, weights))
        removed = selected.get(value)
        if removed is None:
            continue
        if any(shift(removed, i, 1) in section for i in range(d)):
            continue
        if any(shift(added, i, -1) not in section or shift(added, i, -1) == removed
               for i in range(d) if added[i]):
            continue
        assert sum(v*w for v, w in zip(removed, weights)) == value
        yield section - {removed} | {added}, removed, added, value


def verify_saved_certificate(certificate):
    """Independent integer-membership reconstruction and direct all-target sums."""
    generators = certificate["generators"]
    a = max(generators)
    weights = tuple(certificate["weights"])
    assert sorted(weights + (a,)) == sorted(generators)
    apery = certificate["apery_by_residue"]
    bound = max(apery) + a
    member = [False] * (bound + 1)
    member[0] = True
    for n in range(1, bound + 1):
        member[n] = any(n >= z and member[n-z] for z in generators)
    primitives = [n for n in range(1, a+1) if member[n] and
                  not any(member[j] and member[n-j] for j in range(1, n))]
    assert primitives == generators
    independent_apery = [next(n for n in range(s, bound+1, a) if member[n]) for s in range(a)]
    assert independent_apery == apery
    c = max(apery) - a + 1
    assert c > 0 and not member[c-1] and all(member[c:c+a])
    gaps = [n for n in range(c) if not member[n]]
    g = len(gaps)
    assert g == certificate["g"]
    section = {tuple(x) for x in certificate["section"]}
    d = len(weights)
    assert len(section) == a
    assert all(tuple(int(j == i) for j in range(d)) in section for i in range(d))
    values = []
    boundary = {}
    for x in section:
        assert len(x) == d and all(isinstance(z, int) and z >= 0 for z in x)
        assert all(tuple(x[j] - int(i == j) for j in range(d)) in section
                   for i in range(d) if x[i])
        values.append(sum(x[i]*weights[i] for i in range(d)))
        boundary[x] = sum(x[i]+1 for i in range(d)
                          if tuple(x[j]+int(i == j) for j in range(d)) not in section)
    assert sorted(values) == sorted(apery)
    q = (d-1)*a*(a-1)//2
    all_u, all_r = [], []
    for r in range(a):
        u_value = 0
        r_value = 0
        for x in section:
            value = sum(x[i]*weights[i] for i in range(d))
            residue = (r-value) % a
            r_value += boundary[x] * residue
            u_value += sum(x[i] for i in range(d) if residue >= a-weights[i])
        assert r_value-q == a*(u_value-g)
        all_u.append(u_value)
        all_r.append(r_value)
    assert all_u == certificate["measure"]["all_U"]
    assert min(all_u)-g == certificate["measure"]["margin"]
    assert all_u[max(apery) % a] == certificate["measure"]["actual_U"]
    return {"membership_bound": bound, "c": c, "g": g,
            "gap": gaps, "all_R": all_r, "Q": q,
            "minimum_R_minus_Q": min(all_r)-q,
            "W": len(generators)*(c-g)-c,
            "method": "independent integer membership, primitive positive splits, exact Apéry, lower set, direct U and R for every target"}


def main():
    started = time.process_time()
    resource.setrlimit(resource.RLIMIT_CPU, (HARD_CPU, HARD_CPU))
    rng = random.Random(SEED)
    source_path = Path(__file__).resolve()
    source_hash = hashlib.sha256(source_path.read_bytes()).hexdigest()
    input_hashes = {}

    def read_input(name):
        raw = (ROOT / name).read_bytes()
        input_hashes[name] = hashlib.sha256(raw).hexdigest()
        return json.loads(raw)

    order_input = read_input("factorization-order-verification.json")
    family_input = read_input("coherent-family-verification.json")
    generator_input = read_input("generator-modulus-verification.json")
    max_input = read_input("max-modulus-adversary.json")
    data_cache = {}
    sources = []
    source_index = {}
    seen = {}
    pointsets = {}
    logs = []
    best = None
    failure = False
    cursor = {}

    def register(generators, origin):
        generators = tuple(generators)
        if generators not in data_cache:
            data_cache[generators] = true_data(generators)
            source_index[generators] = len(sources)
            sources.append({"generators": generators, "origin": [origin],
                            "section_count": 0, "minimum_margin": None})
            seen[generators] = set()
        else:
            sources[source_index[generators]]["origin"].append(origin)
        return data_cache[generators]

    def consider(data, section, origin):
        nonlocal best, failure
        section = frozenset(tuple(x) for x in section)
        generators = data["generators"]
        if section in seen[generators]:
            return None
        seen[generators].add(section)
        result = measure(data, section)
        section_id = digest(sorted(section))
        pointsets[section_id] = section
        source_id = source_index[generators]
        record = {"source": source_id, "section_id": section_id,
                  "origin": origin, "margin": result["margin"],
                  "minimum_target": result["minimum_target"],
                  "actual_U": result["actual_U"]}
        logs.append(record)
        source = sources[source_id]
        source["section_count"] += 1
        if source["minimum_margin"] is None or result["margin"] < source["minimum_margin"]:
            source["minimum_margin"] = result["margin"]
        # Prefer positive genus, then smaller a, among equal normalized margins.
        rank = (result["margin"], data["a"], generators)
        if best is None or rank < best[0]:
            best = (rank, {"generators": list(generators), "weights": list(data["weights"]),
                           "a": data["a"], "g": data["g"],
                           "apery_by_residue": data["apery"],
                           "section": sorted(section), "section_id": section_id,
                           "origin": origin, "measure": result})
        failure = result["margin"] < 0
        return record

    def stopped():
        return failure or time.process_time()-started >= SEARCH_CPU

    # First audit saved compatible sections; no factorization-independent choices.
    for name in ("lower_nonmonomial", "monomial_noncoordinate", "nonminimal_actual_target"):
        case = order_input[name]
        data = register(case["generator"], "saved order example: " + name)
        for key in ("section", "ascending_section"):
            if key in case:
                cursor = {"phase": "saved_order", "name": name, "section": key}
                consider(data, [x["point"] for x in case[key]["representative"]],
                         {"kind": "saved_input", "file": "factorization-order-verification.json",
                          "case": name, "section": key})
                if stopped():
                    break
        if stopped():
            break
    if not stopped():
        for case in family_input["small_case"]:
            q = case["q"]
            data = register([4*q, 5*q, 6*q, 7*q, 7*q+1], "saved full lower-section list q=" + str(q))
            assert len(case["all_sections"]) == case["section_count"]
            for index, section in enumerate(case["all_sections"]):
                cursor = {"phase": "saved_family", "q": q, "index": index}
                consider(data, section, {"kind": "saved_input", "file": "coherent-family-verification.json",
                                         "q": q, "section_index": index})
                if stopped():
                    break
            if stopped():
                break

    planned = []
    for case in generator_input["fixed"]:
        planned.append((case["generators"], "old generator-modulus fixed input"))
    if "generators" in generator_input["best"]:
        planned.append((generator_input["best"]["generators"], "old generator-modulus best input"))
    planned.append((max_input["verification"]["generators"], "old max-modulus best input"))
    for q in (2, 6, 8, 12, 16):
        planned.append(([4*q, 5*q, 6*q, 7*q, 7*q+1], "structured scaled <4,5,6,7> q=" + str(q)))
    for p in (2, 3, 5, 8, 12):
        planned.append(([2*p, 3*p, 4*p+1], "structured three-generator p=" + str(p)))
    for r in (3, 4, 5, 6, 8):
        m = r*r+r-1
        planned.append(([m, 2*m-r, 2*m-r+1, 2*m+1], "structured resonant r=" + str(r)))
    for m in (5, 8, 12, 17, 25):
        planned.append(([m, m+1, m+2, 2*m-1], "structured near-interval m=" + str(m)))
    if not stopped():
        for generators, origin in planned:
            cursor = {"phase": "register", "generators": generators}
            register(generators, origin)
            if stopped():
                break

    # Auxiliary orders diversify components before exact-weight corner exploration.
    auxiliary_stop = None
    if not stopped():
        for data in data_cache.values():
            d = len(data["weights"])
            for order_number in range(AUXILIARY_COUNT+2):
                cursor = {"phase": "auxiliary", "generators": data["generators"], "order_number": order_number}
                if order_number < 2:
                    section = ordered_section(data, reverse=bool(order_number))
                    origin = {"kind": "coordinate_lex", "reverse": bool(order_number)}
                else:
                    auxiliary = ([1]*d if order_number == 2 else [rng.randrange(1, 33) for _ in range(d)])
                    section = ordered_section(data, auxiliary=auxiliary)
                    origin = {"kind": "positive_auxiliary", "weight": auxiliary, "tie": "ascending_lex"}
                consider(data, section, origin)
                if stopped():
                    auxiliary_stop = cursor.copy()
                    break
            if stopped():
                break

    flip_stop = []
    if not stopped():
        for data in data_cache.values():
            generators = data["generators"]
            if data["a"] > FLIP_MODULUS_CAP:
                flip_stop.append({"generators": generators, "reason": "modulus_cap"})
                continue
            seeds = [record for record in logs if record["source"] == source_index[generators]]
            queue = [(record["margin"], record["section_id"]) for record in seeds]
            heapq.heapify(queue)
            expanded = []
            accepted = 0
            interrupted_parent = None
            for_search_cap = False
            while queue:
                _, parent_id = heapq.heappop(queue)
                section = pointsets[parent_id]
                expanded.append(parent_id)
                for next_section, removed, added, value in exact_neighbors(data, section):
                    cursor = {"phase": "exact_weight_flip", "generators": generators,
                              "parent": parent_id, "removed": removed, "added": added}
                    record = consider(data, next_section, {"kind": "exact_weight_flip", "parent": parent_id,
                                                          "removed": removed, "added": added, "actual_weight": value})
                    if record is not None:
                        accepted += 1
                        heapq.heappush(queue, (record["margin"], record["section_id"]))
                    if stopped() or accepted >= FLIP_SECTION_CAP:
                        interrupted_parent = parent_id
                        for_search_cap = accepted >= FLIP_SECTION_CAP
                        break
                if stopped() or for_search_cap:
                    break
            flip_stop.append({"generators": generators, "accepted_new_sections": accepted,
                              "expanded_section_ids": expanded,
                              "pending_section_ids": [item[1] for item in sorted(queue)],
                              "interrupted_parent": interrupted_parent,
                              "reason": "first_failure" if failure else "cpu_limit" if stopped() else
                              "new_section_cap" if for_search_cap else "seed_components_exhausted"})
            if stopped():
                break

    assert best is not None
    search_seconds = time.process_time()-started
    certificate = best[1]
    report = {"scope": "All targets for explicitly logged true Apéry lower sections, largest primitive generator modulus; no universal conclusion from no failure.",
              "seed": SEED, "cpu_limit_seconds": HARD_CPU, "search_cutoff_cpu_seconds": SEARCH_CPU,
              "source_sha256": source_hash, "helper_sha256": {},
              "helper_note": "Self-contained standard-library program; no research helper imported.",
              "input_sha256": input_hashes,
              "search_cpu_seconds": search_seconds, "first_failure": failure,
              "source": sources, "planned_extra_sources": planned,
              "section_log": logs, "unique_section_evaluations": len(logs),
              "certificate": certificate, "certificate_sha256": digest(certificate),
              "stop_state": {"cursor": cursor, "auxiliary_stop": auxiliary_stop,
                             "flip": flip_stop, "random_state": rng.getstate(),
                             "reason": "first_failure" if failure else "cpu_limit" if stopped() else "finite_caps_complete"},
              "parameter": {"auxiliary_random_weights": [1, 32], "auxiliary_count_including_all_ones": AUXILIARY_COUNT,
                            "coordinate_orders_per_source": 2, "new_flip_section_cap_per_source": FLIP_SECTION_CAP,
                            "flip_modulus_cap": FLIP_MODULUS_CAP},
              "coverage_warning": "Exact-weight single-point flip components can be disconnected; bounded auxiliary weights do not exhaust monomial orders. Arbitrary compatible sections are not asserted monomial-realizable."}
    destination = ROOT / "coherent-target-adversary.json"
    destination.write_text(json.dumps(report, indent=2) + "\n")
    # Read the actual saved object before using an algorithm independent of search.
    saved = json.loads(destination.read_text())
    assert saved["certificate_sha256"] == digest(saved["certificate"])
    verification_started = time.process_time()
    verification = verify_saved_certificate(saved["certificate"])
    verification["cpu_seconds"] = time.process_time()-verification_started
    report["independent_saved_verification"] = verification
    report["cpu_seconds_before_final_write"] = time.process_time()-started
    assert report["cpu_seconds_before_final_write"] < HARD_CPU
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"first_failure": failure, "sources": len(sources), "sections": len(logs),
                      "best_generators": certificate["generators"], "best_measure": certificate["measure"],
                      "search_cpu_seconds": search_seconds,
                      "verification_cpu_seconds": verification["cpu_seconds"],
                      "total_cpu_seconds_including_final_write": time.process_time()-started}, indent=2))


if __name__ == "__main__":
    main()
