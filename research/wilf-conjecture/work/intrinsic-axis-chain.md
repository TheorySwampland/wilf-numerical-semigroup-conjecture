# 实际轴链与多表达修正

记录日期：2026-09-06。本批先完整重读 [探索入口](../ENTRY.md)，再按 Markdown 技能整理纸面推导。本文从 [完整增强下界的真实障碍](cubic-relation-obstruction.md) 继续研究未计入的非 Apéry PD 权，并把它放到与 [轴进位](axis-carry-bound.md) 相同的实际链域中。作者与唯一理论子任务分别核验了主要恒等式；这属于参与构造后的交叉核验，不能替代成稿后的独立全文审查。

主结果是一份不需要选择 canonical 表达的实际轴链恒等式 \(W=K_{\rm int}-Z_{\rm int}+X_{\rm int}\)。其中 \(Z_{\rm int}\) 允许为负。同一个 Apéry 值若有不同的 primitive 表达，会使其轴需求相对任意选定表达至少降低二。由实际链顶高度和每个值各自的最小支撑得到一般 Wilf 充分条件

\[
C_{\rm int}+2D_{\rm mult}\ge J_{\min}.
\]

这里 \(D_{\rm mult}\) 计实际多表达值，而不是表达对数；\(J_{\min}\) 不要求各值的最小支撑表达组成同一截面。\(C_{\rm int}\) 必须使用实际链，不能把这份修正直接加到旧 canonical 容量上。原 \(J_{\rm ax}(B)\) 版本是较强前提下的直接推论。

附后的关系账本精确记录非 Apéry PD 的链顶位置、目标列中的嵌套尾段及每个关系环的固定质量。它保留了内部链下降与原 primitive 列的扣项，没有把关系商当成可以重复使用的供给。本文未证明新充分条件普遍成立，也未证明其在全部旧充分条件之外提供了新覆盖。一般 Wilf 猜想仍未解决。本文作者与唯一理论子任务均没有运行数学程序、扫描参数、联网或操作 Git；本路线只新增本文，这一执行记录不泛指整个第二十三批。

## 实际列与符号

设 \(S\subseteq\mathbb N_0\) 为数值半群，最小生成元为

\[
P=\{m,p_1,\ldots,p_d\},\qquad d=e-1,
\]

其中 \(m\) 为 multiplicity，全部 \(p_i>m\)。记

\[
A=\operatorname{Ap}(S,m),\qquad
M=\max A=c+m-1,\qquad n=|S\cap[0,c)|,\qquad W=en-c.
\]

对 \(v\in A\)，定义实际列长与目标余数

\[
\lambda(v)
=\left\lceil\frac{c-v}{m}\right\rceil
=\left\lfloor\frac{M-v}{m}\right\rfloor\ge0,
\qquad
r_v=[M-v]_m\in\{0,\ldots,m-1\}.
\tag{1}
\]

\([\,\cdot\,]_m\) 始终表示模 \(m\) 的最小非负剩余。每个剩余类中的半群元素恰为其 Apéry 代表加上非负倍数 \(m\)，所以

\[
n=\sum_{v\in A}\lambda(v).
\]

若 \(v=r+km\)、\(0\le r<m\)，该类的缺口恰为 \(r,r+m,\ldots,r+(k-1)m\)，其中 \(r=0\) 时 \(k=0\)。故 genus 满足

\[
g=\sum_{v\in A}\left\lfloor\frac vm\right\rfloor=c-n.
\tag{2}
\]

全文使用 \(K_{\rm int},Z_{\rm int},X_{\rm int}\) 表示实际链的量，\(K_{\rm can},Z_{\rm can},X_{\rm can}\) 表示某一固定 canonical 截面的量。旧非 Apéry 对池的 \(\mathcal G_{\rm bad}\) 则在后文另行定义，不能与 \(Z_{\rm int}\) 混用。一般恒等式包含右侧 primitive；只有附后的 PD 对池仍使用旧定义中的左根。

## 不选择表达的实际轴链

固定方向 \(i\)，定义

\[
\nu_i(v)=\max\{j\ge0:v-jp_i\in S\},\qquad v\in A.
\tag{3}
\]

该最大值有限，且 \(j=0\) 总可取。若 \(v-jp_i\in S\)，则此差也在 \(A\)：否则差减去 \(m\) 仍在 \(S\)，加回 \(jp_i\) 会使 \(v-m\in S\)，矛盾。

因此，按实际加法 \(v\mapsto v+p_i\)，集合 \(A\) 唯一分成极大链

\[
\mathcal C=\{u,u+p_i,\ldots,u+\ell p_i\},
\quad
u-p_i\notin S,\quad
u+(\ell+1)p_i\notin A.
\tag{4}
\]

中间不会有空点，因为末点属于 Apéry 就强制全部因子属于 Apéry。每个 \(v\) 的起点是 \(v-\nu_i(v)p_i\)，所以这些链互不相交并覆盖 \(A\)，而

