# Single-point transversal component

The single-point replacement rule already present in `modular_adversary.py` was applied to the rounded sorting and carry-payment questions. This run kept each source's multiplicity and residue vector fixed, enumerated every legal neighbor, and deduplicated complete point sets. It did not vary generator costs or attempt to classify cost realizability.

All eleven source components were exhausted in 0.750341 CPU seconds, including source validation and the saved certificate checks. Their union contained 2,473 distinct labeled point sets and 17,592 directed edges. No shape satisfied either

\[
R_{\mathrm{sort}}+m(C+1)\le Q,
\qquad\text{or}\qquad C<H(r)\text{ for some }r.
\]

The finite coverage is limited to these components. In particular, the run does not establish that every cyclic downset transversal can be reached from one of these sources, or from any canonical Apéry shape.

## Replacement condition

Let \(B\subset\mathbb N^d\) be a downward-closed transversal for \(\phi(x)=u\cdot x\bmod m\), containing all unit vectors. A replacement

\[
B'=(B\setminus\{p\})\cup\{q\}
\]

is accepted precisely when the following checks pass:

* \(p\in B\) is coordinatewise maximal and \(|p|\ge2\).
* \(q\notin B\), and every immediate predecessor \(q-e_i\), for \(q_i>0\), belongs to \(B\setminus\{p\}\).
* \(\phi(q)=\phi(p)\).

Removing a maximal point preserves downward closure. The predecessor condition preserves it upon adding \(q\). Equal residues preserve bijectivity, and refusing to remove unit vectors preserves every active axis. The script additionally checks these properties directly on every newly reached point set.

The neighbor list is exhaustive: each admissible \(q\) lies in the one-step outer boundary \(\bigcup_i(B+e_i)\setminus B\), and its possible removed point is uniquely determined by its residue. The script enumerates this entire boundary, checks all immediate predecessors, and tests that unique representative. Every accepted edge has an accepted reverse edge. Exhaustion of the queue therefore gives the complete connected component under this rule. A fixed \((m,u)\) admits only finitely many such downsets, since injectivity bounds each coordinate by \(m-1\).

## Source and coverage

Sources were read from the frozen `modular-adversary.json`, `maximal-residue-search.json`, `sorting-adversary.json`, and `rounded-adversary.json`. Each retained source has \(m\le120\), \(3\le d\le8\), actual congruent costs, primitive generators, all active units, and an exact match to canonical shortest-path representatives. Three duplicate sources, one dimension-ineligible source, and one source with an inactive axis were discarded.

| Source index | \(m\) | \(d\) | Initial legal edge | Component point set | Directed edge | Largest recorded path depth |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 83 | 6 | 2 | 45 | 170 | 11 |
| 1 | 20 | 6 | 10 | 1,096 | 8,744 | 15 |
| 2 | 80 | 3 | 0 | 1 | 0 | 0 |
| 3 | 80 | 5 | 8 | 400 | 2,218 | 15 |
| 4 | 88 | 5 | 0 | 1 | 0 | 0 |
| 5 | 14 | 6 | 7 | 315 | 2,300 | 11 |
| 6 | 28 | 7 | 0 | 1 | 0 | 0 |
| 7 | 9 | 3 | 2 | 3 | 4 | 1 |
| 8 | 19 | 5 | 15 | 597 | 4,128 | 10 |
| 9 | 13 | 3 | 3 | 7 | 14 | 3 |
| 10 | 13 | 3 | 3 | 7 | 14 | 3 |

The JSON gives exact source file paths and record locations. Different residue vectors or coordinate orders are treated as different labeled problems. Recorded path depth comes from the priority traversal and is not claimed to be shortest-path distance.

The three isolated sources admit no legal single-point replacement. The original 83-point residue counterexample reaches only 45 shapes. The 19-point raw sorting counterexample reaches 597 shapes, but its component contains no integer-rounded failure. Thus the run terminated because every listed component was exhausted; no expansion of the source list or computational budget was needed.

## Saved certificate

The saved changed shape minimizes the traversal score \((\mu/m,(C-\max H)/m)\) among the newly reached shapes, where

\[
\mu=C-\left\lfloor\frac{Q-R_{\mathrm{sort}}}{m}\right\rfloor.
\]

It comes from source 8, with \(m=19\) and \(u=(1,3,12,14,15)\), by the single replacement

\[
p=e_3+e_4,\qquad q=3e_5,
\qquad \phi(p)=26\equiv45=\phi(q)\pmod{19}.
\]

Its maximum degree is three and

\[
C=10,\quad R_{\mathrm{sort}}=595,\quad Q=684,
\quad \mu=6,\quad \min_r(C-H(r))=12.
\]

The original source itself has smaller rounded margin; this saved change is not an improvement on it. It provides a concrete audit of the replacement implementation. The full source and final point sets, replacement path, boundary multiplicities, heights, and every residue target are in the JSON. The checker validates all path point sets and replacement conditions, independently scans all upper points to verify heights, and directly sums the residue objective at every target. General cost realizability of changed shapes was not tested.

## Reproduction

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache uv run --offline --no-project python research/wilf-conjecture/work/transversal-flip.py --seconds 20 --output research/wilf-conjecture/work/transversal-flip.json
```

Only the standard library and frozen `modular_adversary.py` are needed. The recorded run was a single process; the initial script and JSON were copied unchanged from temporary paths after component exhaustion made the coverage result worth retaining. No old file was modified.
