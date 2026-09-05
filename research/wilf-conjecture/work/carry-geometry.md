# 整数链长补偿的几何证书

## 结论与范围

本文研究抽象候选

\[
R(B,r)+mC(B)\geq Q,
\qquad
Q=\frac{(d-1)m(m-1)}2,
\tag{G}
\]

其中 \(B\subseteq\mathbb N^d\) 是含全部单位向量的有限下闭集，\(m=|B|\)，\(\phi(x)=u\cdot x\pmod m\) 在 \(B\) 上双射，且

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1),
\qquad
h(y)=\max_{z\in B,\ z\geq y}|z-y|_1,
\]

\[
R(B,r)=\sum_y b(y)[r-\phi(y)]_m,
\qquad C(B)=\sum_y b(y)h(y).
\]

这里 \(d\) 始终只计活跃坐标轴。\(S=\mathbb N\) 可另行平凡处理；下文取 \(d\geq1\)、\(m\geq d+1\)。按 [`carry-bound.md`](carry-bound.md) 的已证结果，真实 Apéry 应用有 \(K\geq C\)，所以 (G) 若普遍成立就能证明 Wilf。本文没有证明或否定一般 (G)。

本轮取得三个可靠结果：一个由 \(b(y)\leq m\) 导出的统一形状证书、一个保留全部顶端重数的更强排序证书，以及 \(C=0\) 的完整形状分类。排序证书还直接证明了“二维三次单纯形加任意正数个独立轴点”这一无限形状类的 (G)，覆盖本轮发现的截断反例族。没有把有限随机成功当成一般证明，也没有联网检索研究文献。

## 顶端重数的统一上界

**引理。** 对每个 \(y\in B\)，都有

\[
|y|_1\leq m-d,
\qquad
0\leq b(y)\leq d+|y|_1\leq m,
\qquad
\sum_y b(y)=dm.
\tag{1}
\]

对 \(y\ne0\)，从原点到 \(y\) 的一条饱和坐标链有 \(|y|_1+1\) 个点，且只包含一个单位向量。其余 \(d-1\) 个单位向量也在 \(B\)，因此 \(m\geq |y|_1+d\)；\(y=0\) 时由全部单位向量属于 \(B\) 直接得到同一界。逐项放宽 \(b\) 的定义即得 \(b(y)\leq d+|y|_1\)。最后一式来自每个方向的纤维长度求和为 \(m\)。

令

\[
H(B,r)=\frac{Q-R(B,r)}m\in\mathbb Z.
\]

整数性由 [`modular-proof.md`](modular-proof.md) 的圆周恒等式保证。

**命题。** 对全部 \(r\)，都有

\[
R(B,r)\geq \frac{m d(d-1)}2,
\qquad
H(B,r)\leq
\left\lfloor\frac{(d-1)(m-d-1)}2\right\rfloor.
\tag{2}
\]

事实上，\([r-\phi(y)]_m\) 恰好遍历 \(0,\ldots,m-1\)。只利用每项重数介于 \(0\) 与 \(m\) 之间、总重数为 \(dm\)，最小的加权和也不小于把重数 \(m\) 全部放在最小的 \(d\) 个标签 \(0,\ldots,d-1\) 上的值。这就是第一式；代入 \(Q\)，再利用 \(H\) 为整数，得到第二式。

因此一个严格有效的充分条件为

\[
\boxed{
C(B)\geq
\left\lfloor\frac{(d-1)(m-d-1)}2\right\rfloor
\quad\Longrightarrow\quad
\text{(G) 对全部 }r\text{ 成立。}
}
\tag{3}
\]

这一步没有使用最短路条件或真实最大目标。它也没有证明式 (3) 左侧对每个合法 \(B\) 自动成立。

### 轴并的链长并不总为零

对于

\[
B=\{0\}\cup\bigcup_{i=1}^d\{ke_i:1\leq k\leq a_i\},
\qquad a_i\geq1,
\]

非末端轴点 \(ke_i\) 有 \(b=d-1\)、\(h=a_i-k\)，所以