\[
\nu_i(u+jp_i)=j\qquad(0\le j\le\ell).
\]

记该链的点数为 \(L=\ell+1\)，顶部为 \(t=u+\ell p_i\)，并记 \(T_i(v)=t\) 对链中全部 \(v\) 成立。允许 \(\ell=0\)，即 \(L=1\) 的单点链；不存在将这些单点链删去的约定。

定义每轴的链顶容量、整数商与进位数

\[
\begin{aligned}
K_{{\rm int},i}
&=\sum_{\mathcal C}L_{\mathcal C}\lambda(t_{\mathcal C})
=\sum_{v\in A}\lambda(T_i(v)),\\
F_i
&=\sum_{v\in A}
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,\\
X_{{\rm int},i}
&=\sum_{v\in A}
\mathbf1_{\{r_{T_i(v)}+[\nu_i(v)p_i]_m\ge m\}}.
\end{aligned}
\tag{5}
\]

三者都非负。再定义

\[
\begin{aligned}
K_{\rm int}&=\sum_{i=1}^dK_{{\rm int},i},
&X_{\rm int}&=\sum_{i=1}^dX_{{\rm int},i},\\
z_{\rm int}(v)
&=\left\lfloor\frac vm\right\rfloor
-\sum_{i=1}^d\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,
&Z_{\rm int}&=\sum_{v\in A}z_{\rm int}(v).
\end{aligned}
\tag{6}
\]

这里特意用小写 \(z_{\rm int}(v)\) 表示逐值需求。它和总量 \(Z_{\rm int}\) 都可能为负。

### 实际链反射

**定理 1。** 每个方向都有

\[
\boxed{n=K_{{\rm int},i}+F_i+X_{{\rm int},i}.}
\tag{7}
\]

因而全部实际轴共同满足

\[
\boxed{W=K_{\rm int}-Z_{\rm int}+X_{\rm int}.}
\tag{8}
\]

**证明。** 在式 (4) 的链内反射

\[
v=u+jp_i\longmapsto v^*=t-jp_i.
\]

这是该链的置换，而

\[
M-v^*=(M-t)+jp_i
=m\lambda(t)+r_t+jp_i.
\]

取除以 \(m\) 的整数商，得到

\[
\lambda(v^*)
=\lambda(t)
+\left\lfloor\frac{jp_i}{m}\right\rfloor
+\mathbf1_{\{r_t+[jp_i]_m\ge m\}}.
\tag{9}
\]

最后一项只处理两个 \([0,m-1]\) 余数的和，所以确实是零一量。链内求和，再对全部实际链求和，左边为 \(\sum_A\lambda=n\)，右边正是式 (7)。

对全部 \(d\) 个方向求和可得

\[
K_{\rm int}=dn-\sum_iF_i-X_{\rm int}.
\]

另一方面，式 (2)、(6) 给出 \(Z_{\rm int}=g-\sum_iF_i\)。于是

\[
K_{\rm int}-Z_{\rm int}+X_{\rm int}
=dn-g=(d+1)n-c=W.
\]

证毕。

实际链反射直接在原 \(m\) 个 Apéry 值上置换，没有给链或截断配置新模数。式 (8) 不要求这些实际链同时来自某份表达向量；不同方向的最大可减次数可以由不同表达实现。

## 与 canonical 容量的精确比较

为比较旧预算，现在另选任意一份加法兼容的 canonical 表达

\[
\alpha(v)\in\mathbb N_0^d,\qquad
v=\sum_i\alpha_i(v)p_i,
\]

其像 \(B=\{\alpha(v):v\in A\}\) 是同一份完整下闭集。这样的截面及其下闭性沿用 [Apéry 路线](apery-route.md)。后面的比较对每一份满足此前提的固定截面成立，不要求 \(\alpha(v)\) 同时实现全部 \(\nu_i(v)\)。

令

\[
b_B(\alpha)
=\sum_{i:\alpha+e_i\notin B}(\alpha_i+1),
\qquad
K_{\rm can}=\sum_{v\in A}b_B(\alpha(v))\lambda(v).
\]

在 canonical 的第 \(i\) 条完整纤维中，记顶部所对应的实际值为 \(T_i^{\rm can}(v)\)。旧轴量可写为

\[
\begin{aligned}
\zeta_{\rm can}(v)
&=\left\lfloor
\frac{\sum_i[\alpha_i(v)p_i]_m}{m}
\right\rfloor,\\
Z_{\rm can}&=\sum_{v\in A}\zeta_{\rm can}(v),\\
X_{\rm can}
&=\sum_{i,v}
\mathbf1_{\{r_{T_i^{\rm can}(v)}+[\alpha_i(v)p_i]_m\ge m\}}.
\end{aligned}
\tag{10}
\]

