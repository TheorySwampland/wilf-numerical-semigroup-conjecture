"""Offline cross-checks for the two articles and two significance notes."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from heapq import heappop, heappush
from math import comb, gcd
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
STEMS = ("paper-en", "paper-zh", "significance-en", "significance-zh")


def require(test, message):
    if not test:
        raise ValueError(message)


def formulas(text):
    """Allow different word order in a paragraph and translations of table headings."""
    paragraphs = text.strip().split("\n\n")
    inline = [Counter(re.findall(r"\$([^$]+)\$", p)) for p in paragraphs]
    blocks = re.findall(
        r"\\begin\{(equation\*?|align\*?|multline\*?)\}(.*?)\\end\{\1\}|\\\[(.*?)\\\]",
        text, re.S,
    )
    displays = [re.sub(r"\\text\{[^{}]*\}|\s+", "", a + b) for _, a, b in blocks]
    markers = re.findall(
        r"\\(begin|end|cite|label|ref|eqref|Doi|Arxiv|Hexagon)(?:\[[^]]*\])?\{([^}]+)\}",
        text,
    )
    return inline, displays, markers


def compare_sources():
    names = []
    for lang in ("en", "zh"):
        roots = [(TEX / f"{kind}-{lang}.tex").read_text(encoding="utf-8")
                 for kind in ("paper", "significance")]
        names.append(re.findall(r"\\input\{([^}]+)\}", "\n".join(roots).replace(lang + "/", "")))
    require(names[0] == names[1], "different input order")
    counts = Counter()
    cited, labels, references = set(), [], set()
    for name in names[0]:
        if name in ("style", "reference"):
            continue
        en, zh = (formulas((TEX / lang / f"{name}.tex").read_text(encoding="utf-8"))
                  for lang in ("en", "zh"))
        for i, kind in enumerate(("inline math", "display", "structural marker")):
            require(en[i] == zh[i], f"{name} differs in {kind}")
        counts["inline"] += sum(sum(p.values()) for p in en[0])
        counts["display"] += len(en[1])
        for key, value in en[2]:
            if key == "cite":
                cited.update(value.split(","))
            elif key == "label":
                labels.append(value)
            elif key in ("ref", "eqref"):
                references.add(value)
    bib = re.findall(r"\\bibitem\{([^}]+)\}", (TEX / "reference.tex").read_text(encoding="utf-8"))
    require(cited == set(bib) and len(cited) == len(bib), "bibliography mismatch")
    require(len(labels) == len(set(labels)) and references <= set(labels), "label mismatch")
    print(f"Parallel text per language: {counts['inline']} inline formulas, "
          f"{counts['display']} displays, {len(labels)} labels, {len(bib)} references")


def apery(generators):
    """Least weights by residue, followed by counts of unordered minimal factorizations."""
    m, *steps = sorted(generators)
    dist = [0] + [float("inf")] * (m - 1)
    queue = [(0, 0)]
    while queue:
        w, r = heappop(queue)
        if w != dist[r]:
            continue
        for p in steps:
            z = (r + p) % m
            if w + p < dist[z]:
                dist[z] = w + p
                heappush(queue, (w + p, z))
    require(all(isinstance(x, int) for x in dist), "missing residue")
    weights = sorted(dist)
    count = {w: int(w == 0) for w in weights}
    for p in steps:
        for w in weights:
            count[w] += count.get(w - p, 0)
    require(all(count[p] == 1 for p in steps), "redundant generator")
    M = weights[-1]
    return M - m + 1, sum((M - w) // m for w in weights), count


def examples():
    m, c = 24, 90
    left = {0}
    for w in range(1, c):
        if any(w - p in left for p in (24, 28, 43, 44, 47)):
            left.add(w)
    known = left.union(range(c, c + m))
    gen = sorted(known.difference({x + y for x in left if x for y in left if y}, {0}))
    require(gen == [24, 28, 43, 44, 47, 93, 97, 98, 101, 102, 105, 106, 107, 109, 113],
            "full list of minimal generators")
    conductor, n, count = apery(gen)
    require((conductor, n, len(gen) * n - c) == (90, 20, 210), "deletion example")
    graph = {p: {q for q in gen[1:] if p + q < c and p + q in count} for p in gen[1:]}
    require(all(count[p + q] == 1 for p in graph for q in graph[p]), "ambiguous edge")
    core = set(graph)
    removed = []
    while True:
        layer = {p for p in core if len(graph[p] & core) <= 1}
        if not layer:
            break
        removed.append(layer)
        core -= layer
    require(core == {43, 44} and removed == [set(gen[5:]) | {47}, {28}], "deletion order")
    print("Deletion: m=24, e=15, c=90, |L|=20, W=210, surviving generators 43 and 44")

    b = 14
    m = b ** 3
    A = {i * b ** j for i in range(b) for j in range(3)}
    t = b * b + b + 2
    for K, add_generator in ((b, False), (1, True)):
        P = K * m + 3 * t - 1
        Q = P + t
        gen = [m] + ([P] if add_generator else []) + [Q + a for a in sorted(A)]
        c, n, count = apery(gen)
        require(c == 3 * Q and len(gen) == 3 * b - 1 + add_generator, "digit example")
        if add_generator:
            require(3 * m < c <= 4 * m and 4 * P == c + m - 1, "fourth depth")
            require(all(count[w] == 1 for w in (2 * P, P + Q, 2 * Q)), "retained loops")
        else:
            require(3 * gen[1] == c, "second generator")
        print(f"Digits: m={m}, e={len(gen)}, p={gen[1]}, c={c}, |L|={n}, W={len(gen)*n-c}")


def arithmetic():
    # Small cases of the exact identities, independent of the examples.
    for m in range(2, 21):
        for c in range(m):
            delta = sum((j - c) // m - (2 * j - c) // m for j in range(m))
            g = gcd(2, m)
            require(-2 * delta == m + g - 2 - 2 * ((-c) % g), "position count")
        for s in range(1, m):
            for h in range(s + 1, max(m, 3 * s) + 1):
                if h > 3 * s and (h > 4 * s + 1 or h > m):
                    continue
                target = [int(j < s) + int(j < min(s, h-s)) + int(j + 2*s < h)
                          for j in range(m)]
                require(sum(target) == h, "redistribution")
                for j in range(s):
                    if j + s < m:
                        require(target[j+s] == int(j < h-3*s), "first shift")
                    if j + 2*s < m:
                        require(target[j+2*s] == int(h == 4*s+1 and j == 0), "second shift")

    for d, value in ((17, F(61427, 128)), (18, 560), (19, F(83013, 128)), (20, 969)):
        u, K = (F(3*d-2, 4), d//2) if d < 20 else (F(6*d-8, 7), (d+1)//2)
        require((u+3)*(u+2)*(u+1)/6 == value < comb(K+4, 4) < 2**(K+1), "cutoff")

    for d, theta, h, n, low, high in (
        (3, F(1, 4), 3, 4, "0.230", "0.201"),
        (8, F(1, 3), 4, 3, "0.310", "0.308"),
        (9, F(2, 5), 9, 4, "0.530", "0.476"),
    ):
        lb = F(h, h+1)**n * (1-1/(2**n*theta)) - h/(2000*(F(1, 2)+F(1, h))*theta)
        ub = d*theta/(d+1-F(d, 2000)-theta) if d < 9 else (7*theta+1)/(8*F("0.9995"))
        require(lb > F(low) > F(high) > ub, "reference step")
    require(F("0.96") - F(1, 489) - F(18, 240)/F("0.92") > F(7, 8), "band")
    require(2/(F("0.956")*F("999.5")) < F("0.0021"), "collision coefficient")

    def poly(g, r):
        k = F("0.96") if g == 3 else F("0.84")
        return k*r*(r+g-1+F(7*g*g, 8)) - (1+F(1, 100)*r)*(r+g)*(r+g-1)

    require(poly(3, F("1.9")) == F("2.00451") and poly(3, 16) == F("0.72"), "g=3")
    # Both polynomial identities have degree at most three.
    for z in range(4):
        g = z + 4
        require(poly(g, F("1.9")) == F("0.3775")*z*z + F("1.7628")*z + F("0.70511"), "left")
        require(poly(g, 3*g+3) == F("1.725")*z**3 + F("15.905")*z*z
                + F("38.78")*z + F("9.9"), "right")
    print("Integer positions, shifts, cutoffs and rational coefficients checked")


def check_build():
    numbers = []
    for name in STEMS:
        stem = TEX / ".aux" / name
        log = stem.with_suffix(".log").read_text(encoding="utf-8", errors="replace")
        issues = re.findall(r"^.*(?:Warning:|Overfull|Underfull|Missing character|^! ).*$", log, re.M)
        require("Output written on" in log and not issues, f"{name}: {issues[:5]}")
        require(stem.with_suffix(".pdf").is_file(), f"{name}: missing PDF")
        if name.startswith("paper-"):
            aux = stem.with_suffix(".aux").read_text(encoding="utf-8")
            numbers.append(re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux, re.M))
    require(numbers[0] and numbers[0] == numbers[1], "compiled numbering mismatch")
    print(f"Four clean build logs and {len(numbers[0])} matching compiled labels")


def checksums():
    out = ROOT / "output" / "pdf"
    lines = (out / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    require(len(lines) == 4 and {line.split()[1] for line in lines} == {s+".pdf" for s in STEMS},
            "unexpected PDF list")
    for row in lines:
        expected, file = row.split()
        require(sha256((out / file).read_bytes()).hexdigest() == expected, file)
    print("Four review PDFs match SHA256SUMS")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--source", action="store_true", help="skip PDF digests")
    mode.add_argument("--build", action="store_true", help="inspect local TeX logs instead of PDF digests")
    args = parser.parse_args()
    compare_sources()
    examples()
    arithmetic()
    if args.build:
        check_build()
    elif not args.source:
        checksums()
