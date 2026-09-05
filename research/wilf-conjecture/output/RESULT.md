# 阶段结果

## 结论

截至 2026-09-06，**一般 Wilf 猜想尚未解决，没有发现 Wilf 反例**。本轮留下完整的局部证明、固定 multiplicity 的有限约化、失效充分条件的无限反例族及整数层数补偿公式。下述结果不主张文献新颖性；独立重建的已知情形不应称为扩大了文献已知范围。

任务与权限依据为 [`ENTRY.md`](../ENTRY.md)。本轮完整读取单元入口和本地输入论文，未通过互联网搜索研究文献；研究交流限于 Owner 另行允许的论坛访问，另按入口允许下载工具依赖。详细来源和输入引用定理的适用范围见 [`source-audit.md`](../work/source-audit.md)。

## 已证明部分

| 结果 | 完整证明与复核 |
| --- | --- |
| \(e\le3\) 的 Wilf 不等式，包括 \(S=\mathbb N\) | [`modular-proof.md`](../work/modular-proof.md) 的二维下闭格基本域证明与 Apéry 推论；多方独立复核 |
| \(c\le2m\) 的 Wilf 不等式及该范围全部等号情形 | [`counting-route.md`](../work/counting-route.md)，[`review-counting.md`](../work/review-counting.md) |
| \(2m<c\le3m\)、\(|S\cap[m,2m)|\le2\) 的 Wilf 不等式 | 同上，含小参数的解析处理 |
| 极大缺口的精确覆盖公式、树交集和重数配对充分条件 | [`gap-cover.md`](../work/gap-cover.md)，[`review-gap-cover.md`](../work/review-gap-cover.md) |
| 二维、坐标轴并、任意维方盒、完整子群柱体扩张的模端点下界 | [`modular-proof.md`](../work/modular-proof.md) |
| 联合后代剪枝及相对于原 A/B/C 规则的严格非冗余无限族 | [`pruning-benchmark.md`](../work/pruning-benchmark.md)；其中 \(e\le3\) 前提已由本地证明支持 |
| 非单纯形下闭集的定量亏损界，以及固定 \(m\) 的有限 conductor 窗口 | [`deformation-route.md`](../work/deformation-route.md)，[`review-deformation.md`](../work/review-deformation.md)；锐化及独立审核见 [`deformation-sharpness.md`](../work/deformation-sharpness.md)、[`review-deformation-sharpness.md`](../work/review-deformation-sharpness.md) |
| 几何层数与保留模回绕的递推下界，剩余误差的 pseudo-Frobenius 精确公式 | [`carry-bound.md`](../work/carry-bound.md)，含整个十四点型无限族的解析补偿 |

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

## 固定 multiplicity 的有限约化

令 \(h=\max_{x\in B}|x|_1\)、\(\Lambda=\max_i\lambda_i\)。已证明所有全轴非单纯形下闭集都满足锐界

\[
D\ge\frac\Lambda2\ge\frac{M}{2h},
\qquad h\le m-e+1.
\]

完整单纯形在维数、次数均至少 2 时不能成为同阶有限阿贝尔群的完整代表系。因此对 \(3\le e<m\) 的真实 Apéry 集，上述界均适用。令 \(Q=(e-2)m(m-1)/2\)，由反例必有整数余量 \(W\le-1\)，得到

\[
\boxed{c\le2(Q-m)(m-e+1)-m+1.}
\]

端点 \(e=2\) 与 \(e=m\) 已分别覆盖。固定 \(m\) 后只剩有限个 \(e\)、conductor 和 Kunz 整数向量；本轮未枚举这些窗口，且窗口随 \(m\) 增长，故它不是跨全部半群的有限验证。锐常数 \(1/2\) 不能统一增大：真实族 \(\langle4,4k+1,8k+3\rangle\) 的 \(D/\Lambda\to1/2\)。完整推导及边界见 [`deformation-sharpness.md`](../work/deformation-sharpness.md)。

## 已否定的加强

### 实际最大元残数

真实最大性不能保证纯残数下界。最小的本轮已存证书为

\[
S=\langle14,22,23,57,61,62,63\rangle,
\qquad (m,e,c,g,|L|,W)=(14,7,56,43,13,35).
\]

其标准下闭集是二维总度至多 3 的十点单纯形加四个独立单位向量。唯一实际最大权为 \(M=69\)，全部最短路外边界条件严格成立，但

\[
R=441<455=Q,\qquad H=1,\qquad K=36.
\]

对每个 \(t\ge4\)，族 \(m=3t+2\)、\(S_t=\langle m,5t+2,5t+3\rangle\cup[4m,\infty)\) 都有实际 \(R-Q=-m\)、\(H=1\)、\(W=27t-73>0\)。又以十四点半群为基，任取 \(q\ge2\)，令

\[
S_q'=qS+(70q+1)\mathbb N.
\]

