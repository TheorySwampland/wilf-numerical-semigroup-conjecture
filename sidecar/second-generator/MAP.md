# 结论对照 · Result map

All references below are to the parallel Chinese and English papers. $S$ is a numerical semigroup, $m$ its least positive element, $c$ its conductor, $L=S\cap[0,c)$, $e$ the **full** number of minimal generators, $d=e-1$, $W=e|L|-c$ and $M=c+m-1$. For $S=\mathbb{N}$ one has $W=c=0$ and no second generator is needed. Otherwise write $m<p=p_1<\cdots<p_d$.

若 $S=\mathbb{N}$，单独处理零端点。其余情形中，$p$ 是包含重数在内的最小生成元表的第二项。删图中的顶点不会改变半群、重数、导子或嵌入维数。

| 结论 · Claim | 证明位置 · Proof | 边界 · Scope |
| --- | --- | --- |
| 1.1 · $3p\ge c\Rightarrow W\ge0$ | [第 2 节](tex/en/section.tex), [第 3.1 节](tex/en/deep.tex), [第 3.2 节](tex/en/deletion.tex), [第 4 节](tex/en/shift.tex) | No bound on depth, multiplicity or embedding dimension. 等号指 $3p=c$，不推出 $W=0$。 |
| 1.2 · $3m<c\le4m$ | [删点引理 3.3](tex/zh/deletion.tex), [式 (4.1)–(4.7)](tex/zh/shift.tex) | Any **one** section with $4p_i\ge M$ for every survivor suffices. A loop counts once. 空集可用，不能将局部条件外推至更深层。 |
| 1.3 · $4\le e<m$, $W\le0$ | [第 6 节](tex/en/conductor.tex) · [导子](tex/zh/conductor.tex) | $\mu=\lvert L\rvert/m+(m-1)/(2m)<1000$, $M<1000em$. 比较量 $M/[m(e-1)]<4000/3$ 是无量纲比值。 |
| 1.3 · same hypotheses, $18\le e\le20$ | [第 5 节](tex/en/multiplicity.tex) · [重数](tex/zh/multiplicity.tex) | $m>\binom{(3e+7)/4}{3}>9e^3/128$. |
| 1.3 · same hypotheses, $e\ge21$ | Lemma 5.1, (5.4)–(5.7) | $m>36e^3/343-e/7>e^3/10$. 本文在 $e<m$ 下还处理了 $W=0$。 |
| 第 7 节 · endpoint and deletion examples | [中文](tex/zh/scope.tex) · [English](tex/en/scope.tex) · [exact checks](check.py) | Illustrations of stated hypotheses. 算例不证明阈值最优。 |

## 核对重点 · Points to check

* **Two counts.** Equations (2.4) and (4.2) use different subtractions with the same total. Only the graph inequalities from the first count are carried into the second. 两次计数没有共享已用的正差。
* **Small dimensions.** Lemma 3.1 treats $d=1,2,3,4,5$ explicitly. Lemma 3.2 handles the possible extra unit for a square separately. In Lemma 3.3 deletion under $W<0$ requires $d\ge6$ if any coordinate is removed. 第四层的 $d=6,7$ 单独核算，原半群的全部最小生成元始终计入 $e$。
* **Endpoint.** Equation (4.5) is an injection into unordered pairs of indices. Equation (4.6) handles a wrap. Equation (4.7) leaves at most one exceptional start at $j=0$ when $4p_a=M$. 第四层的补偿只动用尚未分配的贡献。
* **Quantitative bounds.** The truncated-line sum in Lemma 5.1 retains its first-point contribution. Equation (5.4) counts the whole grid once. Lemma 6.1 proves the special case of the large-generator estimate actually used. Lemmas 6.2 and 6.3 count translates at a variable threshold before the final unit-step count. 两个量化结论均不以全局有限性为前提。

## 证据等级 · Evidence

Theorems 1.1–1.3 have written proofs in both languages. No Lean formalization of these statements is supplied or asserted. There is no claim of Lean compilation or Comparator acceptance for them. The [external declarations](PRIOR.md#formalization) concern other scopes. A registry entry, a successful build and acceptance against an exact statement are distinct kinds of evidence.

定理 1.1 至 1.3 的证据是两版正文中的数学证明。`check.py` 的有限算例、分数运算、排版检查和 PDF 摘要均不能提升这一证据等级。所引公开形式化有各自的假设与版本，未作为本文的编译或验收记录。