对这些 canonical 纤维应用式 (9) 的同一反射证明，即恢复 \(W=K_{\rm can}-Z_{\rm can}+X_{\rm can}\)。这与 [轴进位恒等式](axis-carry-bound.md) 相同；没有把其逐点分配与实际链分配混用。

### 多表达的整数修正

由式 (3)，每个坐标都有 \(\nu_i(v)\ge\alpha_i(v)\)。定义

\[
\begin{aligned}
a_{\rm mult}(v)
&=\sum_i\left(
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor
-\left\lfloor\frac{\alpha_i(v)p_i}{m}\right\rfloor
\right)\ge0,\\
A_{\rm mult}&=\sum_{v\in A}a_{\rm mult}(v).
\end{aligned}
\tag{11}
\]

因 \(v=\sum_i\alpha_i(v)p_i\)，有

\[
\left\lfloor\frac vm\right\rfloor
-\sum_i\left\lfloor\frac{\alpha_i(v)p_i}{m}\right\rfloor
=\zeta_{\rm can}(v).
\]

从而逐值及全局都准确满足

\[
\boxed{
z_{\rm int}(v)=\zeta_{\rm can}(v)-a_{\rm mult}(v),
\qquad
Z_{\rm int}=Z_{\rm can}-A_{\rm mult}.
}
\tag{12}
\]

例如，旧 [轴进位记录](axis-carry-bound.md) 中的 \(S=\langle7,8,9,10\rangle\) 有 Apéry 值 \(18=2\cdot9=8+10\)。选 \(\alpha(18)=(0,2,0)\) 时，三个实际最大可减次数为 \(\nu(18)=(1,2,1)\)，它们并不是同一份表达。这里

\[
\zeta_{\rm can}(18)=0,\qquad
a_{\rm mult}(18)=(1+2+1)-2=2,\qquad
z_{\rm int}(18)=-2.
\]

这个已有例子只用于说明负需求与坐标最大值的含义，不作为新 Wilf 覆盖。

### 零商关系与链收缩

对固定方向 \(i\)，令 \(\tau_i(v)\) 为 \(v+p_i\) 的 Apéry 剩余代表，并写

\[
v+p_i=\tau_i(v)+\delta_i(v)m,\qquad \delta_i(v)\ge0.
\tag{13}
\]

\(\tau_i\) 是 \(A\) 上的置换，因为它在完整剩余系上就是加 \([p_i]_m\)。\(\delta_i(v)=0\) 当且仅当 \(v+p_i\in A\)。

若 canonical 的边 \(\alpha(v)\to\alpha(v)+e_i\) 缺失，则目标表达必有

\[
\alpha_i(\tau_i(v))=0.
\tag{14}
\]

事实上，若该坐标为正，canonical 下闭性使 \(\alpha(\tau_i(v))-e_i\) 对应一个 Apéry 值。当 \(\delta_i(v)>0\) 时，此值是 \(v-\delta_i(v)m\in S\)，违反 \(v\in A\)；当 \(\delta_i(v)=0\) 时，该值是 \(v\)，canonical 唯一选择又迫使 \(\alpha(\tau_i(v))=\alpha(v)+e_i\)，也矛盾。

因此，canonical 的每条纤维本身是某条实际链中的连续一段。相邻两段由恰好一条 \(\delta=0\) 的缺边连接；收缩全部零商边，恰得到式 (4) 的实际链。零商边可能来自同一 Apéry 值的不同表达，不能与真正离开 Apéry 的正商边混为一类。

设某条实际链按顺序分为 \(r\) 个 canonical 段，点数为 \(L_1,\ldots,L_r\)，段顶列长为 \(H_1,\ldots,H_r\)。每段的 canonical 第 \(i\) 坐标从零开始，故其段顶边界重数 \(\alpha_i+1\) 正好等于该段点数。因为实际值递增，\(H_1\ge\cdots\ge H_r\)。该链在旧 \(K_{\rm can}\) 与新 \(K_{\rm int}\) 之间的准确差额是

\[
\begin{aligned}
E_{\mathcal C}
&=\sum_{j=1}^rL_j(H_j-H_r)\\
&=\sum_{j=1}^{r-1}(L_1+\cdots+L_j)(H_j-H_{j+1})
\ge0.
\end{aligned}
\tag{15}
\]

对各轴的全部实际链求和，得到

\[
E_{\rm zero}:=K_{\rm can}-K_{\rm int}\ge0.
\]

结合两份精确 Wilf 恒等式与式 (12)，还有

\[
\boxed{
E_{\rm zero}=A_{\rm mult}+X_{\rm int}-X_{\rm can}.
}
\tag{16}
\]

这三项不是三份独立信用。\(E_{\rm zero}\) 是收缩后减少的链顶容量，\(A_{\rm mult}\) 是需求侧的整数修正，两种进位总数的差把它们精确接合；特别是 \(X_{\rm int}-X_{\rm can}\) 本身不预设非负。后文只在式 (8) 的同一实际链账本内使用 \(A_{\rm mult}\)。

