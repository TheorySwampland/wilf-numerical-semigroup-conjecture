# 实际和值的保留容量与多轴幂链

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，从 [全部左父对预算](left-parent-budget.md) 的剩余项出发，研究父对以外的未用容量。没有联网搜索研究文献，也没有按左分解元素数或生成元参数搜索半群。

本文得到两项结果。第一项把未用对权按实际和值精确分组，并给出交换森林的无重计下界；它适用于一般半群，但尚未提供普遍非负的总预算。第二项证明一个不限制 conductor、轴数或链长的充分条件：**任意两个不同的非 multiplicity primitive 之和都不是左 Apéry 元素时，Wilf 不等式成立。** 这允许多个 primitive 方向，并允许不同纯幂具有同一个实际左值；证明对全部实际表示负责。

这一充分区域不依赖 \(R_P\ge h\) 或 \(e\ge m/2\)。本文不声称文献新颖性，也不声称已经证明一般 Wilf 猜想，或已经比较它与所有既有运输充分条件的完整范围关系。

## 允许对与原精确式

设 \(S\ne\mathbb N\) 为数值半群，multiplicity 为 \(m\)、conductor 为 \(c\)、最小生成元集为 \(P\)。令

\[
A=\operatorname{Ap}(S,m),\qquad L=S\cap[0,c),\qquad
n=|L|,\qquad e=|P|,\qquad W=en-c.
\]

普通半群 \(c=m\) 有 \(n=1,e=m,W=0\)；\(\mathbb N\) 有 \(c=n=0,W=0\)。以下先设 \(c>m\)，记

\[
P_L^*=(P\cap L)\setminus\{m\},\qquad |P_L^*|=p-1,
\qquad Z=(A\cap[1,c))\setminus P,\qquad |Z|=h,
\]

\[
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,
\qquad \lambda(x)=\left\lceil\frac{c-x}{m}\right\rceil
\quad(x\in A\cap[1,c)),
\]

\[
N_P=\sum_{a\in P_L^*}\lambda(a),\qquad
N_D=\sum_{z\in Z}\lambda(z),\qquad N=N_P+N_D=n-q.
\tag{1}
\]

这里 \(p\) 包含左 primitive \(m\)。右窗口 \([c,c+m)\) 的 primitive 数记为 \(R_P\)，分解元素数记为 \(D\)，故

\[
e=p+R_P,\qquad D=m-R_P,
\qquad W=R_PN+pn-qD+\rho.
\tag{2}
\]

允许对池 \(\mathcal P\) 包括两个 \(P_L^*\) 元素的无序对 PP（允许对角），以及一个 \(P_L^*\) 元素和一个 \(Z\) 元素的对 PD。PD 的两端角色不同，计一次。对 \(\alpha=\{u,v\}\) 定义实际和值与链权

\[
s(\alpha)=u+v,\qquad w(\alpha)=\lambda(u)+\lambda(v).
\]

全池的链权为

\[
T=pN_P+hN_P+(p-1)N_D=pN+hN_P-N_D.
\tag{3}
\]

记 \(\mathcal R=(A\cap[c,c+m))\setminus P\)。每个 \(z\in Z\) 与每个 \(w\in\mathcal R\) 都有允许对表示：从 primitive 分解中抽出一个因子，剩余正部分仍为 Apéry 元素，且小于 \(c\)。令 \(Q_L\) 为全部和值属于 \(Z\) 的允许对权重之和。

对每个不同的 \(w\in\mathcal R\) 选一个允许对，记未用总权为 \(U\)，所选对超过 \(q\) 的总超额为 \(V\)，链权为 \(q-1\) 的所选对数为 \(b\le\rho\)。全部左父对自动未被选择，因此 \(U\ge Q_L\)。沿用前稿的精确式，有

\[
\boxed{
W=R_PN+N_D-h(N_P+q)+Q_L
 +(U-Q_L)+V+(\rho-b).
}
\tag{4}
\]

本文特别研究 \(U-Q_L\)。不能把已经属于 \(Q_L\) 的另一份左父表示再次计入它。

## 按实际和值分组的精确保留权

对任意实际和值 \(w\)，定义纤维

\[
\mathcal P_w=\{\alpha\in\mathcal P:s(\alpha)=w\},\qquad
T_w=\sum_{\alpha\in\mathcal P_w}w(\alpha),\qquad
M_w=\max_{\alpha\in\mathcal P_w}w(\alpha)
\]

