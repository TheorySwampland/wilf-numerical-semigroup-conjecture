# 单一 primitive 倍数链的加法预算

记录日期：2026-09-06。本批从已同步基线继续，完整重读 [探索入口](../ENTRY.md)，没有搜索研究文献。本文证明一个允许任意 conductor、任意链长和任意左 primitive 数目的 Wilf 充分条件；不声称文献新颖性，也不声称已解决一般猜想。

**主要结论。** 若所有非零左 Apéry 分解元素的实际数值都是同一个 primitive \(a\ne m\) 的整数倍，则 Wilf 不等式成立。这里要求的是元素本身满足倍数链条件，并非只给它们选取某种特殊分解。其他左 primitive 可以任意存在，彼此的右窗口二元和也可以存在。

证明保留无序 primitive 对中没有用于右窗口的 \(\{a,a\}\) 容量，再用全部左分解元素的链长度一起补偿唯一可能的右端高次幂。它没有逐个枚举左分解元素数，也不要求高次幂不存在其他二元表示。

## 共同记号

设 \(S\ne\mathbb N\) 为数值半群，multiplicity 为 \(m\)，conductor 为 \(c\)，最小生成元集为 \(P\)。记

\[
L=S\cap[0,c),\quad n=|L|,\quad e=|P|,\quad W=en-c,
\]

\[
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,\qquad 0\le\rho<m.
\tag{1}
\]

所有区间均取整数点。令

\[
A=\operatorname{Ap}(S,m)=\{s\in S:s-m\notin S\},
\]

\[
p=|P\cap L|,\qquad Z=(A\cap[1,c))\setminus P,\qquad h=|Z|.
\tag{2}
\]

窗口 \(R=[c,c+m)\) 含有 \(m\) 个半群元素。以 \(D\) 表示其中可分解元素数，以 \(R_P\) 表示其中 primitive 数，故

\[
R_P=m-D,\qquad e=p+R_P.
\tag{3}
\]

式 (3) 使用了所有 primitive 都小于 \(c+m\)：若 \(x\ge c+m\)，则 \(x=m+(x-m)\) 可分解。

普通情形 \(c=m\) 有 \(n=1,e=m,W=0\)。以下设 \(c>m\)，从而 \(m\in P\cap L\)。对每个非零左 Apéry 元素 \(x\) 定义链长

\[
\lambda(x)=\left\lceil\frac{c-x}{m}\right\rceil\ge1.
\tag{4}
\]

该剩余类在 \(L\) 中恰有 \(\lambda(x)\) 个元素。记

\[
N_P=\sum_{b\in(P\cap L)\setminus\{m\}}\lambda(b),\qquad
N_D=\sum_{z\in Z}\lambda(z),\qquad N=N_P+N_D.
\tag{5}
\]

每个不等于 \(m\) 的 primitive 都是 Apéry 元素。零剩余类有 \(q\) 个左元素，因此

\[
n=q+N,
\qquad
W=R_PN+pn-qD+\rho.
\tag{6}
\]

这些是没有附加假设的恒等式。

## 倍数链条件与高次分解

**定理 1。** 假设 \(h\ge1\)，且存在 \(a\in(P\cap L)\setminus\{m\}\) 满足

\[
Z\subseteq\{2a,3a,4a,\ldots\}.
\tag{7}
\]