## 不同表达至少降低二单位需求

先设 \(S\ne\mathbb N_0\)，从而 \(d\ge1\)，并令

\[
\mu=\min_i\left\lfloor\frac{p_i}{m}\right\rfloor\ge1.
\tag{17}
\]

一个实际 Apéry 值的表达是其在全部最小生成元中的 primitive 表达；这样的表达不含 \(m\)，否则该值减去 \(m\) 仍在 \(S\)。记

\[
D_{\rm mult}
=\#\{v\in A:v\text{ 有至少两份不同的 primitive 表达}\},
\]

\[
s_{\rm can}(v)=|\operatorname{supp}\alpha(v)|,\qquad
J_{\rm ax}(B)=\sum_{v\in A}(s_{\rm can}(v)-1)_+.
\tag{18}
\]

这里 \(D_{\rm mult}\) 每个实际值只计一次；不按表达数、表达对数或关系数重复计入。

**引理 2。** 若 \(v\) 有两份不同的 primitive 表达，则

\[
\boxed{a_{\rm mult}(v)\ge2\mu\ge2.}
\tag{19}
\]

**证明。** 取固定 canonical 表达 \(\alpha\) 和另一份表达 \(\beta\ne\alpha\)，令

\[
r_i=(\beta_i-\alpha_i)_+,\qquad
s_i=(\alpha_i-\beta_i)_+.
\]

消去公共因子后，

\[
\sum_i r_i p_i=\sum_i s_i p_i,
\qquad
\operatorname{supp}r\cap\operatorname{supp}s=\varnothing.
\]

两侧都非零。如果 \(\sum_i r_i=1\)，则左侧是某一个 primitive。右侧只有一项时会使两个不同最小生成元相等；右侧至少两项时会非平凡分解该 primitive。两者都不可能，所以 \(\sum_i r_i\ge2\)。

每个 \(\nu_i(v)\) 都至少为 \(\max(\alpha_i,\beta_i)\)，故 \(\nu_i-\alpha_i\ge r_i\)。对非负整数 \(a,h\) 有

\[
\left\lfloor\frac{(a+h)p_i}{m}\right\rfloor
-\left\lfloor\frac{ap_i}{m}\right\rfloor
\ge h\left\lfloor\frac{p_i}{m}\right\rfloor.
\]

逐坐标应用此式可得

\[
a_{\rm mult}(v)
\ge\sum_i r_i\left\lfloor\frac{p_i}{m}\right\rfloor
\ge2\mu.
\]

证毕。

对于非零值，\(\zeta_{\rm can}(v)\le s_{\rm can}(v)-1\)，因为最多有 \(s_{\rm can}(v)\) 个严格小于 \(m\) 的非零坐标余数。因此式 (12)、(19) 给出

\[
\boxed{
v\text{ 多表达}
\quad\Longrightarrow\quad
z_{\rm int}(v)
\le s_{\rm can}(v)-1-2\mu
\le s_{\rm can}(v)-3.
}
\tag{20}
\]

特别地，canonical 支撑至多三个的多表达值不能产生正的实际轴需求。当 \(e\le4\) 时，所有 canonical 支撑都至多三个，所以 \(z_{\rm int}(v)>0\) 的值必有唯一表达。这是需求的来源限制，不是说这些唯一表达值的总需求已经得到支付。

对全部值求和则有

\[
\boxed{
Z_{\rm int}\le J_{\rm ax}(B)-2\mu D_{\rm mult}
\le J_{\rm ax}(B)-2D_{\rm mult}.
}
\tag{21}
\]

没有多表达值时，此式仍成立。原点与 primitive 都没有第二份表达，因此不出现 \(s_{\rm can}=0\) 或右 primitive 的例外。

### 最小支撑的内禀需求

式 (12) 的逐值整数运算及引理 2 的取消论证，都只使用所选向量确实表达 \(v\)，不需要不同值的选择相容。因此可以对每个 \(v\) 独立选择支撑最小的表达 \(\alpha_{\min}(v)\)，而不要求这些向量组成下闭集。

记全部 primitive 表达中的最小支撑大小为 \(s_{\min}(v)\)，其中 \(s_{\min}(0)=0\)，并定义

\[
J_{\min}=\sum_{v\in A}(s_{\min}(v)-1)_+.
\]

表达集有限，所以最小值达到。显然，对每份固定 canonical 截面都有 \(J_{\min}\le J_{\rm ax}(B)\)。以这次独立选择定义