\[
C(B)=(d-1)\sum_i\frac{a_i(a_i-1)}2.
\tag{4}
\]

除非每条活跃轴都只有一个非零点，或 \(d=1\)，这个量可以为正。例如 \(\{0,e_1,2e_1,e_2\}\) 有 \(C=1\)。不能把“某方向的纤维末端”与“所有方向都不能继续的坐标极大点”混为一谈。

由 \(a_i(a_i-1)/2\geq a_i-1\)，式 (4) 给出

\[
C(B)\geq(d-1)(m-d-1),
\]

所以统一证书 (3) 已经覆盖轴并。更强的、完全不需要补偿的轴并结论 \(R\geq Q\) 已在 [`modular-proof.md`](modular-proof.md) 中独立证明。

## 保留全部重数的排序证书

将重数按降序排列为

\[
b_1\geq b_2\geq\cdots\geq b_m,
\qquad
R_{\mathrm{sort}}(B)=\sum_{j=1}^m(j-1)b_j.
\]

**命题。** 对 \(B\) 上任意标签双射 \(f:B\to\{0,\ldots,m-1\}\)，都有

\[
\sum_y b(y)f(y)\geq R_{\mathrm{sort}}(B).
\tag{5}
\]

交换一对次序相同的权与标签，较大的权应配较小的标签才能减小加权和；反复交换得到式 (5)。因此

\[
\boxed{
R_{\mathrm{sort}}(B)+mC(B)\geq Q
\quad\Longrightarrow\quad
\text{(G) 对全部 }r\text{ 成立。}
}
\tag{6}
\]

这个证书保留整个重数分布，比只利用区间 \([0,m]\) 与总质量的式 (3) 更精细。它是一个可计算的充分条件。后续的真实十九点例已否定其左侧对所有合法形状自动成立的猜测：\(R_{\mathrm{sort}}=604\)、\(m=19\)、\(C=4\)、\(Q=684\)，原始余量为 \(-4\)。利用 \(H\in\mathbb Z\)，证书可严格加强为

\[
C\geq\left\lfloor\frac{Q-R_{\mathrm{sort}}}m\right\rfloor\quad\Longrightarrow\quad\text{(G) 对全部 }r\text{ 成立。}
\]

十九点例仍通过这个取整版本；反例的真实 Apéry 证明、\(W=32\) 的重构与完整取整推导见 [`quadratic-cyclic-scan.md`](quadratic-cyclic-scan.md) 和 [`sorting-geometry.md`](sorting-geometry.md)。因此一般取整版本与 (G) 仍须分别检验。

### 统一证书的一个边界实例

取

\[
B=\{(i,j,0):i+j\leq2\}\cup\{(0,0,1)\},
\qquad m=7,\quad d=3,
\qquad u=(1,3,5).
\]

其标签为 \(0,1,2,3,4,6\) 与 \(5\)，确为模 7 双射。只有两个总度 1 的平面点对 \(C\) 有贡献，各贡献 1，所以 \(C=2\)。式 (3) 的阈值为 3，因而较粗证书不能处理它。

另一方面，重数分布为 \(0\) 一次、\(1\) 两次、\(4\) 一次、\(5\) 三次。因此

\[
R_{\mathrm{sort}}=5(0+1+2)+4\cdot3+(4+5)=36,
\]

而 \(Q=42\)。式 (6) 给出 \(36+7\cdot2\geq42\)，成功处理同一实例。这里的失败只是较粗充分条件失效，不是 (G) 的反例。

## 截断反例形状的任意标签补偿

设 \(\kappa\geq1\)，考虑

\[
B=\{(i,j,0,\ldots,0):i+j\leq3\}
\cup\{e_3,\ldots,e_{\kappa+2}\}.
\]

于是 \(d=\kappa+2\)、\(m=\kappa+10\)。不预设任何具体 \(u\) 或 \(r\)。重数及链长可以直接列出。