其中最大值只在非空纤维上使用。所有正 Apéry 分解值都属于 \(Z\) 或 \(\mathcal R\)，因为每个 Apéry 元素小于 \(c+m\)。因此，对任意所选右父对 \(\alpha_w\)，精确有

\[
\boxed{
U-Q_L
=\sum_{w\notin A}T_w
 +\sum_{w\in\mathcal R}\bigl(T_w-w(\alpha_w)\bigr).
}
\tag{5}
\]

没有出现的和值纤维按零计。左 Apéry 和的全部纤维已经包含在 \(Q_L\)；非 Apéry 和的全部表示都保留，右 Apéry 和则恰好保留除选定对外的所有表示。

从而，独立于右表示选择的最小保留量为

\[
\boxed{
\Omega=\sum_{w\notin A}T_w
 +\sum_{w\in\mathcal R}(T_w-M_w),
\qquad U-Q_L\ge\Omega\ge0.
}
\tag{6}
\]

这里 \(\Omega\) 确是对所有合法右选对的最小值：每个右和值分别选择链权最大的表示，即同时达到等号。这样选择不会使 Wilf 的真实余量变小，因为式 (4) 中 \(V,b\) 也会相应改变；式 (6) 只是给其中一项一个选择无关的下界。

同一实际和值的所有允许对链权至多相差一。具体地，令

\[
k_w=\left\lceil\frac{2c-w}{m}\right\rceil.
\]

由两个上取整的和，有

\[
w(\alpha)\in\{k_w,k_w+1\}\qquad(\alpha\in\mathcal P_w).
\tag{7}
\]

所以 \(T_w-M_w\ge(|\mathcal P_w|-1)k_w\)。在右窗口内还满足 \(k_w\ge q-1\)。这些式子给出同值多表示的实际未用容量，计数对象不是分解词的数量。

例如沿用前稿的 \(E_{\rm par}\) 与 \(H_{\rm round}\)，式 (6) 立即给出充分条件

\[
(h-R_P)N_P+h
\le (R_P+2)N_D+E_{\rm par}+H_{\rm round}+\Omega.
\tag{8}
\]

这是一般可核验的桥梁，尚未证明其左、右两边对全部半群自动满足所示方向。

## 交换森林的无重计支付

一种无需先列举全部分解词的方式，是从两个不同 primitive 方向构造同值父对。设 \(a\ne b\) 为 \(P_L^*\) 元素，\(z\in S\setminus\{0\}\)，且

\[
a+z\in Z,\qquad b+z\in Z.
\]

则存在两个不同的 PD 对

\[
\alpha=\{a,b+z\},\qquad
\beta=\{b,a+z\},\qquad
s(\alpha)=s(\beta)=a+b+z.
\tag{9}
\]

如果这个共同和值仍在左 Apéry 中，两对都已计入 \(Q_L\)，没有额外容量。若共同和值为右 Apéry 元素，最多选走一对，至少保留其中一对；若它不是 Apéry 元素，两对都保留。

固定一个右实际和值 \(w\)，以它的 PD 表示为顶点、式 (9) 的可用交换为边构成图 \(\Gamma_w\)。取任意森林 \(F_w\subseteq\Gamma_w\)。对森林的每个分量，若该分量含被选走的表示，就以它为根；否则任选一个根。将每条树边映到其子端点，便得到互不相同的未用 PD 对。因此

\[
\boxed{
U-Q_L\ge
\sum_{w\notin A}T_w
 +\sum_{w\in\mathcal R}\sum_{\{\alpha,\beta\}\in F_w}
\min\{w(\alpha),w(\beta)\}.
}
\tag{10}
\]

不同实际和值的表示池互不相交；森林部分只使用右纤维，所以也不与第一项的非 Apéry 对重计。若被选右表示是 PP，全部 PD 顶点本来都未用，同一证明仍成立。

固定一个 primitive 方向 \(a\) 的全部交换，在每个和值纤维中构成星：中心是唯一可能的 \(\{a,w-a\}\)。因此这些交换可同时使用，无需为每个交换另选一份 normal form。

森林条件不能删去。若三个不同 primitive \(a,b,d\) 的二元和都在左 Apéry 中，且 \(a+b+d\) 在右 Apéry 中，则三个 PD 表示给出一个交换三角形。选走一对后只剩两对；不能因图上有三条边就收取三份容量。一般正确量是森林秩及对应的实际对权，而不是交换关系的总条数。

