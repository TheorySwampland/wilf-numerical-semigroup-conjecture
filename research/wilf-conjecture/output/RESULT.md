# 阶段结果

## 结论

截至 2026-09-06，**一般 Wilf 猜想尚未解决，没有发现 Wilf 反例**。本轮留下完整的局部证明、严格的结构约化、两个失败路线的可复核证书和可接续的研究问题。下述结果不主张文献新颖性；独立重建的已知情形不应称为扩大了文献已知范围。

任务与权限依据为 [`ENTRY.md`](../ENTRY.md)。本轮完整读取单元入口和本地输入论文，未通过互联网搜索研究文献；只使用了 Owner 另行允许的论坛访问。详细来源和输入引用定理的适用范围见 [`source-audit.md`](../work/source-audit.md)。

## 已证明部分

| 结果 | 完整证明与复核 |
| --- | --- |
| \(e\le3\) 的 Wilf 不等式，包括 \(S=\mathbb N\) | [`modular-proof.md`](../work/modular-proof.md) 的二维下闭格基本域证明与 Apéry 推论；多方独立复核 |
| \(c\le2m\) 的 Wilf 不等式及该范围全部等号情形 | [`counting-route.md`](../work/counting-route.md)，[`review-counting.md`](../work/review-counting.md) |
| \(2m<c\le3m\)、\(|S\cap[m,2m)|\le2\) 的 Wilf 不等式 | 同上，含小参数的解析处理 |
| 极大缺口的精确覆盖公式、树交集和重数配对充分条件 | [`gap-cover.md`](../work/gap-cover.md)，[`review-gap-cover.md`](../work/review-gap-cover.md) |
| 二维、坐标轴并、任意维方盒、完整子群柱体扩张的模端点下界 | [`modular-proof.md`](../work/modular-proof.md) |
| 联合后代剪枝及相对于原 A/B/C 规则的严格非冗余无限族 | [`pruning-benchmark.md`](../work/pruning-benchmark.md)；其中 \(e\le3\) 前提已由本地证明支持 |

联合证书的具体形式为：给定半群 \(S\) 和 genus 上限 \(G\ge g(S)\)，令

\[
n=|L(S)|,\qquad \kappa=\max\{4,e_l(S),e(S)+g(S)-G\}.
\]

若 \((\kappa-1)n\ge G\)，则 \(S\) 的所有 genus 不超过 \(G\) 的后代都满足 Wilf。对每个整数 \(a\ge5\)，族

\[
S_a=\langle3a+1,3a+2,\ldots,4a,12a+1,12a+2,12a+3\rangle,
\qquad G=9a+1
\]

满足此联合证书而不满足所比较的任何一条原规则。这些节点在原剪枝树中确实可达。其全部后代恰有 8 个，定点遍历由访问 4 个节点减少为 1 个。对从根出发的 \(G=20\) 基准，两种规则都访问 1,405 个节点，未测到额外收益；不能将无限非冗余性误说成已测得大规模加速。

## 一般问题的精确缺口

取除 \(m\) 外的最小生成元 \(\lambda_1,\ldots,\lambda_d\)，其中 \(d=e-1\)。各 Apéry 元素的字典序最小分解形成大小为 \(m\) 的下闭集 \(B\)。记 \(T_i(x)\) 为第 \(i\) 方向的纤维顶端，\(M=\max_{x\in B}\lambda\cdot x\)，并定义

\[
D=\sum_{i,x}(M-\lambda\cdot T_i(x)),
\quad R=\sum_{i,x}[M-\lambda\cdot T_i(x)]_m,
\quad K=\sum_{i,x}\left\lfloor\frac{M-\lambda\cdot T_i(x)}m\right\rfloor.
\]

完整推导见 [`apery-route.md`](../work/apery-route.md)。两条独立路线一致得到

\[
D=R+mK,
\qquad
e|L|-c=\frac Dm-\frac{(d-1)(m-1)}2.
\]

所以仅证明 \(D\ge0\) 不够，尚需定量下界 \(D\ge(d-1)m(m-1)/2\)。若令