\[
\begin{aligned}
\zeta_{\min}(v)
&=\left\lfloor
\frac{\sum_i[\alpha_{\min,i}(v)p_i]_m}{m}
\right\rfloor,\\
a_{\min}(v)
&=\sum_i\left(
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor
-\left\lfloor\frac{\alpha_{\min,i}(v)p_i}{m}\right\rfloor
\right),\\
Z_{\min}&=\sum_v\zeta_{\min}(v),\qquad
A_{\min}=\sum_va_{\min}(v).
\end{aligned}
\]

相同的逐值推导给出

\[
\boxed{
z_{\rm int}(v)=\zeta_{\min}(v)-a_{\min}(v),
\qquad Z_{\rm int}=Z_{\min}-A_{\min}.
}
\tag{21a}
\]

没有为这份不要求相容的逐值选择定义纤维、边界或 \(K\)。所用链始终是式 (4) 的实际链。

引理 2 对这次选择仍然成立，而 \(\zeta_{\min}(v)\le(s_{\min}(v)-1)_+\)。因此

\[
\boxed{
\begin{aligned}
z_{\rm int}(v)
&\le(s_{\min}(v)-1)_+
-2\mu\,\mathbf1_{\{v\text{ 多表达}\}},\\
Z_{\rm int}
&\le J_{\min}-2\mu D_{\rm mult}
\le J_{\min}-2D_{\rm mult}.
\end{aligned}
}
\tag{21b}
\]

**推论。** 若每个非零唯一表达的 Apéry 值都是某个 primitive 的纯幂，而每个多表达值都有 \(s_{\min}(v)\le2\mu+1\)，则 \(Z_{\rm int}\le0\)，从而 Wilf 成立。

唯一表达的纯幂值满足 \(\nu=\alpha\) 及 \(\zeta_\alpha=0\)，故其实际需求恰为零；多表达值由式 (21b) 给出非正需求，原点也给零。再用式 (8) 中的 \(K_{\rm int},X_{\rm int}\ge0\) 即得结论。特别地，多表达值的最小支撑至多三个已经足够；当 \(e\le4\) 时这一支撑条件自动成立，但“每个非零唯一表达值均为纯幂”的前提仍须保留。此处纯幂允许指数一，包含 primitive 本身。

## 实际高度与一般充分条件

为提取不依赖取整的链顶容量，定义实际 Apéry 高度

\[
h_A(v)
=\max\left\{
|\gamma|:
w\in A,\quad
w-v=\sum_i\gamma_i p_i,\quad
\gamma\in\mathbb N_0^d
\right\}.
\tag{22}
\]

允许 \(w=v,\gamma=0\)。若 \(w-v\in S\)，其任何 primitive 表达都不含 \(m\)：否则 \(w-m=v+(w-v-m)\in S\)，违背 \(w\in A\)。所以式 (22) 也等于对全部 \(w-v\in S\) 的实际 primitive 表达取最大项数。

候选 \(w\) 有限，每个非负差的表达数与长度也有限，故最大值达到。取达到最大值的表达，由 \(p_i\ge m+1\) 得

\[
M-v\ge w-v\ge h_A(v)(m+1),
\qquad
\lambda(v)\ge h_A(v).
\tag{23}
\]

定义

\[
\boxed{
C_{\rm int}
=\sum_{i=1}^d\sum_{\mathcal C}
L_{\mathcal C}h_A(t_{\mathcal C})
\le K_{\rm int}.
}
\tag{24}
\]

\(h_A\) 允许全部实际 Apéry 延伸，不要求延伸后的表达继续落在某一份 canonical 坐标上。这也正是它与旧 \(h_B\) 的定义区别。

**定理 3。** 无需选择 canonical 截面，实际半群都有

\[
\boxed{
W\ge K_{\rm int}+X_{\rm int}
-J_{\min}+2D_{\rm mult}
\ge C_{\rm int}-J_{\min}+2D_{\rm mult}.
}
\tag{25}
\]

因此，任一条件

\[
\boxed{
K_{\rm int}+X_{\rm int}+2D_{\rm mult}\ge J_{\min},
}
\]

\[
\boxed{
C_{\rm int}+2D_{\rm mult}\ge J_{\min}
}
\tag{26}
\]

都足以推出 Wilf。对 \(S\ne\mathbb N_0\)，两处 \(2D_{\rm mult}\) 还可以同时替换为 \(2\mu D_{\rm mult}\)。若改用任何固定 canonical 截面的 \(J_{\rm ax}(B)\)，由于 \(J_{\min}\le J_{\rm ax}(B)\)，得到较强前提下的相应充分条件；例如 \(C_{\rm int}+2D_{\rm mult}\ge J_{\rm ax}(B)\) 也足够。

**证明。** 将式 (21b) 代入式 (8)，再用 \(X_{\rm int}\ge0\) 与式 (24) 即得。更精确的同域账本是

\[
\begin{aligned}
W={}&(C_{\rm int}-J_{\min})
+(K_{\rm int}-C_{\rm int})\\
&+(J_{\min}-Z_{\min})
+A_{\min}+X_{\rm int}.
\end{aligned}
\tag{27}
\]