式 (10) 仍没有证明一般总缺额可付。未解决的是：怎样由左侧体积强制足够多的非 Apéry 和，或足够大的非左交换森林。内部交换可能全部留在 \(Q_L\)，同一右值的交换也可能形成大量环。

## 没有非对角左 primitive 和的区域

下面给出一种确能强制大块 \(U-Q_L\) 的实际加法条件。

**定理 1。** 若

\[
\boxed{
a,b\in P\setminus\{m\},\ a\ne b
\quad\Longrightarrow\quad
a+b\notin A\cap[1,c),
}
\tag{11}
\]

则 \(W\ge0\)。条件不限制 conductor、非零左 Apéry 分解值数量或其 primitive 方向数。

右 primitive 不可能参与小于 \(c\) 的和，故条件 (11) 等价于只检查 \(P_L^*\) 中的不同元素对。它也是一个关于全部实际分解的条件：若一个左 Apéry 元素的某份 primitive 分解含不同的 \(a,b\)，则其正子和 \(a+b\) 仍是左 Apéry 元素，违反式 (11)。反之，式 (11) 失败本身就给出这种混合分解。因此条件等价于

\[
\text{每个左 Apéry 元素的每份 primitive 分解只使用一种 primitive。}
\tag{12}
\]

这里允许同一个实际值分别具有两份不同方向的纯幂表示。

### 共享链顶的分配

对每个满足 \(2a\in Z\) 的 primitive \(a\)，由 Apéry 因子闭性，其左纯幂恰为

\[
2a,3a,\ldots,H_a a,
\qquad H_a\ge2.
\tag{13}
\]

若 \(ja=kb\in Z\) 且 \(a\ne b\)，则该实际值必同时为这两条链的最后一点。否则，例如 \((j+1)a\in Z\)，便有混合分解 \((j+1)a=a+kb\)，违反式 (12)。这一论证也适用于同一个值具有更多纯幂表示的情形。因此每条轴最多参与一个共享值，而且它只出现在链顶。

为每个共享顶选定一个所属轴，其余参与轴删去该末点。每个没有共享的值保持原归属。这样得到 \(Z\) 的不交分解

\[
Z=\mathop{\dot\bigcup}_{a\in\mathcal A}Z_a,
\qquad
Z_a=\{2a,3a,\ldots,(h_a+1)a\},\qquad h_a\ge1,
\tag{14}
\]

其中删去唯一分解点而变空的轴不放入 \(\mathcal A\)。特别地，

\[
h=\sum_{a\in\mathcal A}h_a,
\qquad
N_D=\sum_{a\in\mathcal A}N_{D,a},\qquad
N_{D,a}=\sum_{j=2}^{h_a+1}\lambda(ja).
\tag{15}
\]

这些链在实际元素层面不交，不能在两个轴上重复计算共享末点的链长。

### 跨轴 PD 对全部保留

在条件 (11) 下，任何 Apéry 元素的至少三项 primitive 分解也不能混合不同方向。事实上，这样的实际值小于 \(c+m\)，两个不同 primitive 的正子和具有非零补项，故小于 \(c\)，并仍是 Apéry 元素，违反式 (11)。

因此，对任意分配链 \(z\in Z_a\) 及另一个 primitive \(b\ne a\)，PD 和 \(b+z\) 都不是 Apéry 元素。若它是 Apéry 元素，表示 \(b+ja\)、\(j\ge2\) 就给出上述混合高次分解。于是所有这些实际不同的 PD 对都属于 \(U-Q_L\)，得到统一强制容量

\[
\boxed{
\begin{aligned}
U-Q_L&\ge
\sum_{a\in\mathcal A}\sum_{z\in Z_a}
\sum_{b\in P_L^*\setminus\{a\}}
\bigl(\lambda(b)+\lambda(z)\bigr)\\
&=hN_P-\sum_{a\in\mathcal A}h_a\lambda(a)+(p-2)N_D.
\end{aligned}
}
\tag{16}
\]

第一行的分配只使用 \(Z\) 的一次归属，所以同一个 PD 对不会按不同的纯幂分解重复收费。若 \(z\) 本身是共享顶，甚至每个 primitive 对它的 PD 延伸都非 Apéry；式 (16) 只保留其中足够且不重计的部分。

这正面控制了原精确式中与 \(hN_P\) 同尺度的负项。剩余的同轴链端点，可用下面的整体预算一起支付。

### 右非二元值的归属

令 \(\mathcal R_2\subseteq\mathcal R\) 为至少有一份 primitive 二项表示的实际值，记 \(d_2=|\mathcal R_2|\)。其余集合 \(\mathcal R\setminus\mathcal R_2\) 中每个值只能有纯幂表示，且分解长度至少三。

