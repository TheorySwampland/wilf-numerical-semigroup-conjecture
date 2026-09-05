# Largest-generator local search

This bounded run found no true primitive numerical semigroup with \(H_a>0\) when \(a\) is its largest minimal generator. It completed 30,526 canonical evaluations in 26.002947 CPU seconds, including independent verification of the saved result. Evaluations include repeated semigroups and different coordinate orders; they are not a count of distinct semigroups. The result does not prove either the ascending-order candidate or its stronger arbitrary-order version.

The definition of \(H_a\) and the identity used for the search are those in [generator-modulus.md](generator-modulus.md):

\[
H_a=\frac{Q_a-R_a}{a}=g-U,
\qquad
U=\sum_{p\in B_a}\sum_i p_i\,
\mathbf1_{\{(M_a-\lambda\cdot p)\bmod a\ge a-\lambda_i\}}.
\]

## Search scope

The seed was `202609061010`. A local walk fixes \(a\), mutates the other generators \(1<\lambda_i<a\), and uses \(H_a\) directly as its annealing objective. Exact bounded additive closure removes redundant generators; any proposal that makes \(a\) redundant is rejected. The remaining generators are required to have gcd one, so this run deliberately covers a different class from the earlier common-factor gluing grids. Between three and twelve nonmaximal generators are retained.

Restarts occur every 128 canonical evaluations. Their largest generators cycle through

\[
47,\ 83,\ 127,\ 191,\ 283,\ 431,\ 641,\ 947.
\]

These are the only tested largest-generator values. A restart samples its initial smaller generators from \((a/2,a)\). Local actions make small or medium integer changes, replace a generator, add or remove one, swap coordinate priorities, sort ascending, or reverse the current order. The largest generator remains fixed until the next restart. Shapes below degree three would be excluded from continued walking; none occurred in this run. No semigroup-tree enumeration or gluing parameter grid was performed.

The walk accepts improvements in \(H_a\), together with temperature-controlled downward moves. Among equal best values of \(H_a\), the saved record favors larger \(W\), then larger maximum degree. This tie-break does not change the failure target. The search would have stopped immediately at \(H_a>0\).

## Result and stopping state

| Quantity | Value |
| --- | ---: |
| Proposal | 32,556 |
| Canonical evaluation | 30,526 |
| Invalid proposal | 2,030 |
| Accepted local move | 7,526 |
| Search CPU second | 26.002332 |
| CPU second including verification | 26.002947 |
| Total CPU limit | 30 |
| Positive \(H_a\) | None |

The process stopped at the 26-second search limit. The JSON records the complete random-generator state, restart index, current generator order and measurement, last proposal, counts by action/dimension/modulus, and the improvement trace. The three-file artifact is frozen after this one process; no additional search was run.

The saved boundary case is

\[
S=\langle40,45,46,47\rangle,\qquad a=47,
\]

\[
M_a=336,\quad c=290,\quad g=167,\quad
|L|=123,\quad e=4,\quad W=202.
\]

Both ascending order \((40,45,46)\) and descending order \((46,45,40)\), which was the search order, give

\[
U=g=167,\qquad
R_a=Q_a=2162,\qquad
H_a=0,\qquad K_a=W=202.
\]

The maximum canonical total degree is eight. This is a finite equality example with positive Wilf slack, not a counterexample or a new general class.

## Independent verification

The search uses exact residue shortest paths to choose lexicographically minimal exponent representatives. The saved certificate is checked by a different computation:

* Integer membership through \(a\) checks every positive split of every listed generator, proving that the original generator set is minimal and that \(a\) is its largest member.
* Integer membership through \(M_a+a=383\) reconstructs the actual gaps and \(\operatorname{Ap}(S,a)\). The final consecutive interval contains at least \(a\) members, which certifies that no later gap is omitted.
* A dynamic program ordered by integer Apéry value reconstructs the lexicographically least decomposition at every value. It agrees exactly with the search point set and separately handles ascending and descending coordinate orders.
* Pointwise checks establish downward closure, all active unit vectors, and residue bijectivity. A direct coordinate-fiber scan independently reproduces \(R_a\). Exact checks also verify \(H_a=g-U\), \(D_a=R_a+aK_a\), the fiber identity for \(D_a\), and \(W=K_a-H_a\).

All checks passed. The JSON includes the full Apéry list by residue, point set, boundary multiplicities, actual values, residue deficits, and order-specific measurements. No conclusion is made about untested coordinate orders or untested semigroups.

## Reproduction

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache uv run --offline --no-project python research/wilf-conjecture/work/max-modulus-adversary.py --seed 202609061010 --search-seconds 26 --total-seconds 30 --restart-interval 128
```

The output defaults to `max-modulus-adversary.json`. The script uses only the standard library and the frozen `modular_adversary.py` helper. Their SHA-256 values are saved in the JSON. Process-time stopping can change evaluation counts on another machine; the saved exact certificate is independent of that convention. No old file, Git state, or dependency was changed, and no literature lookup was performed.