除第一个括号外，所有显示项都非负。式 (19) 在这里恰好使用一次。证毕。

这不是在旧 \(K_{\rm can}\)、旧分量根或旧 \(\mathcal G\) 之上再加二倍多表达值数。式 (16) 已说明改为实际链时的容量变化，式 (27) 则完整使用同一份实际链与最小支撑选择。\(A_{\min}\) 与某份 canonical 选择的 \(A_{\rm mult}\) 也不是两份可以相加的信用。

### 右轴与平凡端点

若 \(p_i\ge c\) 为右 primitive，则任何正 Apéry 值 \(v\) 都有 \(v+p_i\ge c+m>M\)。该轴唯一的非单点链是 \(\{0,p_i\}\)，其余点各自为单点链。因此，令 \(q=\lceil c/m\rceil=\lambda(0)\)，有

\[
K_{{\rm int},i}=n-q,\qquad
F_i+X_{{\rm int},i}=q.
\tag{28}
\]

第二式也直接来自该二点链的反射：\(F_i=\lfloor p_i/m\rfloor\)，剩余的零一进位正好是 \(q-\lfloor p_i/m\rfloor\)。右轴不得从式 (7)、(8)、(24) 的求和域删去；虽然 \(h_A(p_i)=0\)，其余单点链仍可能有正高度。

对 \(m\ge2\) 的普通半群 \(S=\{0\}\cup[m,\infty)\)，有 \(n=q=1\)，全部非零 Apéry 值都是 primitive。所有实际链顶高度为零，且

\[
K_{\rm int}=X_{\rm int}=Z_{\rm int}
=C_{\rm int}=D_{\rm mult}=J_{\min}=J_{\rm ax}=0.
\]

若 \(S=\mathbb N_0\)，则 \(m=1,d=0,A=\{0\},M=c=n=0\)。全部轴和为空，式 (8)、(25)、(26) 仍给 \(W=0\)；不在此情形定义式 (17) 的 \(\mu\)。

## 非 Apéry PD 的同域关系账本

本节为连接旧对池，先设 \(c>m\)。令

\[
P_L^*=(P\cap[0,c))\setminus\{m\},\qquad
k=|P_L^*|,\qquad
\mathcal Z_L=(A\cap[1,c))\setminus P.
\]

\(\mathcal Z_L\) 是旧加法预算中的左 composite 集，使用新字母以免与 \(Z_{\rm int}\) 混淆。对 \(z\in\mathcal Z_L\) 定义全部实际支持、允许邻域和共同邻域

\[
\begin{aligned}
\operatorname{Supp}(z)&=\{a\in P_L^*:z-a\in S\},\\
N_A(a)&=\{b\in P_L^*:a+b\in A\cap[1,c)\},\\
C_z&=\bigcap_{a\in\operatorname{Supp}(z)}N_A(a).
\end{aligned}
\]

允许检查对角 \(a=b\)。旧强制集合为

\[
\mathcal F=\{(a,z)\in P_L^*\times\mathcal Z_L:a\notin C_z\},
\]

而未强制非 Apéry PD 的索引集为

\[
\mathcal E
=\{(a,z)\in P_L^*\times\mathcal Z_L:
a\in C_z,\ a+z\notin A\}.
\tag{29}
\]

对 \((a,z)\in\mathcal E\)，记

\[
\gamma_{a,z}
=\frac1{|\operatorname{Supp}(z)\cup\{a\}|},
\qquad
k_w=\left\lceil\frac{2c-w}{m}\right\rceil.
\]

旧精确未计权中的这一部分是

\[
\boxed{
\mathcal G_{\rm bad}
=\sum_{(a,z)\in\mathcal E}\gamma_{a,z}k_{a+z}.
}
\tag{30}
\]

它就是 [联合容量](neighbor-root-capacity.md) 中的 \((1-\theta)k_w\) 部分。旧 \(\mathcal G\) 一般还包含 Apéry 交换图的秩余隙 \(\mathcal G_A\)，不能在一般半群中把二者视为相等。本节没有为 \(\mathcal G_A\) 重新发放容量。

### 链顶与目标缺根

每个 \((a,z)\in\mathcal E\) 都有 \(z+a\notin A\)，所以 \(z\) 恰是其实际 \(a\)-链的顶部。同一实际 PD 对只对应一个链顶和一个方向，故这个定位不因 \(z\) 有多份表达而重复。

将其和值正规化为

\[
w=z+a=v+\delta m,\qquad v\in A,\qquad \delta\ge1.
\tag{31}
\]

则有更强的缺根结论

\[
\boxed{v-a=z-\delta m\notin S.}
\tag{32}
\]

否则加上 \((\delta-1)m\) 会使 \(z-m\in S\)，违背 \(z\in A\)。所以 \(a\) 不出现在 \(v\) 的任何实际 primitive 表达中；这比仅断言某份 canonical 目标的第 \(a\) 坐标为零更强。