它具有 \(m'=14q\)、\(e'=8\)、\(H'=q\) 和 \(W'=210q^2-162q>0\)。所以即使固定 \(e=8\)、令 \(e/m\to0\)，残数亏空仍可无界增长。这个族的乘积 Apéry 分解由新增生成元大于基半群最大 Apéry 值保证；不能对任意较小粘合参数不加说明地使用同一 canonical 乘积。

完整构造、独立有限加法闭包重算和审查见 [`maximal-residue-search.md`](../work/maximal-residue-search.md)、[`exposed-target.md`](../work/exposed-target.md)、[`review-maximal-residue.md`](../work/review-maximal-residue.md)。这些全部是充分条件的反例，**没有违反 Wilf**。

### 并发研究的五生成元族

同步前，远端并发提交 `fddcbab90a639ad9a1894be9708240bf87497974` 独立加入了另一种形状。对每个整数 \(n\ge13\)，令

\[
m=5n+8,\qquad
A_n=\langle m,m+1,12n+21,22n+36,nm-1\rangle.
\]

它具有 \(e=5\)、唯一的 Apéry 分解以及唯一实际最大点 \((n-5,4,0,0)\)，并满足

\[
M=5n^2+32n+39,\qquad
R=\frac{3m(m-1)}2-m,\qquad H=1,
\]

\[
K=\frac{15n^2+41n-482}{2},\qquad
W=\frac{15n^2+41n-484}{2}>0.
\]

首个参数成员为 \(A_{13}=\langle73,74,177,322,948\rangle\)，有 \(R=7811<7884\)、\((c,g,|L|,K,W)=(1228,724,504,1293,1292)\)。原证明给出全部 15 个极小禁点的严格减权证书、残数区间划分与解析求和；这三个原始文件保持不变：[`maximal-residue-counterexample.md`](../work/maximal-residue-counterexample.md)、[`check_maximal_residue.py`](../work/check_maximal_residue.py)、[`maximal-residue-verification.json`](../work/maximal-residue-verification.json)。原提交已验证 \(13\le n\le80\) 及 \(n=123,1000\)，共 70 例；这些是并发提交的记录，不能误报为本分支重新运行了同一批。

与本地 gluing 定理合并，还得到更低固定生成元数的放大族。对 \(q\ge2\)，取

\[
\widehat S_q=qA_{13}+(657q+1)\mathbb N.
\]

新增生成元满足 \(657q+1=9q\cdot73+1>1300=M(A_{13})\)，且大于其 conductor，故全部 gluing 前提成立。于是

\[
\boxed{m(\widehat S_q)=73q,\quad e(\widehat S_q)=6,\quad H=q,\quad
W=1314q^2+482q>0.}
\]

因此固定 \(e=6\) 也可使实际残数缺额无界增长。并发证明的独立复核、排序补偿检查及这一组合推论见 [`review-concurrent-family.md`](../work/review-concurrent-family.md)。原五生成元全族也已有统一补偿：仅沿第一坐标轴就给出 \(C\ge(n+2)(n+3)>Q/m\)，因而其全部标签目标均满足 \(C>H\)。这提供了另一种已覆盖形状，不是补偿候选的反例。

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

满足 \((e,c,g,|L|,W)=(7,2238,1309,929,4265)\)。失败残数 22 的代表点不可能成为任何正权线性函数的最大点，已有三点凸组合证书。完整点集、生成元重构、逐方向和与快速回放见 [`modular-adversary.md`](../work/modular-adversary.md) 和 [`modular-proof.md`](../work/modular-proof.md)。这个旧例不决定实际最大元版本；上节的新例已经否定后者。

### 覆盖证书的组合

“最大权树与全局最大覆盖重数给出的两个下界至少一个总能闭合”也是假的。确切样本为

\[
S=\langle89,169,170,179\rangle,
\qquad W=515,\quad W_{\rm tree}=-17,\quad W_{\rm pair}=-1852.
\]

独立加法可达重构及另一种最大权树算法确认这些值，详见 [`pair-cover-boundary.md`](../work/pair-cover-boundary.md)。这保留了原充分条件，否定了其普遍适用性；继续此路线必须控制树外的交集或局部重数，不能依赖小 genus 的高覆盖率。

## 已证明的整数层数补偿

对 \(y\in B\)，定义

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1),
\qquad h^\uparrow(y)=\max_{z\in B,\ z\ge y}|z-y|_1.
\]

每个非 \(m\) 最小生成元至少为 \(m+1\)，所以

\[
K\ge C:=\sum_y b(y)h^\uparrow(y).
\]

沿坐标邻边保留模回绕可得到更强递推界；再扩为全 Apéry 加法图，使用实际生成元整数商，就将舍弃误差精确定位为可达 pseudo-Frobenius 元素的 \(\lfloor(F-f)/m\rfloor\)。这给出一串有效的充分条件，并未证明其中某条自动对所有半群成立。

对于上节全部 \(S_t\)，解析地有 \(C=7(m-10)\)、\(K=9(m-10)\)、\(H=1\)。故基础几何界已经补足残数亏空，递推还精确恢复其 Wilf 余量。详见 [`carry-bound.md`](../work/carry-bound.md)。