则 \(W\ge0\)。结合 [左 Apéry 全为 primitive 的结论](additive-cover-budget.md#左-apéry-全为-primitive-的区域)，可把 \(h=0\) 一并纳入该充分区域。

首先记录两项结构事实。若 \(w\in A\)，且 \(w=u+v\) 且 \(u,v\in S\setminus\{0\}\)，则 \(u,v\in A\)：否则例如 \(u-m\in S\)，便有 \(w-m=(u-m)+v\in S\)，矛盾。若还满足 \(w<c+m\)，则 \(u,v\le w-m<c\)。因此，右窗口 Apéry 元素的每个真正正加项都是左 Apéry 元素。

**引理 1（链完整性）。** 条件 (7) 强制

\[
Z=\{2a,3a,\ldots,(h+1)a\}.
\tag{8}
\]

**证明。** 若 \(ja\in Z\)，则每个 \(ta\)，\(2\le t<j\)，都是 \(ja\) 的正加项，故属于 \(A\cap[1,c)\)，且可分解。所有这样的前缀都在 \(Z\) 中。由于 \(Z\) 有限且非空，其倍数指标必须是从 2 开始的完整初段；其大小为 \(h\)，即得式 (8)。证毕。

**引理 2（右端高次幂）。** 若 \(w\in A\cap R\) 存在至少含三个 primitive 的分解，则

\[
w=(h+2)a.
\tag{9}
\]

**证明。** 从该分解中取一个 primitive \(b\)，剩余部分记为 \(z\)。由上述正加项性质，\(z\) 是左 Apéry 分解元素，因此 \(z=ja\)，其中 \(2\le j\le h+1\)。

于是 \(w=b+ja\)。因为 \(j\ge2\)，元素 \(b+a\) 是 \(w\) 的真正正加项，其补项为 \((j-1)a>0\)。所以 \(b+a\) 也是左 Apéry 分解元素。由式 (8)，有 \(b+a=ta\)，其中 \(2\le t\le h+1\)。于是 \(b=(t-1)a\)；\(b\) 为 primitive 强制 \(t=2\)，即 \(b=a\)。

故 \(w=(j+1)a\)。若 \(j+1\le h+1\)，式 (8) 给出 \(w<c\)，与 \(w\in R\) 矛盾。因此 \(j=h+1\)，得到式 (9)。证毕。

这里没有断言所有分解长度都相同。特别是 \((h+2)a\) 仍可能同时有二元 primitive 表示；下面把这种元素计入二元和，避免重复收费。

## 二元和的保留容量

令 \(d_2\) 为 \(A\cap R\) 中存在二元 primitive 表示的不同元素数。其两个 primitive 必为非零左 Apéry 元素，故属于 \((P\cap L)\setminus\{m\}\)。其余右 Apéry 分解元素若存在，必有至少三元 primitive 分解。由引理 2，这部分至多含有一个元素；记其数量为

\[
\varepsilon\in\{0,1\}.
\]

当 \(\varepsilon=1\) 时，该元素恰为 \((h+2)a\)，且没有二元 primitive 表示。

共有 \(p+h\) 个左 Apéry 基点，包括零。各自对应的右窗口代表都不是 Apéry 元素且可分解；其余右窗口可分解元素就是上述 \(d_2+\varepsilon\) 个。因此

\[
D=p+h+d_2+\varepsilon.
\tag{10}
\]

对每个不同的二元和值选一个无序 primitive 对，允许两个加项相同。设非 \(m\) 的左 primitive 为 \(b_1,\ldots,b_k\)，其中 \(k=p-1\)，链长为 \(\lambda_i\)。所有这样的无序对总链权为

\[
\sum_{1\le i\le j\le k}(\lambda_i+\lambda_j)
=(k+1)\sum_i\lambda_i=pN_P.
\tag{11}
\]

由于 \(2a\in Z\) 且 \(2a<c\)，对 \(\{a,a\}\) 不可能被右窗口选对使用。保留其权重 \(2\lambda(a)\) 得

\[
\sum_{\text{所选右对 }\{i,j\}}(\lambda_i+\lambda_j)
\le pN_P-2\lambda(a).
\tag{12}
\]

为检查每个选对的需求，写

\[
b_i=c-\lambda_i m+r_i,\qquad 0\le r_i<m.
\]

若 \(b_i+b_j\in R\)，则 \(\lambda_i+\lambda_j\ge q-1\)。当链权恰为 \(q-1\) 时，和值位于长度为 \(\rho\) 的整数尾窗

\[
[c+m-\rho,c+m).
\]

不同选对代表不同实际和值，故链权为 \(q-1\) 的所选对至多有 \(\rho\) 个。结合式 (12)，得到

\[
qd_2\le pN_P-2\lambda(a)+\rho.
\tag{13}
\]

将式 (10)、(13) 代入式 (6)，即有

\[
\boxed{
W\ge R_PN+pN_D+2\lambda(a)-q(h+\varepsilon).
}
\tag{14}
\]

它保留了右 primitive 的整个链容量，没有把 \(R_PN\) 提前丢弃。

## 整条倍数链的补偿

**定理 1 的证明。** \(h=1\) 已由 [至多一个左 Apéry 分解元素的结论](additive-cover-budget.md#至多一个左-apéry-分解元素) 证明。\(e\le3\) 使用本地已经证明的 [低嵌入维数结论](modular-proof.md#嵌入维数至多三的-wilf-推论)。这些情况不需要下面的估计。因此以下设

\[
h\ge2,\qquad e\ge4.
\tag{15}
\]

由 \(N\ge N_D\)、\(R_P\ge0\) 和式 (3)，

\[
R_PN+pN_D\ge(R_P+p)N_D=eN_D\ge4N_D.
\tag{16}
\]

这使式 (14) 变成

\[
W\ge4N_D+2\lambda(a)-q(h+\varepsilon).
\tag{17}
\]

写

\[
a=Km+r,\qquad K\ge1,\qquad 0<r<m.
\tag{18}
\]

这里 \(a>m\)，且 primitive \(a\ne m\) 不可能为 \(m\) 的倍数。由上取整的次可加性，

\[
q\le\lambda(a)+\left\lceil\frac am\right\rceil
=\lambda(a)+K+1.
\tag{19}
\]

### 存在无二元表示的右端幂

设 \(\varepsilon=1\)。此时

\[
c\le(h+2)a<c+m.
\tag{20}
\]

对 \(2\le j\le h+1\)，由 \(c>(h+2)a-m\) 得

\[
\frac{c-ja}{m}>(h+2-j)K-1,
\]

所以

\[
\lambda(ja)\ge(h+2-j)K,
\qquad
N_D\ge\frac{Kh(h+1)}2.
\tag{21}
\]

同时式 (20) 给出

\[
q\le\left\lceil\frac{(h+2)a}{m}\right\rceil
\le(h+2)(K+1).
\tag{22}
\]

由 \(h-1\ge0\)，式 (17)、(19)、(21)、(22) 推出

\[
\begin{aligned}
W
&\ge4N_D+2\lambda(a)-q(h+1)\\
&=4N_D-(h-1)q-2\bigl(q-\lambda(a)\bigr)\\
&\ge2Kh(h+1)-(h-1)(h+2)(K+1)-2(K+1)\\
&=h(h+1)(K-1)\ge0.
\end{aligned}
\tag{23}
\]

### 所有右 Apéry 分解元素都有二元表示

设 \(\varepsilon=0\)。记最末左幂的链长为

\[
u=\lambda((h+1)a)\ge1.
\]

对 \(2\le j\le h+1\)，有

\[
\lambda(ja)
=\left\lceil\frac{c-(h+1)a}{m}+(h+1-j)\frac am\right\rceil
\ge u+(h+1-j)K.
\]

因此

\[
N_D\ge hu+\frac{Kh(h-1)}2,
\qquad
q\le u+(h+1)(K+1).
\tag{24}
\]

由 \(h-2\ge0\)，式 (17)、(19)、(24) 推出

\[
\begin{aligned}
W
&\ge4N_D+2\lambda(a)-qh\\
&=4N_D-(h-2)q-2\bigl(q-\lambda(a)\bigr)\\
&\ge4hu+2Kh(h-1)-(h-2)\bigl(u+(h+1)(K+1)\bigr)-2(K+1)\\
&=(3h+2)u+h(h-1)(K-1)>0.
\end{aligned}
\tag{25}
\]

两个分支完成证明。证毕。

## 右 primitive 数固定而链长无界的族

下面的显式族说明，本定理确实允许 \(R_P<h\) 且 \(h\) 任意大。对任意整数 \(h\ge1\)，定义

\[
m=h+6,\qquad a=m+1,\qquad c=(h+2)m,
\]

\[
b=c-3=(h+1)m+h+3,\qquad d=c+m-1,
\qquad S_h=\langle m,a,b,d\rangle.
\tag{26}
\]

这里 \(c\) 先是给定整数；下面验证它确为 \(S_h\) 的 conductor。因 \(\gcd(m,a)=1\)，\(S_h\) 是数值半群。

**命题 2。** 此族的 Apéry 集为

\[
\operatorname{Ap}(S_h,m)
=\{ja:0\le j\le h+2\}\cup\{b,a+b,d\}.
\tag{27}
\]

四个列出的生成元恰为最小生成元，且

\[
p=3,\qquad R_P=1,\qquad
Z=\{2a,3a,\ldots,(h+1)a\},\qquad \varepsilon=1.
\tag{28}
\]

**证明。** 记 \(T=\langle m,a\rangle\)。因 \(a=m+1\)，余数 \(r\in\{0,\ldots,m-1\}\) 在 \(T\) 中的最小元素是 \(ra\)。

式 (27) 中的元素都是 \(S_h\) 的元素，且剩余类依次为 \(0,1,\ldots,h+2,h+3,h+4,h+5\)，恰好覆盖所有 \(m=h+6\) 个剩余类。其最大值为 \(d\)。还注意

\[
2b-d=(h+1)m-5>0.
\tag{29}
\]

下面逐一检查候选 \(w\) 满足 \(w-m\notin S_h\)。当 \(w=ja\)，\(0\le j\le h+2\) 时，有 \(ja-m\le b-1\)，所以其表示不能使用 \(b\) 或 \(d\)，而它又低于 \(T\) 中该剩余类的最小元 \(ja\)。当 \(w=b\) 时，\(b-m<b\)，且 \(b-m<(h+3)a\)，同样不属于 \(T\)。

当 \(w=a+b\) 时，\(w-m=b+1<d\)。由式 (29)，其表示至多使用一次 \(b\)；若使用一次，余量为 1，不属于 \(T\)；若不使用，则 \(b+1<(h+4)a\)，也不能属于 \(T\)。最后，当 \(w=d\) 时，\(w-m=c-1=b+2\)。若使用一次 \(b\)，余量为 2，不属于 \(T\)；若不使用，则 \(b+2<(h+5)a\)，仍不属于 \(T\)。因此全部候选都是 Apéry 元素，式 (27) 成立。其最大值为 \(d\)，故 conductor 为 \(d-m+1=c\)。

\(m,a\) 显然 primitive。\(b<(h+3)a\)，所以 \(b\notin T\)，不能由更小的生成元分解。对 \(d\)，式 (29) 排除了两次 \(b\)；一次 \(b\) 留下 \(d-b=m+2\notin T\)，不使用 \(b\) 时又有 \(d<(h+5)a\)，也不属于 \(T\)。故四个生成元都 primitive。

由式 (27) 直接读出左 primitive 为 \(m,a,b\)，左分解 Apéry 元素为式 (28) 所列。右 Apéry 元素只有 \((h+2)a,a+b,d\)。其中 \(a+b\) 有二元 primitive 表示，\(d\) 为 primitive，而 \((h+2)a\) 没有二元 primitive 表示：Apéry 性质排除了加项 \(m\)，\(2a<(h+2)a\)，\(a+b=(h+2)a+2\)，并且 \(2b>d\)。于是 \(\varepsilon=1\)。证毕。

这里 \(q=h+2\)，\(\lambda(a)=h+1\)，\(\lambda(b)=1\)，且 \(\lambda(ja)=h+2-j\) 对 \(2\le j\le h+1\) 成立。因此

\[
n=q+(h+1)+1+\frac{h(h+1)}2
=\frac{h^2+5h+8}{2},
\]

\[
W=4n-c=h^2+2h+4>0.
\tag{30}
\]

整个族只有四个最小生成元，且右 primitive 始终只有一个；\(h\ge2\) 时已有 \(R_P=1<h\)。这是一项纸面参数化构造，其成立不依赖有限检查。

## 作用与边界

这项证明对 \(h\) 没有上界，对 \(c/m\) 没有固定层数假设，也没有限制其他左 primitive 数量。特别是，它没有要求右 primitive 数 \(R_P\) 至少为 \(h\)。式 (16) 使用 \(eN_D\) 的整体容量，把来自左 primitive 和右 primitive 的两部分共同投入倍数链的需求。

条件 (7) 是限制实际加法结构的充分条件。存在两个不同 primitive 方向的左分解元素时，引理 2 未必成立，多个右端三元和也可能具有同一个实际数值。这些重合不能直接按不同分解计数；本文不把本定理外推到任意 \(h\) 的半群。

例如固定半群 \(\langle11,12,15,18,32\rangle\) 的 conductor 为 32，左 Apéry 分解元素为 \(\{24,27,30\}\)，不满足条件 (7)。其右 Apéry 元素 42 没有二元 primitive 表示，却有

\[
42=12+12+18=12+15+15.
\tag{31}
\]

同一个实际右元素因此不能被当成两个独立需求。这个例子仅说明结构条件的边界，并非 Wilf 反例。

本结论证明的是普通 Wilf 余量 \(W\ge0\)。它没有证明 PF 双缺口路线所需的附加局部误差预算；把这些额外需求加入后，式 (14) 的容量仍需另行核算。

## 固定核验

[核验脚本](additive-shadow-budget-check.py) 只重建以下三个预先指定的半群，没有搜索生成元或扫描参数。它用剩余类最短路计算 Apéry 集，再用整数闭包独立核对成员关系、实际 conductor 和全部最小生成元，并完整列举本次使用的右 Apéry 分解；分解长度没有截断。

| 固定输入 | 用途 | 预期 conductor | 预期左 Apéry 分解元素 |
| --- | --- | --- | --- |
| \(\langle9,10,42,53\rangle\) | 式 (26) 的 \(h=3\) 成员，\(\varepsilon=1,R_P=1<h\) | 45 | \(\{20,30,40\}\) |
| \(\langle9,10,41,52,53\rangle\) | 同一倍数链但 \(\varepsilon=0\) | 45 | \(\{20,30,40\}\) |
| \(\langle11,12,15,18,32\rangle\) | 条件之外的同值三元分解重合 | 32 | \(\{24,27,30\}\) |

脚本设置 CPU 硬限，并记录进程 CPU 耗时和源文件 SHA-256。正式结果写入 [固定核验记录](additive-shadow-budget-verification.json)。有限核验只检查记号、构造和预算常数；定理 1 与参数族命题 2 的证明均在上文完成。
