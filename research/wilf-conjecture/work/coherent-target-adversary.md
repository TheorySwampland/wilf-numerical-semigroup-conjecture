# Compatible section all-target audit

This bounded audit found no failure of the stronger candidate

\[
\min_{0\le r<a}U_a^B(r)\ge g(S)
\]

among 788 distinct compatible lower sections for 35 numerical semigroups, with \(a\) always the largest minimal generator. This is a finite computational result, not a proof of the candidate. The exact search and saved verification are [coherent-target-adversary.py](coherent-target-adversary.py) and [coherent-target-adversary.json](coherent-target-adversary.json).

## Definition

Write the actual minimal generating set as \(S=\langle\lambda_1,\ldots,\lambda_d,a\rangle\), with \(0<\lambda_i<a\), and let \(A=\operatorname{Ap}(S;a)\). A compatible section \(B\subset\mathbb N^d\) is lower and maps bijectively to the same true Apéry set under the actual integer weight \(w(x)=\lambda\cdot x\). Every coordinate unit is present. Define

\[
\begin{aligned}
f_r(x)&=[r-w(x)]_a,\\
b_B(x)&=\sum_{i:x+e_i\notin B}(x_i+1),\\
U_a^B(r)&=\sum_{x\in B}\sum_i x_i\mathbf1_{\{f_r(x)\ge a-\lambda_i\}},\\
R_a^B(r)&=\sum_{x\in B}b_B(x)f_r(x),\qquad
Q=\frac{(d-1)a(a-1)}2.
\end{aligned}
\]

The identities used by the search are

\[
R_a^B(r)-Q=a\bigl(U_a^B(r)-g(S)\bigr),
\qquad
U_a^B(r+1)-U_a^B(r)=d-b_{r+1},
\]

where \(b_s\) is the boundary value of the unique representative of residue \(s\), and the recurrence includes cyclic wraparound. The program also checks \(\sum_s b_s=da\) and \(\sum_rU_a^B(r)=\sum_{w\in A}w\). The actual target remains \(r_*=[\max A]_a\); the new search objective minimizes over every residue.

## Result

The first stage inspected four sections from [factorization-order-verification.json](factorization-order-verification.json) and all 169 sections already saved for \(q=3,4,5\) in [coherent-family-verification.json](coherent-family-verification.json). It did not repeat their original enumeration. For

\[
S_q=\langle4q,5q,6q,7q,7q+1\rangle,
\]

the new all-target result on those complete saved lists is:

| \(q\) | Saved lower sections | \(g\) | \(\min_{B,r}(U_a^B(r)-g)\) | Sections attaining that minimum |
| --- | ---: | ---: | ---: | ---: |
| 3 | 50 | 30 | 0 | 2 |
| 4 | 57 | 54 | 0 | 3 |
| 5 | 62 | 85 | 1 | 9 |

For \(q=3\), the first minimizing target of both equality sections is \(r=10\), while \(r_*=9\). For \(q=4\), it is \(r=13\) for all three equality sections, while \(r_*=12\). Thus the earlier strict lower bound at the actual target does not extend to a strict bound at every target, even in these two fixed cases. The non-strict candidate survives.

Across the full run, deduplication was by the pair consisting of the minimal generating set and the point set. The 788 evaluated sections first arose as follows:

| First origin | Distinct sections |
| --- | ---: |
| Saved compatible section | 173 |
| Ascending or reversed coordinate lexicographic order | 53 |
| Positive auxiliary weight followed by ascending lexicographic order | 195 |
| Exact integer-weight corner replacement | 367 |

The source list comprises the six semigroups in the first stage, seven fixed semigroups and one saved best case from [generator-modulus-verification.json](generator-modulus-verification.json), the saved best case from [max-modulus-adversary.json](max-modulus-adversary.json), and these twenty structured inputs:

* \(S_q\) for \(q=2,6,8,12,16\).
* \(\langle2p,3p,4p+1\rangle\) for \(p=2,3,5,8,12\).
* \(\langle m,2m-r,2m-r+1,2m+1\rangle\), where \(m=r^2+r-1\), for \(r=3,4,5,6,8\).
* \(\langle m,m+1,m+2,2m-1\rangle\) for \(m=5,8,12,17,25\).

For each source, the program attempted two coordinate orders and 24 positive auxiliary weights: the all-ones vector and 23 vectors sampled uniformly coordinatewise from \(\{1,\ldots,32\}\), using seed `2026090612`. Orders yielding the same point set do not add to the distinct-section count. These are fixed source inputs and section changes; no generator annealing was run.

## Validity of the section construction

For a positive auxiliary integer vector \(v\), minimizing \((v\cdot x,x)\) in ascending lexicographic order is a genuine monomial order. The dynamic program processes the true Apéry values in increasing actual weight and chooses among selected predecessors plus one coordinate unit. If a selected representative had a coordinate subvector with a preferred factorization, replacing that subvector would produce a preferred factorization of the original value. Therefore the selected section is lower. The auxiliary vector breaks ties between factorizations of the same actual value; it does not change the semigroup or its Apéry set.

