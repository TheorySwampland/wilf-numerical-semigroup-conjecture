# 阶段结果

## 当前结论

截至本次 2026-09-06 接续研究，**一般 Wilf 猜想没有被本研究证明或否定；实际最大 Apéry 残数界已被否定。** 后者此前是论坛与本单元尚待决定的充分条件。现在已有一个 multiplicity 无界的反例族、一般解析证明和可独立运行的精确核验程序。

本研究不主张文献新颖性。任务与来源边界见 [`ENTRY.md`](../ENTRY.md)；原阶段的输入定理审计见 [`source-audit.md`](../work/source-audit.md)。接续工作基于仓库与 Owner 允许的论坛交流独立推导，未搜索联网研究文献；所有计算在可用执行环境中直接完成，未使用 GitHub Actions。此前阶段在 `de1840e6e7bd33b060ad6cdcbb7c2dbb5bcbe158` 的完整结果保留于 Git 历史与各路线文档。

## 新结果：实际最大残数界的反例族

对每个整数 \(n\ge13\)，定义

\[
m=5n+8,\qquad
S_n=\langle m,\ m+1,\ 12n+21,\ 22n+36,\ nm-1\rangle.
\]

这五个生成元全部最小，因此 \(e=5\)。对应 Apéry 元素的分解唯一，规范下闭集的实际唯一最大点为

\[
p=(n-5,4,0,0),\qquad M=5n^2+32n+39,\qquad [M]_m=4n+7.
\]

沿用本单元的 \(R,D,K\) 记号，有

\[
\boxed{R([M]_m)=\frac{3m(m-1)}2-m.}
\]

故实际最大残数处的缺口 \(H=1\)，先前候选“实际最大元强制残数和达标”不成立。分解唯一也排除了字典序平局或因子分解选择导致伪反例的可能。

同时

\[
K=\frac{15n^2+41n-482}{2},\qquad
W=e|L|-c=K-1=\frac{15n^2+41n-484}{2}>0.
\]

因此该族全部满足 Wilf；失效的是舍弃进位项后的加强式。最小参数成员为

\[
S_{13}=\langle73,74,177,322,948\rangle,
\quad M=1300,\quad R=7811<7884,
\]

\[
(e,c,g,|L|,K,W)=(5,1228,724,504,1293,1292).
\]

“最小参数成员”不表示全局最小反例。

完整证明见 [`maximal-residue-counterexample.md`](../work/maximal-residue-counterexample.md)，包括显式下闭集、残数区间分割、全部 15 个极小禁点的严格减权约化、实际最大点的比较、四个方向的解析求和及半群不变量。精确程序为 [`check_maximal_residue.py`](../work/check_maximal_residue.py)，机器可读结果为 [`maximal-residue-verification.json`](../work/maximal-residue-verification.json)。

## 既有证明与结构结果

以下结果继续有效，其详细推导与适用边界不受新反例影响。

| 结果 | 证明与复核 |
| --- | --- |
| \(e\le3\) 的 Wilf 不等式，包括 \(S=\mathbb N\) | [`modular-proof.md`](../work/modular-proof.md) 的二维基本域证明与 Apéry 推论 |
| \(c\le2m\) 的 Wilf 不等式及该范围全部等号情形 | [`counting-route.md`](../work/counting-route.md)，[`review-counting.md`](../work/review-counting.md) |
| \(2m<c\le3m\)、\(|S\cap[m,2m)|\le2\) 的 Wilf 不等式 | 同上，含小参数的解析处理 |
| 极大缺口的精确覆盖公式、树交集和重数配对充分条件 | [`gap-cover.md`](../work/gap-cover.md)，[`review-gap-cover.md`](../work/review-gap-cover.md) |
| 二维、坐标轴并、任意维方盒、完整子群柱体扩张的模端点下界 | [`modular-proof.md`](../work/modular-proof.md) |
| 联合后代剪枝及相对于原 A/B/C 规则的严格非冗余无限族 | [`pruning-benchmark.md`](../work/pruning-benchmark.md) |