| 点的类型 | 数量 | \(b\) | \(h\) |
| --- | ---: | ---: | ---: |
| 原点 | 1 | 0 | 3 |
| 平面总度 1 | 2 | \(\kappa\) | 2 |
| 平面总度 2 | 3 | \(\kappa\) | 1 |
| 平面总度 3 | 4 | \(\kappa+5\) | 0 |
| 额外轴点 | \(\kappa\) | \(\kappa+3\) | 0 |

所以 \(C=7\kappa\)。按式 (5) 把最大重数配最小标签，得到

\[
\begin{aligned}
R_{\mathrm{sort}}
&=(\kappa+5)(0+1+2+3)\\
&\quad +(\kappa+3)\sum_{j=4}^{\kappa+3}j
+\kappa\sum_{j=\kappa+4}^{\kappa+8}j\\
&=\frac{\kappa^3+20\kappa^2+93\kappa+60}{2}.
\end{aligned}
\]

而

\[
Q=\frac{(\kappa+1)(\kappa+10)(\kappa+9)}2,
\qquad
Q-R_{\mathrm{sort}}=8\kappa+15.
\]

因此一旦这些点构成模双射，对任意 \(r\) 都有

\[
H(B,r)\leq
\left\lfloor\frac{8\kappa+15}{\kappa+10}\right\rfloor
\leq7.
\tag{7}
\]

因为 \(C=7\kappa\geq7\)，(G) 对此整个形状类成立。事实上不取整数部分也有 \(7\kappa(\kappa+10)\geq8\kappa+15\) 对 \(\kappa\geq1\) 成立，所以补偿不等式甚至对任意标签排列成立，无需模加法兼容性。

这覆盖 [`carry-bound.md`](carry-bound.md) 中 \(\kappa=3t-8\geq4\) 的无限截断族。该族实际精确缺额为 \(H=1\)，所以式 (7) 没有改善其已知精确值；它说明该形状的补偿还有对标签排列的稳定余量，不能通过仅更换残数系数轻易破坏基础链长补偿。

## 零链长补偿的形状分类

**命题。** 对非空有限下闭集，\(C(B)=0\) 当且仅当 \(B\) 是完整总度单纯形

\[
\Delta_n^d=\{x\in\mathbb N^d:|x|_1\leq n\}.
\tag{8}
\]

若 \(B=\Delta_n^d\)，每个非极大点的所有坐标后继都在 \(B\)，故 \(b=0\)；其余点有 \(h=0\)，所以 \(C=0\)。

反过来，假设 \(C=0\)。取最小的禁点总度为 \(n+1\)，于是 \(\Delta_n^d\subseteq B\)。存在总度 \(n\) 的点 \(y\) 有至少一个坐标后继不在 \(B\)，所以 \(b(y)>0\)。因 \(C=0\)，必须 \(h(y)=0\)，即 \(y\) 是坐标极大点。

若 \(y_i>0\)，对任意 \(j\)，点 \(z=y-e_i+e_j\) 仍在总度 \(n\) 的完整层中。但 \(z+e_i=y+e_j\notin B\)，故 \(b(z)>0\)，同样强迫 \(z\) 为坐标极大点。总度 \(n\) 层在这种单位转移下连通，因此该层每个点都极大。任何更高总度的 \(B\) 点都会支配其中某点，矛盾。所以 \(B=\Delta_n^d\)，命题得证。

若还要求循环群完整代表，\(d,n\geq2\) 的完整单纯形被 [`deformation-route.md`](deformation-route.md) 的差集注入引理排除。简要地，\(\Delta_1^d-\Delta_{n-1}^d\) 必须也被 \(\phi\) 单射，但它的点数比 \(|\Delta_n^d|\) 多

\[
(n-1)\binom{d+n-2}{n}>0.
\]

因此合法的 \(C=0\) 情形仅剩一维区间，以及 \(n=1\) 的单位向量单纯形。一维的 \(Q=0\)，显然满足 (G)。后一情形有 \(m=d+1\)、\(b(e_i)=m\)，并且

\[
R(B,r)=m(C_m-r),
\qquad
R(B,r)-Q=m(m-1-r)\geq0.
\]