固定目标 \(v\) 与根 \(a\) 时，源 \(z\) 的模 \(m\) 剩余唯一，因此至多有一个实际 PD 入流。不同根仍可能流入同一个目标，这一点不能省略。

### 目标列中的嵌套尾

对每个有未强制非 Apéry PD 的实际和值 \(w\)，记其 Apéry 代表为 \(v(w)\)，正商为 \(\delta_w\)，并合并同和值的权

\[
\mu_w
=\sum_{\substack{(a,z)\in\mathcal E\\a+z=w}}\gamma_{a,z}.
\]

由式 (31) 精确有

\[
k_w=k_{v(w)}-\delta_w.
\]

每个这样的 \(k_w\ge1\)，因为 \(a,z<c\)。因此它等于目标实际列中整数指标

\[
\delta_w\le j\le k_{v(w)}-1
\]

的个数。定义该列各层的总负荷

\[
L_v(j)=
\sum_{\substack{w:v(w)=v\\\delta_w\le j}}\mu_w.
\]

得到完全按实际目标与层数去重的需求式

\[
\boxed{
\mathcal G_{\rm bad}
=\sum_{v\in A}\sum_{j=1}^{k_v-1}L_v(j).
}
\tag{33}
\]

空指标范围按零计。同一目标的各区间 \([\delta_w,k_v-1]\) 彼此嵌套，并非互不相交。由式 (32) 和每轴至多一个入流，

\[
0\le L_v(j)
\le k-|\{a\in P_L^*:v-a\in S\}|.
\tag{34}
\]

这里只得到根数界，未得到 \(L_v(j)\le1\)。式 (33) 也不是说这些目标层都是尚未使用的左元素容量：它们对应 \(v+jm<2c\)，可能位于 conductor 右侧。关系商 \(\delta_w\) 减去的是各自尾段的底部层，重叠尾段的这些删除不能再次当成独立供给。

## 关系环的固定质量与扣项

固定左 primitive \(a\in P_L^*\)。在完整 Apéry 集上的置换 \(\tau_a\) 是模 \(m\) 加 \(a\)。把每条实际 \(a\)-链的内部边收缩，得到实际链之间的置换：链顶 \(z\) 的目标 \(\tau_a(z)\) 是另一条实际链的起点。

事实上，式 (32) 对每个实际链顶成立，不要求它是 PD 或未强制；所以目标无法再减去 \(a\)，确为链起点。不同链顶的目标由 \(\tau_a\) 的单射性保证不同，链顶数与链起点数相同，因此该对应是双射。

令 \(g_a=\gcd(m,a)\)。原模平移置换恰有 \(g_a\) 个环，每环有 \(m/g_a\) 个剩余。实际内部边都严格增加实际数值，不可能单独形成环；收缩保留原环数。于是每个关系环可依序写为

\[
x_j+L_j a=x_{j+1}+\delta_jm,\qquad
\delta_j\ge1,
\]

其中 \(x_j\) 是实际链起点，\(L_j\) 为点数，下标按该环循环。它准确满足

\[
\boxed{
\sum_jL_j=\frac m{g_a},\qquad
\sum_j\delta_j=\frac a{g_a}.
}
\tag{35}
\]

第一式是收缩前的环长；第二式也可把关系逐条相加、消去所有起点后直接得到。

### 每个环的精确供需式

令第 \(j\) 条链的顶部为 \(z_j=x_j+(L_j-1)a\)，并记

\[
u_j=\lambda(x_j),\qquad
v_j=\lambda(z_j),\qquad
D_j=u_j-v_j\ge0.
\]

只在 \((a,z_j)\in\mathcal E\) 时令 \(\gamma_j=\gamma_{a,z_j}\)，其他情形均令 \(\gamma_j=0\)，并记 \(\Gamma=\sum_j\gamma_j\)。因此 PP、已强制 PD、Apéry PD 和右侧 composite 均不在这里领取 \(\mathcal G_{\rm bad}\)。

再令

\[
q=\left\lceil\frac cm\right\rceil,\qquad
\rho=qm-c,\qquad
\chi_\rho(v)=\mathbf1_{\{r_v<\rho\}}.
\]

\(\chi_\rho\) 是本节的尾窗指标，不是式 (5) 中实际轴进位的某一项。由 \(M-v=m\lambda(v)+r_v\) 可直接取整得到

\[
k_v=q+\lambda(v)-\chi_\rho(v).
\]

所以第 \(j\) 个实际链顶的和值满足

\[
k_{z_j+a}
=q+u_{j+1}-\chi_\rho(x_{j+1})-\delta_j.
\tag{36}
\]

设该环的链顶容量与未计需求为

\[
K_{\mathcal C}=\sum_jL_jv_j,\qquad
G_{\mathcal C}=\sum_j\gamma_jk_{z_j+a}.
\]