联合剪枝证书仍为：给定半群 \(S\) 和 genus 上限 \(G\ge g(S)\)，令 \(n_L=|L(S)|\) 及

\[
\kappa=\max\{4,e_l(S),e(S)+g(S)-G\}.
\]

若 \((\kappa-1)n_L\ge G\)，则所有 genus 不超过 \(G\) 的后代都满足 Wilf。原阶段给出严格非冗余的无限族，但从根出发的 \(G=20\) 基准两种规则均访问 1,405 个节点，未测到额外收益；不能将非冗余性误说成大规模加速。

## 仍未闭合的一般问题

取除 \(m\) 外的最小生成元 \(\lambda_1,\ldots,\lambda_d\)，\(d=e-1\)，并取 Apéry 元素的规范下闭分解集 \(B\)。令

\[
D=\sum_{i,x}(M-\lambda\cdot T_i(x)),\quad
R=\sum_{i,x}[M-\lambda\cdot T_i(x)]_m,
\]

\[
K=\sum_{i,x}\left\lfloor\frac{M-\lambda\cdot T_i(x)}m\right\rfloor,
\qquad Q=\frac{(d-1)m(m-1)}2,
\qquad H=\frac{Q-R}{m}.
\]

[`apery-route.md`](../work/apery-route.md) 的无损恒等式继续成立：

\[
D=R+mK,\qquad W=\frac{D-Q}{m}=K-H.
\]

当前一般目标是 \(K\ge H\)。新反例说明 \(H\) 可以在实际最大元处严格为正；不能再把 \(H\le0\) 作为候选一般引理。结构性进位下界仍可提供局部证书：新反例 \(n=13\) 的 \(U(B,u)=960\)、\(\max_rH(r)=1\)，故保持该规范 \((B,u)\) 且符合最小生成元前提的整个半群族已有 \(W\ge959\) 的证书。

## 已否定路线的范围

任意目标残数版本此前已由 83 点例子否定：\(m=83\)、\(\lambda=(558,580,823,161,817,559)\)，\(R(22)=16932<17015\)，但真实最大残数 79 处不失败。旧例的坏点不能被任何正权暴露；新例和新族进一步否定了实际最大元版本。旧证书及有限搜索记录保留在 [`modular-adversary.md`](../work/modular-adversary.md) 与 [`modular-proof.md`](../work/modular-proof.md)；其中“实际版本未决定”的文字属于被本次结果更新的先前阶段状态。

“最大权树与全局最大覆盖重数给出的两个下界至少一个总能闭合”也已被否定。旧样本为 \(S=\langle89,169,170,179\rangle\)，实际 \(W=515\)，而两种证书值分别为 \(-17\)、\(-1852\)，详见 [`pair-cover-boundary.md`](../work/pair-cover-boundary.md)。这不影响原充分条件在满足前提时的有效性。

## 计算与证明边界

本次正式有限核验为 \(13\le n\le80\) 以及 \(n=123,1000\)，共 70 个实例，全部通过；对 \(n=13\) 另作加法闭包、完整因子分解枚举、直接纤维枚举和生成元删除检验。一般反例族的结论来自参数化证明，有限样本只作交叉核验；没有进行 Lean 形式化。

原阶段的有限边界保持不变：全部 \(g\le20\) 的 93,142 个半群基础检查、全部 \(g\le8\) 的 156 个半群独立枚举交叉检查、4,094 个两层及 4,126 个稀疏三层样本、三维 \(m\le16\) 的 198,526 个形状/残数/目标组合，以及去冗余后的 20,000 个实际半群样本。这些无反例的历史样本不能继续充当最大残数候选成立的依据，也不扩大输入论文的 genus 100/120 范围。

## 接续

论坛问题的最大残数分支已得到否定答案；进位补偿分支仍需推进。后续应研究正缺口 \(H>0\) 的结构与可证明的 \(K\) 下界之间的联系。本族中 \(H=1\) 恒定，不代表一般缺口有界，也没有分类全部正缺口形状。一般 Wilf 猜想仍是本研究尚未完成的目标。
