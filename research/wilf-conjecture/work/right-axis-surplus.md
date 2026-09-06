# 右轴未用位置与非正祖先窗口

记录日期：2026-09-06。本文完整重读 [探索入口](../ENTRY.md)，继续研究右 primitive 的孤立坐标。本文作者及唯一理论子任务全部采用纸面推导，数学程序执行次数为零，没有参数扫描、研究联网或 Git 操作；本路线只新增此稿。

记 \(P\) 为 primitive 集，\(n=|S\cap[0,c)|\)、\(q=\lceil c/m\rceil\)、\(W=en-c\)。对非平凡数值半群，定义

\[
R=|(P\setminus\{m\})\cap[c,c+m)|,\qquad
d=e-1-R,\qquad
U=|P\cap[c,qm)|.
\]

这里 \(R\) 不计 multiplicity；普通半群的区间 \([c,qm)\) 为空。

**定理 1。** 对任意嵌入维数，若 \(R\ge d-1\)，则

\[
\boxed{
W\ge U,\qquad
R\ge d-1\ \Longleftrightarrow\ 2R\ge e-2.
}
\tag{1}
\]

特别地，若另有 \(c>m\) 为 primitive，则 \(U\ge1\)，从而 \(W\ge1\)，包括非 strong conductor 删除的来源。该结论加强了已有 [核心加纯轴运输定理](transport-cut.md) 的非负余量：新增的 \(U\) 来自根位置中必然没有原子占用的标签。

**定理 2。** 设 \(e=6\)，有至少一个非 multiplicity 右 primitive，并且存在一份完整 canonical Apéry 截面，其全部总次数至少四的点均为纯轴点。三次层可以任意。则

\[
\boxed{
m>e\ \Longrightarrow\ W\ge1,\qquad
m=e\ \Longrightarrow\ W\ge0.
}
\tag{2}
\]

在定理 2 的全部情形中，若 \(c>m\) 为 primitive，则仍统一有 \(W\ge1\)。

这两项严格结论与真实权重矩共同给出一个非正余量的必要窗口：

\[
\boxed{
\begin{gathered}
e=6,\quad c>m\text{ 为 primitive},\quad W\le0\\
\Longrightarrow\
R=1,\quad m\ge23,\quad n\ge4q-1,\quad
4\le q\le10,\quad 3m<c<10m.
\end{gathered}
}
\tag{3}
\]

此时每一份完整 canonical 截面都必须含一个混合四次点。式 (3) 没有排除窗口内的全部半群，也没有证明一般六生成元 Wilf 或全部零祖先不存在。

## 固定截面与实际账本

\(S=\mathbb N\) 时 \(W=0\)，另行直接处理。以下 \(m\ge2\)。令 \(D=e-1\)，取同一份字典序 canonical 下闭截面

\[
B\subseteq\mathbb N^D,\qquad
|B|=m,\qquad
\operatorname{wt}(y)=\lambda\cdot y,\qquad
\operatorname{wt}(B)=\operatorname{Ap}(S,m).
\]

所有非 multiplicity primitive 权重互异，且 \(\lambda_i\ge m+1\)。实际值与原模 \(m\) 的标签均在 \(B\) 中单射。记

\[
M=c+m-1,\qquad r=[M]_m,\qquad
L_0=m-1-r,\qquad
\ell(w)=\left\lceil\frac{c-w}{m}\right\rceil.
\]

完整 Apéry 列给出

\[
\boxed{
n=\sum_{w\in\operatorname{Ap}}\ell(w),\qquad
\sum_{w\in\operatorname{Ap}}w=m(c-n)+\frac{m(m-1)}2.
}
\tag{4}
\]

一个非 multiplicity 右 primitive \(p\) 必须位于 \([c,c+m)\)，否则 \(p-m\ge c\) 会使它分解。它属于 Apéry 集，且任何包含它及另一个非 multiplicity primitive 的表达都超过 \(M\)。因此它在 \(B\) 中仅以孤立单位点出现。

剥离全部这类右单位，得到

\[
B=(C\times\{0\}^R)\ \cup\ \{e_{d+1},\ldots,e_{d+R}\},
\qquad C\subseteq\mathbb N^d.
\tag{5}
\]

\(C\) 仍含自己的全部单位点，但不被看作另一个模数下的完整 Apéry 集。

对原 \(B\) 定义

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1),\qquad
h(y)=\max_{z\in B,\ z\ge y}(|z|-|y|),
\]