代入式 (36)，并将目标列的下标平移一次，得到

\[
\boxed{
\begin{aligned}
K_{\mathcal C}-G_{\mathcal C}
={}&\sum_j\left[
(L_j-\gamma_{j-1})u_j
+\gamma_j\bigl(\delta_j+\chi_\rho(x_{j+1})\bigr)
\right]\\
&-q\Gamma-\sum_jL_jD_j.
\end{aligned}
}
\tag{37}
\]

这只是有限和的精确改写：先以 \(v_j=u_j-D_j\) 展开 \(K_{\mathcal C}\)，再把 \(\sum_j\gamma_ju_{j+1}\) 改为 \(\sum_j\gamma_{j-1}u_j\)。因为 \(L_j\ge1\)、\(0\le\gamma_j\le1\)，第一行全部非负；但第二行的两份扣项同样必须保留。

也可直接用实际对权

\[
\varepsilon_j
=\lambda(a)+v_j-k_{z_j+a}\in\{0,1\}
\]

写出较短的等价形式

\[
\boxed{
K_{\mathcal C}-G_{\mathcal C}
=\sum_j(L_j-\gamma_j)v_j
-\lambda(a)\Gamma+\sum_j\gamma_j\varepsilon_j.
}
\tag{38}
\]

即使 \(\gamma_j=0\)，上面的取整定义仍有意义；这些行不给 \(G_{\mathcal C}\) 贡献。两式都没有自动给出非负性。

若一个已选 PP 的和值属于 Apéry，沿其任一端点对应的轴，这一步位于实际链内部，不会在链顶的 \(\gamma_j\) 中再次出现。其造成的列高下降仍在 \(D_j\) 中；若 PP 和值不在 Apéry，则 primitive 源也因不属于 \(\mathcal Z_L\) 而有 \(\gamma_j=0\)。式 (37) 因而没有把已付 PP 或内部链免费再分配。对左轴各环求和得到相应的 \(K_{\rm int}\) 部分与完整 \(\mathcal G_{\rm bad}\)；其余轴的容量仍保留在式 (8) 中。

### 无条件 \( \mathcal G\le K \) 仍然失败

已有 [十三剩余真实族](cubic-relation-obstruction.md)

\[
S_t=\langle13,13t+1,13t+3,13t+9\rangle,\qquad t\ge2,
\]

具有唯一 Apéry 表达，故实际链与 canonical 纤维一致。该已核族给出

\[
K_{\rm int}=K_{\rm can}=21t+17,\qquad
\mathcal G=\mathcal G_{\rm bad}=\frac{71t+22}{3}.
\]

因此

\[
\boxed{
K_{\rm int}-\mathcal G
=\frac{29-8t}{3}<0\qquad(t\ge4).
}
\tag{39}
\]

它已经排除了不带其他基项的“把全部 \(\mathcal G\) 单独装进 \(K\)”候选，不需要另找负族。在该族的唯一表达中，全部混合点的逐轴余数和小于十三，因此 \(Z_{\rm int}=0\)；原 \(H=-2\) 等价于 \(X_{\rm int}=2\)。真实 \(W=K_{\rm int}+2=21t+19>0\)，仍由旧后继证书支付。

这项校准说明 \(\mathcal G\) 不是一份可以在已经使用的 \(K\) 之外自动追加的需求。式 (33)、(37) 给出精确关系与负荷接口，式 (8)、(27) 给出对应的完整实际链预算；连接这些式子时仍须保留同一份基项、内部下降和共享进位。

## 适用边界与审查

本批已证明：实际轴链恒等式不依赖 canonical 表达；零商关系收缩与整数修正的关系是精确的；每个多表达 Apéry 值至少降低二单位轴需求；式 (26) 是一般 Wilf 充分条件。右轴、单点链、零差高度、普通半群及 \(\mathbb N_0\) 均已纳入。

尚未证明的是：\(C_{\rm int}+2D_{\rm mult}\ge J_{\min}\) 或其保留真实商与进位的版本是否在全部半群上成立；式 (37) 中的正项是否能普遍支付两类扣项；目标列的加权负荷是否有比式 (34) 更强且足够的一般结构限制。本文也没有声称新充分条件严格扩大了全部旧 Wilf 覆盖。

作者与唯一理论子任务分别核验了实际链反射、与 canonical 预算的比较、关系环、至少二单位修正、实际高度及全部端点。最小支撑的内禀加强由负责人提出，作者与唯一理论子任务分别重建逐值证明。以上身份均为参与构造的交叉核验。全文完成后另交未参与推导者独立审查。本文作者及唯一理论子任务的数学程序、参数扫描、联网和 Git 操作均为零；本路线只新增本文件，这一记录不覆盖负责人或其他路线的执行。一般 Wilf 猜想仍未解决。