这完整排除了零补偿级别的反例，却没有给出正 \(C\) 时足够强的一般定量界。

## 排序与逐点拆分的障碍

### 排序本身不能代替群约束

对 \(B=\Delta_2^2\)，有 \(m=6\)、\(C=0\)、\(R_{\mathrm{sort}}=12<Q=15\)。这不是合法循环群反例，因为完整单纯形不允许所需双射。

仅排除“完整单纯形”仍不够。取非完整单纯形

\[
B=\Delta_3^2\cup\{(4,0)\}.
\]

此时 \(m=11\)、\(d=2\)，仅 \((3,0)\) 对 \(C\) 贡献 1。非零重数按降序为 \(6,5,5,5,1\)，故

\[
C=1,
\qquad R_{\mathrm{sort}}=34,
\qquad R_{\mathrm{sort}}+mC=45<55=Q.
\]

它同样不能提供合法反例：仅其内部的 \(\Delta_3^2\)，就要求差集 \(\Delta_1^2-\Delta_2^2\) 的 12 个点单射进入群；阶数 11 不够。这个例子明确说明，证明一般排序补偿若有可能，必须继续使用群单射带来的缺点数量约束，不能只用“下闭且非完整单纯形”。

### 把极大点逐个替换为轴点没有直接单调预算

[`exposed-target.md`](exposed-target.md) 已证明：把目标极大点 \(p\) 删除，增加一个同余的新轴点，得到 \(\widetilde B\) 时，目标缺额满足

\[
H_{\widetilde B}(\phi(p))
=H_B(\phi(p))-\left\lfloor\frac{u\cdot p}{m}\right\rfloor.
\]

但 \(C\) 不必沿这个自然拆分方向减少。对十四点例，取 \(p=(0,3,0,0,0,0)\)，删除它并加新轴点后，旧平面内部点因为多一个缺失方向而使 \(C\) 增加 7；点 \((0,2,0,0,0,0)\) 还新增一个重数为 3 的纤维顶端贡献。于是

\[
C(B)=28,
\qquad C(\widetilde B)=38,
\qquad H_B=1,
\qquad H_{\widetilde B}=0.
\]

所以“每拆掉一个点，就用 \(C\) 的减少支付模损失”的直接归纳没有所需的单调性。它不否定其他分解或摊还方法；本轮尚未得到能够把一般 \(B\) 拆成轴并并逐项记账的替代势函数。

## 未闭合问题

本文证明了条件 (3)、(6) 以及截断形状类的 (G)，并完整处理 \(C=0\)。没有证明所有合法循环群下闭横截面都满足任一形状充分条件，也没有证明一般 \(C\geq H(B,r)\)。

下一步需要定量联系“接近完整单纯形”的小补偿形状与差集单射要求的额外点数，或建立能够保留模线性结构的拆分计数。未经取整的排序普遍性已被真实形状否定；寻找取整后仍不判定的形状，必须使用 \(R_{\mathrm{sort}}+m(C+1)\le Q\) 的筛选。[`quadratic-apery.md`](quadratic-apery.md) 已处理全部次数至多二的形状；后续 [`cubic-packing.md`](cubic-packing.md) 又完整排除 \(2\le d\le3\)、次数至多三时的 \(C<t\) 形状，结合 \(H\le t\) 证明其补偿。因此应避开这些已覆盖范围。

[`rounded-geometry.md`](rounded-geometry.md) 进一步证明取整失败等价于 \(\sum_{\{x,y\}}|b(x)-b(y)|\ge m(m+1+2C)\)，完整排除 \(C=1\)，并将核心外混合点加入差集约束。[`correlated-carry.md`](correlated-carry.md) 给出全次数共享位置与精确移位递推；改进粗界 \(J'\) 的普遍几何支付仍被 [`shifted-boundary.md`](shifted-boundary.md) 的真实无限族否定。一般缺口是相关误差与补偿的联系，不能以不断验证已知 \(H\le0\) 样本代替。