\[
\mathfrak C(B)=\sum_{y\in B}b(y)h(y),\qquad
K=\sum_{y\in B}b(y)
\left\lfloor\frac{M-\operatorname{wt}(y)}m\right\rfloor.
\]

[整数层账本](carry-bound.md) 与 [运输恒等式](carry-transport.md) 给出

\[
\boxed{
K\ge\mathfrak C(B),\qquad
W=K-H,\qquad
H=P_+-L_0-N_\Psi.
}
\tag{6}
\]

其中 \(P_+\) 是正纤维原子的总数，\(N_\Psi\ge0\) 是负纤维项的总质量。下节保留这些原子的真实内点，证明根池中有 \(U\) 个位置必然空置。

## 未用根位置的严格预算

### 原子的内点

固定任意坐标次序。一条第 \(i\) 方向的纤维，前缀为 \(a\)、后缀为 \(v\)、最大第 \(i\) 坐标为 \(L\)，顶点为 \(t=(a,L,v)\)。写

\[
f(z)=[r-\lambda\cdot z]_m,\qquad
\alpha=f(a,0,0),\quad s=f(t),\quad
\beta_j=[j\lambda_i+\lambda_{>i}\cdot v]_m.
\]

其准确纤维项为

\[
\Psi_i(a,v)=
\sum_{j=0}^{L-1}
\left(
\mathbf1_{\{\alpha<\beta_j\}}
-\mathbf1_{\{\beta_j\ge m-s\}}
\right).
\tag{7}
\]

当 \(\alpha+s\le m-2\) 时，各项非负，正项恰为 \(\alpha<\beta_j<m-s\)。当 \(\alpha+s=m-1\) 时全为零；当 \(\alpha+s\ge m\) 时各项非正。因此一个正纤维项准确分成若干单位原子，没有先舍去同一纤维内部的负数。

每个正原子具有真实内点

\[
\boxed{
y=(a,j,v)\ne0,\qquad
y+e_i\in B,\qquad
t-y=(L-j)e_i\ne0.
}
\tag{8}
\]

若 \(y=0\)，则 \(\beta_j=0\le\alpha\)，不可能为正。固定颜色 \(i\) 时，不同原子的 \(y\) 不同，因为 \(y\) 唯一确定其纤维和位置。

特别地，任何孤立单位点都不可能成为任何颜色的正原子内点。

### 第一核心方向与共同根池

先设 \(d\ge1\)，令 \(i_0\) 为坐标次序中最早出现的核心方向。该方向的正原子内点位于非零核心；其前面只有外部孤立方向，而这些坐标全为零。因此式 (7) 中

\[
\alpha=r,\qquad \beta_j=[\operatorname{wt}(y)]_m>r.
\]

这些内点互异，所以相应原子单射到共同的 \(L_0\) 个根位置

\[
\{r+1,\ldots,m-1\}.
\]

外部孤立方向本身没有正原子：唯一非零长度纤维为 \(0,e_j\)，式 (7) 只有 \(j=0\)，此时 \(\beta_0=0\)。其余纤维长度为零。

设 \(U_{\rm iso}(r)\) 是全部外部孤立单位中标签大于 \(r\) 的个数。这些单位均不可能是原子内点，且标签与核心内点互异，因此

\[
\boxed{
\#\{\text{第一核心方向的正原子}\}
\le L_0-U_{\rm iso}(r).
}
\tag{9}
\]

这里是在同一份根池中扣除确定不可使用的位置，没有给不同方向分别领取根池。

### 其余方向的互异几何槽

当 \(R\ge d-1\) 时，为每个核心方向 \(i\ne i_0\) 选择一个不同的外部方向 \(j(i)\)。对颜色 \(i\) 的正原子，在其内点 \(y\) 使用槽

\[
(y,j(i),1,1).
\]

这是原 \(B\) 中的真实槽：\(y\ne0\) 位于核心，沿外部方向的后继不存在，边界副本的权重为一；式 (8) 又保证原子顶点在 \(y\) 之上至少一层。同色原子具有不同的 \(y\)，异色原子使用不同的外部方向，所以所有槽互不冲突。其数量至多为原几何容量 \(\mathfrak C(B)\)。

结合式 (9)，

\[
P_+\le\mathfrak C(B)+L_0-U_{\rm iso}(r).
\]

代回式 (6)，得到保留额外非负项的加强：