若 \(w=ta\) 是其中一个值，前缀 \((t-1)a\in Z\)。因 \(w\) 在右侧，必有 \(t=H_a+1\)。而 \(H_a a\) 不可能是共享左顶：若 \(H_a a=kb\)、\(b\ne a\)，则 \(w=a+kb\) 会有禁止的混合高次分解。

因此产生这种右值的轴具有未共享、未删去的完整左链，且

\[
w=(h_a+2)a.
\tag{17}
\]

若同一个右值有多份纯幂表示，也只选一个轴归属。每个轴至多产生一个这样的右值，故可定义 \(\varepsilon_a\in\{0,1\}\) 并有

\[
|\mathcal R\setminus\mathcal R_2|=\sum_{a\in\mathcal A}\varepsilon_a.
\tag{18}
\]

被删去共享左末点的轴必满足 \(\varepsilon_a=0\)；变成空链的轴不可能接收右值。这说明共享顶的任意归属不会破坏后续右需求分类。

### 统一对预算

对 \(\mathcal R_2\) 的每个不同实际值选一个 primitive 无序对。由 \(P_L^*\) 构成的全部 PP 无序对池，包括对角对，其总链权为 \(pN_P\)；每条分配链的 \(\{a,a\}\) 都有左和值，不可能被右选对使用。这些保留对按 primitive 本身互不相同。长度为 \(\rho\) 的异常尾窗预算给出

\[
qd_2\le pN_P-2\sum_{a\in\mathcal A}\lambda(a)+\rho.
\tag{19}
\]

与 \(D=p+h+d_2+\sum_a\varepsilon_a\) 及式 (2) 联合，得到

\[
W\ge R_PN+pN_D
 +2\sum_a\lambda(a)-q\sum_a(h_a+\varepsilon_a).
\tag{20}
\]

若 \(e\ge4\)，则 \(R_PN+pN_D\ge eN_D\ge4N_D\)。故

\[
\boxed{
W\ge\sum_{a\in\mathcal A}
\left(4N_{D,a}+2\lambda(a)-q(h_a+\varepsilon_a)\right).
}
\tag{21}
\]

式 (16) 解释跨轴对为什么必须未用；式 (19)–(21) 则以更简短的 primitive 对总预算实现同一结构的完整支付，不把各轴分别当成具有独立 conductor 的半群。

### 每条分配链的补偿

固定 \(a\in\mathcal A\)，写 \(a=K_am+r_a\)，其中 \(K_a\ge1\)、\(0<r_a<m\)，并暂记 \(t=h_a\)、\(\ell=\lambda(a)\)。有

\[
q-\ell\le K_a+1.
\]

若 \(\varepsilon_a=1\)，式 (17) 给出 \(c\le(t+2)a<c+m\)。因此

\[
N_{D,a}\ge\frac{K_at(t+1)}2,
\qquad q\le(t+2)(K_a+1),
\]

\[
\begin{aligned}
4N_{D,a}+2\ell-q(t+1)
&=4N_{D,a}-(t-1)q-2(q-\ell)\\
&\ge t(t+1)(K_a-1)\ge0.
\end{aligned}
\tag{22}
\]

这一分支对 \(t=1\) 也成立。

若 \(\varepsilon_a=0\) 且 \(t\ge2\)，令 \(u=\lambda((t+1)a)\ge1\)。即使这条分配链曾删去共享末点，其现存末点仍在左侧，所以仍有

\[
N_{D,a}\ge tu+\frac{K_at(t-1)}2,
\qquad q\le u+(t+1)(K_a+1).
\]

因此

\[
\begin{aligned}
4N_{D,a}+2\ell-qt
&=4N_{D,a}-(t-2)q-2(q-\ell)\\
&\ge(3t+2)u+t(t-1)(K_a-1)>0.
\end{aligned}
\tag{23}
\]

最后，\(\varepsilon_a=0,t=1\) 时，由左父对 \(a+a=2a\) 的取整关系，

\[
2\lambda(a)\ge q+\lambda(2a)-1,
\]

\[
4N_{D,a}+2\lambda(a)-q
\ge5\lambda(2a)-1\ge4.
\tag{24}
\]

