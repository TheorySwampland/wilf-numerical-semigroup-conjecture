# Rounded sorting search

The bounded search found no canonical Apéry shape of maximum total degree at least three satisfying

\[
R_{\mathrm{sort}}+m(C+1)\le Q,
\qquad
Q=\frac{(d-1)m(m-1)}2.
\]

Equivalently, the target was a negative integer margin

\[
\mu=C-\left\lfloor\frac{Q-R_{\mathrm{sort}}}{m}\right\rfloor.
\]

This is a finite heuristic search result, not evidence of a universal theorem. The reported evaluation counts include repeated states and shapes. The best saved shape is only the best under the stated search score; it is not a classification result or a new structural example.

## Method

Each candidate starts from actual positive integer generators \(m,\lambda_1,\ldots,\lambda_d\), with \(\lambda_i>m\). Exact shortest paths modulo \(m\), using lexicographic exponent tie-breaking, give the canonical representatives. Every evaluated shape is checked for downward closure, residue bijectivity, and the presence of every active unit vector. Degree below three is excluded from the search objective. The annealing score is \(\mu/m\), with raw sorting margin divided by \(m\) breaking ties in the saved best state.

* The dense phase restarts in dimensions three through nine, with initial \(m\) between 65% and 95% of \(\binom{d+3}{3}\), capped at 300. Costs are \(100m^2+m q_i+u_i\), with \(0\le q_i\le8\). Distinct residues and the narrow cost interval imply that all retained generators are primitive. Local moves modify residues, small quotient offsets, coordinate order, or multiplicity.
* The chamber phase uses \(\lambda_i=mq_i+u_i\), with \(1\le q_i\le12\), and removes redundant generators using exact bounded additive closure. Initial residue bases include \((19;1,3,12,14,15)\), \((13;1,3,9)\), and \((21;1,4,14,16)\), interspersed with random bases. Moves change integer quotient costs and coordinate priorities, and also allow residue or multiplicity changes.

No template enumeration, dependency installation, online lookup, or further expansion was performed. The run stopped after two phases of 24 process seconds each; it would instead have stopped immediately upon its first rounded failure.

## Result

| Phase | Canonical evaluation | Degree at least three | Search CPU second | Rounded failure |
| --- | ---: | ---: | ---: | --- |
| Dense | 65,623 | 65,621 | 24.000315 | None |
| Chamber | 260,143 | 258,971 | 24.000013 | None |

The total process time, including exact checks of both saved certificates, was 48.001048 seconds. There were 324,592 eligible evaluations. Both phases selected a shape with degree histogram \((1,3,5,4)\) and

\[
m=13,\quad d=3,\quad C=6,\quad
R_{\mathrm{sort}}=121,\quad Q=156,
\]

\[
R_{\mathrm{sort}}+mC-Q=43,\qquad \mu=4.
\]

For each saved certificate, direct checking at all 13 target residues gives \(\max_r H(r)=0\), hence \(\min_r(C-H(r))=6\). The JSON retains full representatives, pointwise boundary multiplicity and height, all residue targets, actual semigroup invariants, and the search trace.

## Verification and reproduction

For each saved shape, the checker independently verifies primitive generators, all Bellman inequalities and lexicographic equality cases, the height of each point by scanning all upper points, every boundary multiplicity, the sorting objective, and the residue objective at every target. A separate fiber scan checks the actual target residue. All of these checks passed during the run.

The script imports the frozen local helpers `modular_adversary.py` and `sorting-adversary.py`. Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache uv run --offline --no-project python research/wilf-conjecture/work/rounded-adversary.py --seed 2026090607 --phase-seconds 24 --total-seconds 52
```

The default output is `rounded-adversary.json`. Since stopping uses process time, evaluation counts can vary by machine. The complete exact certificates in the saved JSON are independent of that stopping convention.