\[
\boxed{
W\ge
U_{\rm iso}(r)+K-\mathfrak C(B)+N_\Psi
\ge U_{\rm iso}(r).
}
\tag{10}
\]

这一步直接重建了旧运输定理使用的注入，而不是从其非负结论反向推断严格性。

### 翻译为右窗口

令 \(\rho=qm-c\)，则 \(0\le\rho<m\)，且

\[
r=m-\rho-1,\qquad L_0=\rho.
\]

对右 primitive \(p=c+\delta\)，其标签大于 \(r\) 当且仅当 \(\delta<\rho\)。因此

\[
\boxed{
U_{\rm iso}(r)
=|P\cap[c,qm)|=U.
}
\tag{11}
\]

当 \(\rho=0\) 时，两边均为零。这里的 \(U_{\rm iso}\) 只计式 (5) 中剥离的右单位；另有左孤立单位时，可以继续保留其未用标签，但本文没有将其计入 \(U\)。

若 \(d=0\)，则 \(B\) 只有原点和全部单位点，\(m=e\)。直接用 multiplicity 链得 \(n\ge q\)，因此

\[
W=mn-c\ge qm-c=\rho\ge U.
\]

普通半群也由这一步覆盖。定理 1 至此完整得证。

### 锐族与删除费用

若 \(c>m\) 为 primitive，则 \(m\nmid c\)，且 \(c<qm\)，因此 \(c\) 自身计入 \(U\)。定理 1 的严格常数为一。

更一般地，每个正整数 \(U\) 都可在式 (1) 取等。取整数

\[
m\ge3,\qquad Q\ge2,\qquad 1\le s\le m-2,
\]

\[
T_{m,Q,s}
=\{0,m,\ldots,(Q-1)m\}\cup[Qm-s,\infty).
\tag{12}
\]

它的 conductor 为 \(c=Qm-s\)：\(c-1\) 不为 \(m\) 的倍数，且不在所给集合中。非零 Apéry 代表是 \([c,c+m)\) 中的全部非零剩余类。它们不能减去 \(m\)，而 \(2c>c+m-1\)，故也不能分成两个右正元素；因此全部为 primitive。

于是

\[
\boxed{
e=m,\quad n=Q,\quad R=m-1,\quad U=s,\quad W=s.
}
\tag{13}
\]

通过取 \(m\ge U+2\) 和 \(s=U\)，得到任意大的锐余量；\(Q\) 任意大。

对 primitive conductor \(x=c(T)>m(T)\) 的删除，令 \(S=T\setminus\{x\}\)。准确变化式仍为

\[
\boxed{
\begin{array}{ll}
\text{strong:}&W(S)=W(T)-1\ge U-1,\\
\text{非 strong:}&W(S)=W(T)-n(T)-1\ge U-n(T)-1.
\end{array}
}
\tag{14}
\]

这里式 (1) 的假设施加于原 \(T\)。当 \(U\ge1\) 时，非 strong 子半群仍只自动得到 \(W(S)\ge-n(T)\)，没有用祖先严格正替代整个删除费用。特别地，任意嵌入维数中满足 \(c>m\) 且 \(c\) 为 primitive 的零余量祖先，都必须满足 \(2R<e-2\)。

## 六生成元的任意三次基底与纯高尾

现在证明定理 2。固定其假设中的完整 \(B\subseteq\mathbb N^5\)，选一个右 primitive 的孤立方向。令

\[
B_0=B\cap\{|y|\le3\}.
\]

这里只将 \(B_0\) 作为原五维环境中的组合截断。记 \(u\) 为三次点数、\(v\) 为三次层的二次影子数、\(r_3\le4\) 为三次层活跃轴数，\(U_0\) 为全部单位点的几何容量。