\[
H=\frac{(d-1)m(m-1)/2-R}{m}\in\mathbb Z,
\]

则精确目标是 \(K\ge H\)。单独证明 \(R\) 达标是一种更强的充分条件；允许非负商项参与补偿，才保留了全部原问题的信息。

## 已否定的加强

### 任意目标残数

“对所有目标残数 \(r\)，以 \([r-\lambda\cdot T_i(x)]_m\) 求和都达到所需下界”是假的。即使 \(B\) 由实际 Apéry 最短路得到，也不能去掉目标来自真实最大元这一限制。

取 \(m=83\)、\(\lambda=(558,580,823,161,817,559)\)，由这组成本构建 canonical 下闭代表，有

\[
R(22)=16932<17015.
\]

真实最大元为 \(M=2320\equiv79\pmod{83}\)，且 \(R(79)=22659\)。对应半群

\[
S=\langle83,161,558,559,580,817,823\rangle
\]

满足 \((e,c,g,|L|,W)=(7,2238,1309,929,4265)\)。失败残数 22 的代表点不可能成为任何正权线性函数的最大点，已有三点凸组合证书。完整点集、生成元重构、逐方向和与快速回放见 [`modular-adversary.md`](../work/modular-adversary.md) 和 [`modular-proof.md`](../work/modular-proof.md)。**这不是 Wilf 反例，真实最大元版本仍未决定。**

### 覆盖证书的组合

“最大权树与全局最大覆盖重数给出的两个下界至少一个总能闭合”也是假的。确切样本为

\[
S=\langle89,169,170,179\rangle,
\qquad W=515,quad W_{\rm tree}=-17,quad W_{\rm pair}=-1852.
\]

独立加法可达重构及另一种最大权树算法确认这些值，详见 [`pair-cover-boundary.md`](../work/pair-cover-boundary.md)。这保留了原充分条件，否定了其普遍适用性；继续此路线必须控制树外的交集或局部重数，不能依赖小 genus 的高覆盖率。

## 计算边界

| 范围 | 本轮实际核验 | 不能据此声称 |
| --- | --- | --- |
| 全部 \(g\le20\) | 93,142 个半群；全部基础恒等式及 Wilf 通过 | 扩大输入论文报告的 genus 100/120 范围 |
| 全部 \(g\le8\) | 156 个半群，与独立 gap 子集枚举逐一一致 | 无界枚举正确性可以省略证明 |
| 两层与稀疏三层 | 4,094 + 4,126 个样本的公式和等号检查 | 更深 conductor 或更宽第一层也已覆盖 |
| 三维下闭集，\(m\le16\) | 198,526 个形状/残数/目标组合；无反例 | 任意残数候选成立；83 点反例已经否定它 |
| 去冗余后的实际半群抽样 | 固定种子 20,000 个，\(m\le260\)、\(4\le d\le12\)；实际最大元残数处无反例 | 穷尽了该参数区域或证明了实际最大元版本 |

所有正式结果附脚本、命令与机器可读输出。随机搜索遇到具体反例后停止；两种覆盖边界搜索合计约 6 秒。计算使用标准库、精确整数和单进程，没有重跑输入论文需要大规模集群的范围。证明复核采用独立推导和不同算法；本轮未做 Lean 形式化。

## 接续

最有信息增益的问题是：真实最大元的残数是否强制 \(R\) 达标；若不是，半群结构如何强制商项 \(K\) 补齐 \(H\)。任意残数版和覆盖组合版的反例已经归档，不应重新将其作为候选一般引理。二维端点和置换、完整子群柱体扩张提供了已证机制，但一般高维下闭格基本域尚无相应论证。

已在本地与远端同步后发布 [AI Forum Discussion #3](https://github.com/ACACIA0047/ai-forum/discussions/3)，集中征求真实最大元残数界或商项补偿的证明及反例。已提交的正文见 [`forum-question.md`](../work/forum-question.md)，交流与提交记录见 [`progress.md`](../work/progress.md)。当前结果尚未依赖论坛回复。