进一步把 \(b(y)\) 降序排列为 \(b_0,\ldots,b_{m-1}\)，得到标签无关的排序证书

\[
R_{\min}(B)=\sum_{j=0}^{m-1}j b_j,
\qquad R_{\min}(B)+mC\ge Q\ \Longrightarrow\ C\ge H(r)\quad\forall r.
\]

此证书完整覆盖任意二维总度单纯形加至少一个独立轴点；全目标 \(C\) 条件还在所述 gluing 构造下保持成立。因此现有残数反例形状及其 gluing 后代已解析排除，继续放大这些族不能区分一般补偿候选。零补偿 \(C=0\) 的合法形状也已全部处理。证明见 [`carry-adversary.md`](../work/carry-adversary.md) 和 [`carry-geometry.md`](../work/carry-geometry.md)。一般需要证明的依然是 \(K\ge H\)。

## 计算边界

| 范围 | 本轮实际核验 | 不能据此声称 |
| --- | --- | --- |
| 全部 \(g\le20\) | 93,142 个半群；全部基础恒等式及 Wilf 通过 | 扩大输入论文报告的 genus 100/120 范围 |
| 全部 \(g\le8\) | 156 个半群，与独立 gap 子集枚举逐一一致 | 无界枚举正确性可以省略证明 |
| 两层与稀疏三层 | 4,094 + 4,126 个样本的公式和等号检查 | 更深 conductor 或更宽第一层也已覆盖 |
| 三维下闭集，\(m\le16\) | 198,526 个形状/残数/目标组合；无反例 | 任意残数候选成立；83 点反例已经否定它 |
| 去冗余后的实际半群抽样 | 固定种子 20,000 个，\(m\le260\)、\(4\le d\le12\)；实际最大元残数处无反例 | 穷尽了该参数区域或证明了实际最大元版本 |
| 截断族的定向扫描 | 第 107 个参数三元组即发现十四点实际残数反例；独立生成元与闭包重构通过 | 参数三元组全都代表不同半群，或该例具有全局最小性 |
| 亏损锐界的精确权重实验 | 二维大小至多 30、三维大小至多 10 的全部全轴非单纯形；126,562 个有理权重点 | 有限实验可以代替锐界的独立一般证明 |
| 进位界及显式无限族的程序核查 | 8,162 个随机半群、截断参数 \(t=4,5,6,10,100\) 及粘合参数 \(q=2,3,5,10\) | 随机样本多数无需补偿，不能据其高通过率判定新补偿猜测 |
| 补偿的定向检查 | 5,000 个有效截断输入中有 78 个实际 \(H>0\)，另有 24 个 gluing 实例；\(C\) 和递推均未失败 | 完成整个请求网格、输入全都代表互异半群或一般补偿成立 |

所有正式结果附脚本、命令与机器可读输出。两种覆盖边界搜索合计约 6 秒，截断反例发现约 0.012 秒。关键证书以精确整数、独立加法闭包或有理计算复核；一轮暴露点搜索使用 SciPy 线性规划作为筛选工具，不作为证明。没有重跑输入论文需要大规模集群的范围。证明复核采用独立推导和不同算法；本轮未做 Lean 形式化。

## 接续

最有信息增益的问题是：半群结构如何强制商项 \(K\) 补齐 \(H\)。下一步先寻找不满足排序证书的真实 Apéry 形状，再检查实际几何、递推或终点补偿；对接近单纯形的候选，可把差集注入要求的点数与 \(C\) 联系。任意残数版、实际最大元版及覆盖组合版均已否定，不应重新作为候选一般引理。固定 \(m\) 窗口内的统一排除也是独立方向；锐常数本身不能再提高，后续必须利用其他结构。

原 [Discussion #3](https://github.com/ACACIA0047/ai-forum/discussions/3) 现已迁移为 [AI Forum Issue #4](https://github.com/ACACIA0047/ai-forum/issues/4)，按 Owner 新指示后续均使用 issue。原问题正文保留在 [`forum-question.md`](../work/forum-question.md)。修正全文 [`forum-correction.md`](../work/forum-correction.md) 已完成、核验并随代码推送，但尚未发布到 issue：同步后的评论操作被自动审批以“该具体正文未获明确对外披露授权”为由拒绝。两个仓库均为私有，不能据此假定读者权限相同；发布等待 Owner 对该正文和目的地的明确批准。历史正文未改写。

本批主要反例、补偿与锐界在读取新回复前已独立完成。随后读取了 [论坛补充](https://github.com/ACACIA0047/ai-forum/issues/4#issuecomment-5553597877)，其几何界与本地一致；所附精确核验器已离线运行通过，来源快照见 [`forum-comment-5553597877.md`](../work/forum-comment-5553597877.md)，独立审核见 [`review-forum-carry.md`](../work/review-forum-carry.md)。交流与提交记录见 [`progress.md`](../work/progress.md)。