For a corner replacement, remove a coordinate-maximal point \(p\) and add a point \(q\) whose immediate predecessors all lie in \(B\setminus\{p\}\). The program requires the exact equality

\[
\lambda\cdot p=\lambda\cdot q.
\]

Downward closure is preserved, and the bijection to the same integer Apéry set is preserved. Every accepted replacement is checked again by the full section validator. Such a replacement need not preserve realization by a monomial order; the record makes no such claim.

Primitiveness of every source is checked by integer membership excluding each putative generator. The true Apéry set is independently constructed during search by shortest actual integer weights on the residue graph. Every evaluated point set is checked for nonnegative integer coordinates, exact size, every coordinate unit, downward closure and exact equality of its integer weights with that Apéry set. Replacements preserving only residues are never accepted.

## Coverage limit

The exact-weight replacement graph need not be connected, even among sections induced by monomial orders. For

\[
S=\langle4,6,9\rangle,\qquad
A=\{0,4,6,8,10,12,14,16,20\},
\]

both

\[
B=(\{0,\ldots,5\}\times\{0\})\cup(\{0,1,2\}\times\{1\}),
\qquad
C=\{0,1,2\}^2
\]

are isolated under these single-point replacements. In \(B\), the maximal point \((2,1)\) has unique weight \(14\); the only alternative to maximal \((5,0)\) is \((2,2)\), which cannot be added because \((1,2)\) is absent. In \(C\), replacing its sole maximum \((2,2)\) by \((5,0)\) fails because \((4,0)\) is absent. Both sections are coherent: positive auxiliary weights with respectively \(3v_1<2v_2\) and \(3v_1>2v_2\) select them. Exhausting the components reached from sampled orders therefore does not guarantee exhausting all compatible sections.

The run stopped because its prescribed finite work was finished, not because the CPU limit was reached. The ordinary semigroup \(\langle9,10,\ldots,17\rangle\) reached its cap of 160 new replacement sections: 19 parent sections had been entered, 163 remained queued, and the final parent's neighbor loop was interrupted. The JSON saves that parent and the final processed replacement. For the three sources with \(a=948,823,307\), corner exploration was skipped by the modulus cap \(a\le250\); their sampled monomial sections were still checked. The other 31 sources exhausted the components reached from their seeds. The cap and modulus exclusions are explicit limits, and the ordinary quadratic example is not a new mathematical obstruction.

In particular, only 25 of the 28 previously classified lower sections at \(q=2\) were reached here. No completeness claim is made for that case or for the larger sampled \(q\). For \(q=3,4,5\), completeness refers specifically to the imported lists and their earlier enumeration certificate. The current run adds all-target checks to every point set in those lists.

## Saved verification and replay

The single formal run took `0.498013` CPU seconds through search and `0.502845` CPU seconds including saved-certificate verification and the final write. The total through final writing is the measurement printed to stdout; the JSON records `0.501432` seconds immediately before that write. The independently timed verifier took `0.000117` CPU seconds. The search cutoff was 20 CPU seconds and the process hard limit was 25 CPU seconds. There was no follow-up mathematical search or computation run.

The minimum-margin certificate selected for independent verification is the already known section of \(S=\langle5,6,8,9\rangle\), chosen by the fixed tie rule. Its full target sequence is

\[
(U(0),\ldots,U(8))=(13,11,9,7,5,8,10,8,10),
\]

with \(g=5\), \(r_*=7\), and \(U(r_*)=8\). The verifier first reread the actual saved JSON, then reconstructed membership through \(25\), all primitive positive splits, the Apéry set, conductor \(8\), and the five gaps. It directly recomputed \(U\) and \(R\) for every target and checked \(R-Q=a(U-g)\). This verifies the saved certificate by an algorithm separate from the recurrence used in search; it does not independently rerun all 788 section evaluations.

The JSON records every distinct section's generating-set index, point-set digest, first origin, minimum margin, minimizing target, and actual-target value. An origin identifies either the exact imported list entry, the coordinate order, the full auxiliary vector, or a parent point-set digest plus the removed and added points of equal actual weight. These data reconstruct every section recursively without trusting a residue-only witness. It also saves the random state, work cursor, reached-component frontier, source list, input hashes, and the full independently checked certificate.

The script is self-contained and imports no research helper. Its `helper_sha256` mapping is therefore empty by design. The recorded execution-source SHA-256 is `33e5aaa6254df236fe624703d9a9ac713e8bae9f57ffd5e2322397e527b5dfa5`; all four input JSON hashes are recorded in the result. The certificate digest is `02337d3194fea58f23ad4c80c0edc7c584a21efd02004160b2d834f117f09354`, computed as SHA-256 of the UTF-8 encoding of `json.dumps(certificate, sort_keys=True, separators=(",", ":"))`, with default `ensure_ascii=True` and no final newline.

The entry point rejects `-O` and `-OO`, because assertions are part of the verifier. The recorded command was:

```sh
UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache PYTHONDONTWRITEBYTECODE=1 uv run --offline --no-project python research/wilf-conjecture/work/coherent-target-adversary.py
```

A separate read-only static audit found no defect affecting this run in the section construction, arithmetic, counts, stopping scope, or reconstruction log. That audit performed no execution or enumeration.