所以式 (21) 的每条分配链均非负。\(h=0\) 时使用已有 [左 Apéry 全为 primitive 的证明](additive-cover-budget.md#左-apéry-全为-primitive-的区域)；\(e\le3\) 使用已有 [低嵌入维数证明](modular-proof.md#嵌入维数至多三的-wilf-推论)，普通半群与 \(\mathbb N\) 已单独处理。定理 1 证毕。

## 两个预设例与证据边界

以下两个输入在任何程序运行前均已纸面确定，分别检查真正的多轴左右分支和共享左顶的两种分配。它们不是参数搜索结果，也不用于代替定理 1 的一般证明。

第一例为

\[
S=\langle14,15,27,106\rangle,
\quad A=(0,15,30,45,60,75,90,105,106,121,108,81,54,27)
\tag{25}
\]

其中 Apéry 集按模 \(14\) 的剩余类排列。在 \(T=\langle14,15,27\rangle\) 中，\(15+27=3\cdot14\)，所以混合表示可约化为一条纯轴加 \(14\) 的倍数；余数 \(r\) 的最小值是 \(\min(15r,27(14-r))\)。加入 \(106\) 只将余数八、九的最小代表分别降到 \(106\)、\(106+15=121\)：所有候选不超过 \(121<2\cdot106\)，用一次 \(106\) 后只需检查小于等于十五的余量。

由此 \(c=108\)，四个生成元都 primitive，\(p=e=4,R_P=0\)。左分解值是十五轴的二至七倍与二十七轴的二至三倍，\(h=8\)；右 Apéry 分解值为 \(108=4\cdot27\) 与 \(121=15+106\)，后者优先计入二项表示。不同左 primitive 的唯一小于 conductor 的和是 \(15+27=42\)，它可减去 \(14\)，不在 Apéry 中。

链计数给出 \(q=8,N_P=14,N_D=27,n=49,W=88\)。本例满足 \(R_P<h\)、\(e<m/2\)，也不满足单一 primitive 倍数链条件；但其完整 Apéry 支撑图是森林，故本文不把它宣称为与全部既有运输定理严格不交的例子。

第二例为

\[
S=\langle10,12,18,41,43,45,47,49\rangle,
\quad A=(0,41,12,43,24,45,36,47,18,49).
\tag{26}
\]

偶数基点由 \(12+18=3\cdot10\) 及纯轴最小值核对；五个奇数基点减去十后均为小于四十一的奇数缺口。因此所列集合确为 Apéry 集，\(c=40\)。三个偶数生成元均小于二十，五个奇数生成元的任何使用另一奇数生成元的正分解至少为五十一，故全部八个生成元都 primitive。

这里 \(p=3,R_P=5,Z=\{24,36\}\)，且共享左顶满足

\[
36=3\cdot12=2\cdot18.
\]

把它归于十二轴，得到 \((h_{12},h_{18})=(2,0)\)；归于十八轴，则得到 \((1,1)\)。两种分配都只计一次 \(\lambda(36)\)。全部右 Apéry 元素都是 primitive，所以两种分配中的 \(\varepsilon\) 都为零。直接有 \(n=13,W=64\)。此例专门核对共享末点与空链，不声称它处于此前未覆盖的密度区域。

[固定核验脚本](additive-capacity-check.py) 仅重建这两个预设半群，使用剩余最短路及独立整数闭包检查 Apéry、实际 conductor 和最小生成元，完整列举所用 Apéry 元素的全部 primitive 分解，并检查第二例两种共享顶归属。脚本同时核对式 (5)–(7)、(16)、(19)–(24)；没有把一份选定分解当成全部表示。正式运行记录见 [核验 JSON](additive-capacity-verification.json)。

本批仅作一次正式数学运行，两个输入及预设归属均通过，CPU 时间为 \(0.001034\) 秒，软限制九秒、硬限制十秒。第一例的 \(\Omega=142\)、强制跨轴 PD 权为 \(112\)，式 (21) 给下界 \(62\)，逐轴简化给下界 \(20\)；第二例两种归属的 \(N_D\) 都是 \(3\)，式 (21) 分别给 \(10\) 与 \(16\)，逐轴简化分别给 \(8\) 与 \(13\)。这些固定核验不检验一般交换森林证明，后者仍须独立纸面复核。

一般的交换森林总容量、非 Apéry 对权与式 (8) 中的缺额之间仍缺少普遍比较。条件 (11) 以外，左混合二元和会使大量跨轴 PD 和继续留在 Apéry 中，式 (16) 的强制保留便不再有效；不能把多轴定理直接外推到这些情况。普通 Wilf 通过也没有支付附加 PF 树误差。