逐二次前驱求和：每个影子点的全部潜在边界权为 \(5+2=7\)，实际三次后继合计扣除 \(3u\)，而 \(J'\) 再扣除 \(u\)。故

\[
\boxed{
\mathfrak C(B_0)-J'(B_0)=U_0+7v-4u,
\qquad J'(A)=\sum_{y\in A}(|y|-2)_+.
}
\tag{15}
\]

若 \(u>0\)，每个活跃单位具有高度二，且沿选定孤立方向缺少权重一的后继。因此

\[
U_0\ge2r_3.
\]

在 \(r_3\) 个变量中，正规影子给

\[
\boxed{
u\le\frac{r_3+2}{3}v,\qquad
v\le\binom{r_3+1}{2}.
}
\tag{16}
\]

其纸面依据是：从完整三次层均匀选取一个单项式，再以各指数除以三的概率删去一个因子，所得二次层均匀。对任意三次族比较被删后的影子概率，即得第一式。

### 全部三次分支

若 \(1\le r_3\le3\)，则 \(u\le5v/3\)，式 (15) 的后二项至少为 \(v/3>0\)，故基底严格正。

以下 \(r_3=4\)，所以 \(U_0\ge8\)、\(v\le10\)、\(u\le2v\)。

* 若 \(v\le7\)，则式 (15) 至少为 \(8-v\ge1\)。
* 若 \(v=8\)，二次影子比完整二次层少两个点。每个缺少的影子单项式恰好禁止它乘以四个变量得到的四个三次点。两个这样的禁止集至多相交一次：共同三次倍数必须等于二者的三次最小公倍数。因此至少禁止七个三次点，\(u\le13\)。
* 若 \(v=9\)，同一计数给 \(u\le20-4=16\)。
* 若 \(v=10,u\le19\)，直接代入即可。

这三项边界准确给

\[
\boxed{
\begin{array}{c|c|c}
v&u\text{ 的上界}&\mathfrak C(B_0)-J'(B_0)\text{ 的下界}\\
8&13&12\\
9&16&7\\
10&19&2
\end{array}
}
\tag{17}
\]

唯一尚有负值的三次基底是 \(v=10,u=20\)，即四变量完整三次单纯形，加所选孤立单位。此时

\[
\boxed{
B_0=(\Delta_3^4\times\{0\})\cup\{e_5\},\qquad
U_0=8,\qquad
\mathfrak C(B_0)-J'(B_0)=-2.
}
\tag{18}
\]

若 \(u=0\) 但有二次点，参与该点的根具有高度至少一，沿孤立方向的缺边给 \(U_0\ge1\)，而 \(J'(B_0)=0\)。若连二次点也没有，下闭性排除所有高点，原 \(B\) 只有原点与五个单位，恰为 \(m=e=6\)。

### 任意纯高尾

按假设，所有 \(B\setminus B_0\) 点均为纯轴。记第 \(i\) 条高轴最高次数为 \(a_i\ge4\)，其混合二次邻居数为 \(\eta_i\)，\(2e_i\) 的混合三次邻居数为 \(\kappa_i\)。

[多纯尾精确式](multi-tail-shadow.md) 在原五维环境给出

\[
\boxed{
\mathfrak C(B)-J'(B)
=\mathfrak C(B_0)-J'(B_0)+\sum_i G_i,
}
\tag{19}
\]

\[
G_i=(a_i-3)
\left[\frac{3a_i}{2}+4-\eta_i-\kappa_i\right].
\]

选定的孤立方向不可能是任何混合邻居，所以 \(0\le\kappa_i\le\eta_i\le3\)。于是

\[
\boxed{
G_i\ge(a_i-3)\left(\frac{3a_i}{2}-2\right)\ge4.
}
\tag{20}
\]

精确式允许任意三次层；不同纯高轴只有原点可能共有，而原点边界为零，所以其非零容量增量不重计。

除前面已单列的 \(m=e\) 情形外，若基底不是式 (18)，其严格正余量保留。若基底是式 (18)，但至少有一条高尾，则 \(-2+4\ge2\)，也严格为正。

仅剩式 (18) 且没有高尾，此时原 \(m=|B|=36\)。取

\[
E=\Delta_2^4,\qquad F=\Delta_1^4,\qquad
E+F=\Delta_3^4\subseteq B.
\]

两个差具有同一模 \(m\) 标签时，它们的交叉和是原 \(B\) 中同标签的点，因而向量相等。故差标签也单射。但

\[
\boxed{
|E-F|=15+4\cdot10=55>36.
}
\tag{21}
\]

其中十五个差非负且总次数至多二；其余有唯一负坐标 \(-1\)，另三坐标非负、总和至多二，每个负坐标选择给十点。矛盾。

由 [实际整数层](carry-bound.md) 与 [共享进位上界](correlated-carry.md)，只对原完整 \(B\) 使用

\[
W\ge\mathfrak C(B)-J'(B).
\]

所以非最大嵌入维数的全部上述形状严格有 \(W\ge1\)。若 \(m=e=6\)，直接由 \(n\ge q\) 得 \(W\ge0\)；若另有 \(c>m\) primitive，则 \(m\nmid c\)，从而 \(W\ge qm-c\ge1\)。定理 2 得证。

旧 [无三根三次的纯高尾定理](pure-tail-arithmetic.md) 与本文有重叠。新增的三次分类允许四个剩余方向中的任意三次族，包含三异根项；不能将新增范围只描述为排除式 (18) 的单个抽象形状。

## 多个右 primitive 的位置矩约束

本节选择任意 \(a\) 个非 multiplicity 右 primitive，避免与前面全部右轴数 \(R\) 混淆。设

\[
1\le a\le e-3,\qquad
d_a=e-a-1\ge2,\qquad
N=m-a,\qquad
p_j=c+\delta_j,\qquad
\Delta=\sum_{j=1}^a\delta_j.
\]

删去这些孤立单位得到 \(C_a\subseteq\mathbb N^{d_a}\)。从式 (4) 准确减去被删权重，得到

\[
\boxed{
\sum_{C_a}\operatorname{wt}
=Nc-mn+\frac{m(m-1)}2-\Delta.
}
\tag{22}
\]

令 \(M_a\) 为剩余集的真实最大权，定义

\[
D_a=d_aNM_a-(d_a+1)\sum_{C_a}\operatorname{wt},\qquad
D_{\rm up}=d_aNM-(d_a+1)\sum_{C_a}\operatorname{wt}.
\]

即使最大 Apéry primitive 也被删去，仍准确有

\[
\boxed{
D_{\rm up}=D_a+d_aN(M-M_a)\ge D_a\ge0.
}
\tag{23}
\]

这里 \(M=c+m-1\) 仅是剩余实际权重的上界，没有假定真实最大值留在 \(C_a\) 中。

记

\[
A_a=\frac{m-1}{2}
\left[(e-a-2)m-2a(e-a-1)\right].
\]

直接整理式 (22)–(23) 得

\[
\boxed{
D_{\rm up}=(e-a)mn-Nc+A_a+(e-a)\Delta.
}
\tag{24}
\]

若 \(W=-k\)，即 \(c=en+k\)，则

\[
D_{\rm up}
=-a(m-e)n-Nk+A_a+(e-a)\Delta.
\tag{25}
\]

### 统一真实亏损门槛

若 \(m>3e\)，则

\[
\boxed{D_a\ge\frac{m+1}{2}.}
\tag{26}
\]

证明仍须区分形状。若 \(C_a\) 不是完整总次数单纯形，[锐纤维亏损](deformation-sharpness.md) 给 \(D_a\ge\Lambda/2\ge(m+1)/2\)，其中 \(\Lambda\) 为最大轴权重。

若 \(C_a=\Delta_h^{d_a}\)，则 \(h\ge1\)，且互异整数轴权重给

\[
D_a
=hN\sum_i(\Lambda-\lambda_i)
\ge hN\frac{d_a(d_a-1)}2
\ge N.
\]

因 \(a\le e-3\) 及 \(m>3e\)，有 \(N=m-a>(m+1)/2\)。所以完整单纯形分支也满足式 (26)。

将式 (25) 乘以 \(e\)，再代入 \(en=c-k\)，得到通用位置必要式：

\[
\boxed{
a(m-e)c+(e-a)mk+\frac{e(m+1)}2
\le eA_a+e(e-a)\Delta.
}
\tag{27}
\]

它在 \(m>3e\) 下对 \(k\ge0\) 都成立。对任何负例，旧 [三分之一密度定理](low-density-structure.md) 自动给 \(m>3e\)；对零余量，必须另外证明这个前提。可以对右 primitive 的每个允许子集分别使用式 (27)。较靠左的偏移总和 \(\Delta\) 会给更强约束，但本文没有证明这些位置矩足以支付一般剩余区域。

## 六生成元的非正余量窗口

以下假设 \(e=6,c>m\) primitive，并反设 \(W\le0\)。

### 唯一右轴与盒外左根

若 \(R\ge2\)，则 \(2R\ge e-2\)，定理 1 已给 \(W\ge1\)。因此 \(R=1\)，且唯一右 primitive 就是 \(c\)。其他四个非 multiplicity primitive 全部位于左侧。

固定任意完整 canonical 截面。若全部高次点都为纯轴，定理 2 又给严格正余量。因此存在一个混合次数至少四的点，下闭性保证存在一个混合四次除子 \(\alpha\)。

写 \(s=|\operatorname{supp}\alpha|\)、\(V=\prod_i(\alpha_i+1)\)、\(x=\operatorname{wt}(\alpha)\)。其指数盒是原 \(B\) 的一部分，全部点的实际值与原模标签互异。又因

\[
4(m+1)\le x\le c+m-1,
\]

有 \(c\ge3m+5\)，从而 \(q\ge4\)。

对每个盒内反射对 \(w,x-w\)，

\[
\ell(w)+\ell(x-w)
\ge\left\lceil\frac{2c-x}{m}\right\rceil\ge q-1.
\]

单独保留端点 \(0,x\) 的链长和至少为 \(q\)，其余 \(V-2\) 个点允许反射中点固定。因此盒内贡献至少为 \(q+(V-2)(q-1)/2\)。

另外 \(4-s\) 个左 primitive 的单位点不在盒中，各自贡献至少一个左元素，标签也与盒中全部点不同。这些贡献可以直接相加：

\[
\boxed{
n\ge q+\frac{(V-2)(q-1)}2+4-s.
}
\tag{28}
\]

四种混合四次类型给出完整表：

| 指数型 | \(V\) | \(s\) | 式 (28) 的下界 |
| --- | ---: | ---: | --- |
| \(3+1\) | 8 | 2 | \(4q-1\) |
| \(2+2\) | 9 | 2 | \((9q-3)/2\) |
| \(2+1+1\) | 12 | 3 | \(6q-4\) |
| \(1+1+1+1\) | 16 | 4 | \(8q-7\) |

当 \(q\ge4\) 时，全部至少为 \(4q-1\)。由 \(W\le0\) 而非仅 \(W<0\)，已有

\[
qm\ge c\ge6n\ge24q-6.
\]

因此

\[
\boxed{
n\ge4q-1,\qquad
m\ge24-\frac6q\ge22.5,\qquad m\ge23.
}
\tag{29}
\]

最后一步只使用 \(m\) 为整数。这里在使用零余量的真实亏损门槛之前，已经独立得到 \(m>18=3e\)，没有循环调用密度定理的严格版本。

### 位置矩给出十层上界

写 \(W=-k\)，其中整数 \(k\ge0\)。在式 (27) 中取 \(e=6,a=1,p_1=c,\Delta=0\)，得到

\[
\boxed{
(m-6)c+5mk\le9m^2-36m+21.
}
\tag{30}
\]

若 \(k\ge1\)，则

\[
c\le9m+13+\frac{99}{m-6}<10m
\qquad(m\ge23).
\]

若 \(k=0\)，则

\[
\boxed{
c\le9m+18+\frac{129}{m-6}.
}
\tag{31}
\]

当 \(m\ge25\) 时，\((m-18)(m-6)>129\)，式 (31) 已严格小于 \(10m\)。

仅剩 \(m=23,24\)。前者给 \(c\le232\)，而 \(W=0\) 强制 \(6\mid c\)，故 \(c\le228<230\)。后者给 \(c\le241\)，同一整除性给 \(c\le240\)；\(c=240=10m\) 不是 primitive，故仍 \(c<240\)。

因此全部非正情形都满足 \(c<10m\)，与式 (29) 及 \(q\ge4\) 合并，得到式 (3)。这个结果包含零余量 conductor 祖先的约化，但没有在窗口中证明普遍严格正余量。

## 证据与范围

未用根位置的严格加强由作者提出，唯一理论子路线完整阅读原运输证明后独立重建原子内点、首核心根位和互异几何槽。六生成元的全部三次影子分类及任意纯尾增量亦由作者推导，子路线完整阅读旧纯尾精确式后逐分支交审。

通用多轴 Selmer 公式、真实亏损门槛与全部 offset 系数经双方独立代数核验。六生成元的负例窗口随后与两项严格定理组合，保留盒外左根，先得到 \(m\ge23\)，再将十层上界扩大到非正余量；\(m=23,24\) 的零值端点已单独重算。

上述子路线参与了本批构造与交审，不计作未参与推导者的独立全文终审。未参与构造的审查者已独立重建全部三十一式、旧输入适用范围和全部端点，结论通过，见 [全文审查](review-right-axis-surplus.md)。

一般嵌入维数的新结论是满足右轴数量条件时的定量余量 \(W\ge U\)，以及相应零祖先的严格排除。六生成元的单右轴结果仍附有纯高尾形状条件；一般非正情形只被约化到式 (3)。右位置矩和盒外左根是可继续使用的实际约束，不能把它们已经写成显式不等式当作一般 Wilf 已被证明。
