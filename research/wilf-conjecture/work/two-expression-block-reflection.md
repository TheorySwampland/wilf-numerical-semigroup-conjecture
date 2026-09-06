# 二表达关系块的反射支付

记录日期：2026-09-07。第二十七批完整重读 [探索入口](../ENTRY.md)，从已归档的 [继承关系反射账本](mu-two-inherited-reflection.md) 出发，按同一真实二表达关系的全部继承点聚合。本文按 style-markdown 整理纯纸面证明，只新增本稿。

本文证明：四生成元半群的三个指定四次值若全部唯一表达，则每个完整二表达关系块的逐值反射量之和至少为一个正整数 \(C_{\mathcal B}\)。单个继承点仍可有负反射量。证明使用全部二表达值的真实分块、有限下闭偏移域、原最大 Apéry 值确定的残数，以及沿完整偏移纤维的准确进位求和；没有把不同关系的振幅相加。

主推导已由作者、唯一互补纸面任务及负责人分别重建。作者已完整自读全部四十五个编号式及未编号正文，结论为 PASS；成稿后的参与者全文交审与未参与者全文终审分别记录，不能以前述推导核对替代成稿审查。[三表达反射稿](three-expression-reflection.md) 给出的 \(\kappa\ge3\) 逐值支付已经完成 [未参与者全文终审](review-three-expression-reflection.md)。本文已完成 [未参与者独立全文终审](review-two-expression-block-reflection.md)，结论为 PASS；两稿的独立终审均已通过，本文末节式 (44) 的完整反射差支付已经确立。这一合并成立后，原 Wilf 账本中的跨界扣项仍未消失，一般 Wilf 猜想没有因此解决。

## 原实际量

设 \(S\) 恰有四个最小生成元，并固定

\[
P=\{m,p_1,p_2,p_3\},\qquad
A=\operatorname{Ap}(S,m),\qquad
\mathcal M=\max A=c+m-1,\qquad
n=|S\cap[0,c)|,\qquad W=4n-c.
\tag{1}
\]

\(m\) 是实际 multiplicity，全部 \(p_i>m\)，包括可能位于 conductor 右侧的 primitive。Apéry 集包含每个模 \(m\) 余类的唯一最小半群值。最大值公式来自：\(c-1\) 是 gap，故 \(c-1+m\in A\)；反过来任何 \(v\in A\) 都有 \(v-m\notin S\)，从而 \(v\le c+m-1\)。

以 \([x]_m\) 表示最小非负剩余，定义

\[
\lambda(v)=\left\lfloor\frac{\mathcal M-v}{m}\right\rfloor,\qquad
\tau(v)=[\mathcal M-v]_m,\qquad
p_i=mq_i+b_i,\qquad q_i\ge1,\quad 0<b_i<m.
\tag{2}
\]

非 \(m\) primitive 不可能是 \(m\) 的倍数，故余数严格非零。全文的 \(\lambda,\tau\) 始终使用同一个原 \(\mathcal M\) 和原 \(m\)；不会把块顶部设成新的最大值。

若 \(v=u+w\in A\)、\(u,w\in S\)，则 \(u,w\in A\)。否则某个因子减去 \(m\) 后仍在 \(S\)，将另一因子加回会否定 \(v\) 的 Apéry 最小性。Apéry 值的全部生成元表达也都不含 \(m\)。因此以下有限表达集使用全部表达：

\[
\begin{gathered}
\mathcal E(v)=\{\alpha\in\mathbb N_0^3:v=\alpha\cdot p\},\qquad
\kappa(v)=|\mathcal E(v)|,\qquad
\nu_i(v)=\max_{\alpha\in\mathcal E(v)}\alpha_i,\\
E(v)=\sum_i\nu_i(v)p_i-v,\qquad
U=\{v\in A:\kappa(v)=1\},\qquad D=A\setminus U.
\end{gathered}
\tag{3}
\]

实际偏序定义为 \(u\le_Sv\iff v-u\in S\)。唯一表达的因子仍唯一：若因子有另一表达，加回余因子便产生原值的另一表达。所以 \(U\) 下闭、\(D\) 上闭，表达数沿实际因子关系不下降。

对方向 \(i\)，将 \(A\) 分成极大实际轴链。每条链形如 \(x,x+p_i,\ldots,x+(L-1)p_i\)，且 \(x-p_i\notin S\)。因子性质排除链中的缺点。第 \(j\) 个点的 \(\nu_i=j\)，链上 \(U\) 是一个前缀，\(D\) 是一个后缀，允许为空。

对 \(v\in D\)，定义

\[
\delta_i(v)=\max\{j\in\mathbb N_0:v-jp_i\in D\},\qquad
r_i(v)=\nu_i(v)-\delta_i(v),\qquad
\varepsilon_i(v)=\mathbf1_{\{\tau(v)+b_i\ge m\}}.
\tag{4}
\]

减去 \(j e_i\) 将坐标至少为 \(j\) 的表达与 \(v-jp_i\) 的表达一一对应。因此 \(\delta_i\) 是按不同表达计数的第二大坐标值，相等数值不能先去重。它也是原 \(D\) 后缀的位置，\(r_i\) 则是同一原轴链的 \(U\) 前缀点数，在整条后缀上恒定。

保留原逐值分配：

\[
\begin{aligned}
a_\partial(v)
&=\sum_{i:r_i(v)>0}r_i(v)\bigl(\lambda(v-p_i)-\lambda(v)\bigr)
=\sum_i r_i(v)(q_i+\varepsilon_i(v)),\\
F_\delta(v)&=\sum_i\left\lfloor\frac{\delta_i(v)p_i}{m}\right\rfloor,\qquad
R_b(v)=\sum_i r_i(v)b_i,\qquad \Delta(v)=E(v)-R_b(v),\\
H_\partial(v)&=a_\partial(v)+F_\delta(v)-\left\lfloor\frac vm\right\rfloor.
\end{aligned}
\tag{5}
\]

当 \(r_i>0\)，前驱 \(v-p_i\) 确实在原 Apéry 集；零项不要求一个不存在的前驱。由 \(v=\sum_i(\delta_i+r_i)p_i-E\)，分离每个 \(\delta_i p_i\) 的整数商，准确得到

\[
H_\partial(v)=
\sum_i r_i(v)\varepsilon_i(v)
-\left\lfloor
\frac{\sum_i[\delta_i(v)p_i]_m-\Delta(v)}m
\right\rfloor.
\tag{6}
\]

负分子仍向下取整。这个恒等式不把一般 \(E(v)\) 或 \(\Delta(v)\) 当作半群值。

## 原截断账本

对每个余类，\(\lambda(v)=\lceil(c-v)/m\rceil\) 准确计数小于 \(c\) 的半群值，而 \(\lfloor v/m\rfloor\) 计数该余类的 gap。因此

\[
n=\sum_{v\in A}\lambda(v),\qquad
c-n=\sum_{v\in A}\left\lfloor\frac vm\right\rfloor,\qquad
W=3n-(c-n).
\tag{7}
\]

对 \(V=U,D\)，记

\[
\begin{aligned}
n_V&=\sum_{v\in V}\lambda(v),&
G_V&=\sum_{v\in V}\left\lfloor\frac vm\right\rfloor,\\
F_V&=\sum_{v\in V}\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,&
Z_V&=G_V-F_V,\qquad
F_D^\delta=\sum_{v\in D}F_\delta(v).
\end{aligned}
\tag{8}
\]

\(G_V\) 是原模数下的部分整数商和，不是另一个半群的 genus。设一条原全链有 \(L\) 点、顶部 \(T\)，其 \(U\) 前缀有 \(r\) 点；若 \(r>0\)，该前缀顶部为 \(u\)。在三个原方向与全部原链上定义

\[
\begin{aligned}
K_{\rm int}&=\sum_i\sum_{\mathcal C}L\lambda(T),&
K_U&=\sum_i\sum_{\mathcal C:r>0}r\lambda(u),\\
K_D^{\rm top}&=\sum_i\sum_{\mathcal C}(L-r)\lambda(T),&
A_{\rm cross}&=\sum_i\sum_{\mathcal C:r>0}r(\lambda(u)-\lambda(T)),\\
K_{\rm int}&=K_U-A_{\rm cross}+K_D^{\rm top}.&&
\end{aligned}
\tag{9}
\]

空前缀不取 \(u\)，单点链仍保留；各容量非负，但 \(K_U-K_{\rm int}\) 不预设符号。令 \(T_i(v)\) 为原全链顶部，\(T_{U,i}(v)\) 为 \(v\in U\) 所在前缀的顶部，定义

\[
\begin{aligned}
X_{\rm int}
&=\sum_i\sum_{v\in A}
\mathbf1_{\{\tau(T_i(v))+[\nu_i(v)p_i]_m\ge m\}},\\
X_U
&=\sum_i\sum_{v\in U}
\mathbf1_{\{\tau(T_{U,i}(v))+[\nu_i(v)p_i]_m\ge m\}},\\
X_D^\delta
&=\sum_i\sum_{v\in D}
\mathbf1_{\{\tau(T_i(v))+[\delta_i(v)p_i]_m\ge m\}}.
\end{aligned}
\tag{10}
\]

反射一条原链时，准确有

\[
\lambda(T-jp_i)=\lambda(T)+\left\lfloor\frac{jp_i}{m}\right\rfloor
+\mathbf1_{\{\tau(T)+[jp_i]_m\ge m\}}.
\tag{11}
\]

将反射位置在全链、前缀与后缀中分别求和，得到

\[
\begin{aligned}
3n&=K_{\rm int}+F_U+F_D+X_{\rm int},\\
3n_U&=K_U+F_U+X_U,\\
3n_D&=K_D^{\rm top}+F_D^\delta+X_D^\delta.
\end{aligned}
\tag{12}
\]

因为每条 \(D\) 后缀上的 \(r_i\) 恒定，式 (5) 的逐边差分从前缀顶部到全链顶部望远镜相消：

\[
A_{\rm cross}=\sum_{v\in D}a_\partial(v).
\tag{13}
\]

于是本文要支付的有符号反射差为

\[
\boxed{
\mathfrak R:=X_{\rm int}-X_U-Z_D
=A_{\rm cross}+F_D^\delta+X_D^\delta-G_D
=\sum_{v\in D}H_\partial(v)+X_D^\delta.
}
\tag{14}
\]

相应完整 Wilf 账本仍是

\[
\boxed{
W=K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}+\mathfrak R.
}
\tag{15}
\]

式 (14)–(15) 分别由式 (8)–(12) 消元得到。\(X_{\rm int}-X_U\) 本身没有先被当作非负计数。后文只按实际值重新组织式 (14)，不会再加一次 \(-Z_D\)，也不会删去式 (15) 的 \(-A_{\rm cross}\)。

## 四次唯一性与真实关系根

以下主定理附加条件

\[
2p_1+p_2+p_3,\qquad p_1+2p_2+p_3,\qquad p_1+p_2+2p_3
\quad\text{全部属于 }U.
\tag{16}
\]

已归档的 [平面三支撑核定理](planar-core.md#类别定理与内禀必要条件) 证明，四生成元若有 \(W<0\)，必满足式 (16)。本文先将它作为明确前提，不假设全部 Apéry 表达唯一，也不需要指定五次值的额外唯一性。

取任意 \(\kappa(v)=2\)，令两表达为 \(\alpha,\beta\)，消去逐坐标共同部分：

\[
z=\min(\alpha,\beta),\qquad
a=\alpha-z,\qquad d=\beta-z,\qquad
\min(a,d)=0,\qquad
w=a\cdot p=d\cdot p>0.
\tag{17}
\]

两侧非空且支撑不交。关系向量记为 \(a,d\)，各 \(b_i\) 继续只表示原生成元余数。因为 \(v=w+z\cdot p\in A\)，原 Apéry 因子性质保证 \(w,z\cdot p\in A\)。任何 \(w\) 的第三表达加上 \(z\) 都会给出 \(v\) 的第三表达，故 \(\mathcal E(w)=\{a,d\}\)。

而且 \(w\) 是 \(D\) 的实际极小元。若 \(u\in D\)、\(w=u+t\)、\(t\in S\setminus\{0\}\)，选 \(u\) 的两表达和 \(t\) 的一表达 \(\gamma\)。相加所得必须恰为 \(a,d\)，所以 \(\gamma\le\min(a,d)=0\)，与 \(t>0\) 矛盾。这里 \(t\) 也是 Apéry 因子，其表达不含 \(m\)。

固定无序根关系 \(\{a,d\}\)，定义其全部恰二表达继承值及偏移域

\[
\begin{aligned}
J_{a,d}
&=\{z\in\mathbb N_0^3:
w+z\cdot p\in A,\quad
\mathcal E(w+z\cdot p)=\{z+a,z+d\}\},\\
\mathcal B_{a,d}&=\{w+z\cdot p:z\in J_{a,d}\}.
\end{aligned}
\tag{18}
\]

后文对固定块简记 \(J,\mathcal B\)。因为 \(\mathcal E(w)=\{a,d\}\)，有 \(0\in J\)。若 \(y\le z\in J\)，则 \(w+y\cdot p\) 是 \(w+z\cdot p\) 的实际因子，仍在 \(A\)，且已有两表达 \(y+a,y+d\)。任何第三表达加回 \(z-y\) 都违反顶端恰有两表达，所以 \(y\in J\)。因此 \(J\) 下闭。

若两个偏移给出相同实际值，则该值的完整两表达集相同。对这两元素集合求向量和，得到 \(2z+a+d=2z'+a+d\)，故 \(z=z'\)。同样，若 \(z\cdot p\) 有另一表达 \(z'\)，则 \(z'+a,z'+d\) 必恰好组成 \(w+z\cdot p\) 的两表达集，再求和仍迫使 \(z'=z\)。所以

\[
z\longmapsto w+z\cdot p\text{ 是 }J\text{ 到 }\mathcal B\text{ 的双射},
\qquad z\cdot p\in U,
\qquad z\longmapsto[z\cdot p]_m\text{ 在 }J\text{ 上单射}.
\tag{19}
\]

最后的标签单射来自原 Apéry 值的余类最小代表唯一性。由于 \(\mathcal B\subseteq A\) 有限，双射还证明 \(J\) 有限。\(J\) 只是原唯一表达因子的一个下闭子集，不能把 \(|J|\) 当作新的 multiplicity 或完整 Apéry 集大小。

## 块的常量与边界

对 \(v=w+z\cdot p\in\mathcal B\)，两表达的坐标较小者为 \(z\)，较大者为 \(z+a+d\)。因此准确有

\[
\boxed{
\delta(v)=z,\qquad
\nu(v)=z+a+d,\qquad
r(v)=s:=a+d,\qquad
E(v)=w\in A,\qquad
\sum_i r_i(v)p_i=2w.
}
\tag{20}
\]

这里 \(E(v)=w\in A\) 是恰有两表达时经过证明的特殊事实；一般多表达点的 \(E(v)\) 仍不能被当作 Apéry 值。

若两个二表达值满足 \(u\le_Sv\)，将差值的一表达加到 \(u\) 的两表达上，所得必须恰好穷尽 \(v\) 的两表达。消去共同坐标后，无序关系保持不变。因此不同块之间不存在实际可比值，全部 \(\kappa=2\) 值恰由这些块不交分割。在同一块内，上述表达集求和还表明：若差值的表达为 \(h\)，则偏移满足 \(z'=z+h\)。反向显然成立。所以

\[
\begin{gathered}
w+z\cdot p\le_Sw+z'\cdot p
\quad\Longleftrightarrow\quad z\le z',\\
J\subseteq\{z:z\ngeq a,\ z\ngeq d\}.
\end{gathered}
\tag{21}
\]

第二行来自式 (19)：若 \(z\ge a\) 或 \(z\ge d\)，其值会继承根关系的两个表达，与 \(z\cdot p\in U\) 矛盾。更一般地，任何偏移值已经多表达的向量都不在 \(J\)。若一侧为 \(\ell e_i\)，该方向还满足 \(z_i<\ell\)。

每条 \(J\) 的坐标纤维对应一条原实际轴链中的整个二表达区间。其底部偏移的第 \(i\) 坐标为零，所以由式 (20)，底部是该原链的首个 \(D\) 点，之前恰有 \(s_i\) 个 \(U\) 点，允许 \(s_i=0\)。在纤维顶部之后，若原 Apéry 链仍继续，表达数至少为三，且以后不会降回二。不同块及不同纤维在同一方向不能共享原全链，否则两个二表达值可比，且式 (21) 强制它们属于同一坐标纤维。

所以逐值跨界分配没有在同一方向重复认领前缀容量。但块纤维顶部可能严格低于原全链顶部；其后的 \(\kappa\ge3\) 尾部仍留在原账本中，式 (10) 的 \(T_i(v)\) 不能替换。

## 小整数层的良好方向

式 (16) 的唯一因子包含全部纯次数至二、二支撑次数至三的点。根 \(w\) 有两表达，故关系两侧的最低次数受限。交换侧与坐标后，只有

\[
\begin{cases}
a=\ell e_i,\ d=r e_j,
&\ell,r\ge3,\quad \ell\ne r;\\
a=\ell e_i,\ d=B e_j+C e_k,
&\ell\ge3,\quad B,C\ge1,\quad r:=B+C\ge4.
\end{cases}
\tag{22}
\]

其中同一行出现的坐标互异。第一行的等长情形会使两个不同 primitive 相等。以上分类来自三维非空不交支撑；没有漏掉两侧都二支撑的可能，因为三维中它们必相交。

对固定根关系，定义

\[
Q=s\cdot q,\qquad
h=\left\lfloor\frac wm\right\rfloor,\qquad
a_0=[w]_m,\qquad
C_{\mathcal B}=Q-h,\qquad
\Delta=w-\sum_i s_i b_i=mQ-w.
\tag{23}
\]

本节以后将 \(C_{\mathcal B}\) 简记 \(C_*\)，以免与式 (22) 的混合侧系数 \(C\) 混淆。式 (20) 说明这就是全块共用的 \(\Delta(v)\)。因为 \(p_i>2b_i\) 且 \(s\cdot p=2w\)，有 \(\sum_i s_i b_i<w\)，所以 \(\Delta>0\)。正的 Apéry 值 \(w\) 不可能是 \(m\) 的倍数，故 \(0<a_0<m\)。于是

\[
C_*=\left\lceil\frac{\Delta}{m}\right\rceil\ge1,\qquad
C_*-1<\frac{\Delta}{m}<C_*.
\tag{24}
\]

为核对小 \(C_*\) 的完整分类，令

\[
\begin{gathered}
\xi_i=b_i/m,\qquad Q_a=a\cdot q,\quad Q_d=d\cdot q,\qquad
X_a=a\cdot\xi,\quad X_d=d\cdot\xi,\\
D_0=\Delta/m=Q_a-X_d=Q_d-X_a,\qquad
\ell=|a|,\quad r=|d|.
\end{gathered}
\tag{25}
\]

由 \(X_a<\ell,\ X_d<r,\ Q_a\ge\ell,\ Q_d\ge r\)，得到

\[
D_0>\ell-r,\qquad D_0>r-\ell,\qquad
\boxed{D_0>|\ell-r|.}
\tag{26}
\]

称方向 \(i\) 良好，当且仅当

\[
s_i\ge2,\qquad b_i\ge m/2.
\tag{27}
\]

**引理 1（良好方向数）。** 当 \(C_*=1\)，至少两个方向良好；当 \(C_*=2\)，至少一个方向良好。

**证明。** 先设 \(C_*=1\)。由 \(D_0<1\) 及式 (26)，有 \(\ell=r\)。又 \(D_0>Q_a-r\)、\(D_0>Q_d-\ell\)，整数性及商和下界给出

\[
Q_a=Q_d=\ell=r.
\tag{28}
\]

全部有支撑坐标的 \(q_i\) 因而等于一。纯—纯等长被式 (22) 排除，只剩纯—混合，且共同次数至少四。两侧分别有

\[
\sum_i a_i(1-\xi_i)=\sum_i d_i(1-\xi_i)=D_0<1.
\tag{29}
\]

任一侧系数 \(s_i\ge2\) 的坐标都满足 \(s_i(1-\xi_i)<1\)，故 \(\xi_i>1-1/s_i\ge1/2\)。纯方向的系数至少四；混合侧总次数至少四，至少一个系数为二或更大。这给出两个不同的良好方向。

再设 \(C_*=2\)，反设没有良好方向。纯侧 \(a=\ell e_i\)、\(\ell\ge3\) 满足 \(X_a<\ell/2\)。若另一侧也纯，则 \(X_d<r/2\)，且 \(\ell,r\ge3,\ell\ne r\)，所以

\[
D_0>\max\left(r-\frac\ell2,\ \ell-\frac r2\right)\ge\frac52>2.
\tag{30}
\]

若另一侧混合，且两个系数都至少二，其残数和小于 \(r/2\)；若有一个系数为一，则另一系数至少三，其残数和小于 \((r+1)/2\)。统一得到

\[
X_d<\frac{r+1}{2},\qquad
D_0>\max\left(r-\frac\ell2,\ \ell-\frac{r+1}{2}\right)\ge2.
\tag{31}
\]

最后一步，\(\ell\le r\) 时第一项至少 \(r/2\ge2\)；\(\ell\ge r+1\) 时第二项至少 \((r+1)/2\ge5/2\)。式 (30)–(31) 均与 \(D_0<2\) 矛盾。证毕。

引理保证可以选择一组良好方向 \(G\)，使

\[
|G|=(3-C_*)_+.
\tag{32}
\]

当 \(C_*\ge3\) 时取空集即可。这里的选择只依赖同一个真实根关系，没有将不同根的振幅合并。

## 按全部继承点聚合

对 \(z\in J\)，记 \(v_z=w+z\cdot p\)，并定义

\[
t_z=|\operatorname{supp}z|,\qquad
c_z=\left\lfloor\frac{a_0+\sum_i[z_ip_i]_m}{m}\right\rfloor,\qquad
H_\partial(v_z)=C_*-c_z+\sum_i s_i\varepsilon_i(v_z).
\tag{33}
\]

最后一个准确式可以从式 (6)、\(\Delta=mQ-w\) 直接得到；也可在式 (5) 中展开 \(\lfloor(w+z\cdot p)/m\rfloor\)，分离 \(h\) 和每个 \(z_i p_i\) 的整数商。因为 \(0<a_0<m\)，有 \(0\le c_z\le t_z\)，包括 \(z=0\) 时的 \(c_z=t_z=0\)。

令

\[
\begin{gathered}
N=|J|\ge1,\qquad
f_i=|\{z\in J:z_i=0\}|,\qquad
V_i=\sum_{z\in J}\varepsilon_i(v_z),\\
\Omega=\sum_{z\in J}(t_z-c_z)\ge0,\qquad
\sum_{z\in J}t_z=3N-\sum_i f_i.
\end{gathered}
\tag{34}
\]

由于 \(J\) 下闭，\(f_i\) 正是方向 \(i\) 的非空纤维数，而且 \(f_i\ge1\)。即使该坐标从未出现正值，仍有 \(N\) 条长度一的纤维，不能删掉这个方向。求和得到本文的准确块恒等式

\[
\boxed{
S_J:=\sum_{z\in J}H_\partial(v_z)
=(C_*-3)N+\Omega+\sum_i(f_i+s_iV_i).
}
\tag{35}
\]

\(\Omega\) 保留逐值实际模余数，没有把它替换成某个新半群的量。

## 原残数下的纤维支付

固定方向 \(i\)。下闭性使每条纤维的偏移坐标为零至 \(L-1\)。记对应实际值的顶部为 \(t\)，则纤维值可逆序写成 \(t-kp_i\)、\(0\le k<L\)。始终使用 \(\tau(t)=[\mathcal M-t]_m\)。对每个 \(k\)，准确有

\[
\begin{aligned}
\varepsilon_i(t-kp_i)
&=\mathbf1_{\{[\tau(t)+kb_i]_m+b_i\ge m\}}\\
&=\left\lfloor\frac{\tau(t)+(k+1)b_i}{m}\right\rfloor
-\left\lfloor\frac{\tau(t)+kb_i}{m}\right\rfloor.
\end{aligned}
\tag{36}
\]

因此沿全部纤维望远镜求和得到

\[
\boxed{
V_i=\sum_{\text{方向 }i\text{ 的纤维}}
\left\lfloor\frac{\tau(t)+Lb_i}{m}\right\rfloor.
}
\tag{37}
\]

这里在块顶部评价的仍是原全局 \(\tau\)，没有令 \(\mathcal M=t\)。式 (37) 只是原 \(\varepsilon_i\) 的准确求和，与式 (10) 中使用原全链顶部的 \(X_D^\delta\) 是不同的表达；后者完全不作替换。

若方向 \(i\) 良好，则对其每条纤维，由 \(s_i\ge2,\ b_i\ge m/2,\ \tau(t)\ge0\)，有

\[
1+s_i\left\lfloor\frac{\tau(t)+Lb_i}{m}\right\rfloor
\ge1+2\lfloor L/2\rfloor\ge L.
\tag{38}
\]

一个方向的全部纤维不交并成 \(J\)，故式 (37)–(38) 给出

\[
\boxed{f_i+s_iV_i\ge N\qquad(i\text{ 良好}).}
\tag{39}
\]

这一步实际使用完整下闭偏移域，把同一真实关系的全部继承点共同支付。它不要求每个 \(H_\partial(v_z)\) 非负。式 (21) 的额外避让约束也正确，但本证明不需要进一步使用它们。

## 精确非负余量

**定理 2（二表达块支付）。** 假设式 (16)。对任意真实二表达关系块，取式 (32) 的良好方向集 \(G\)，并对 \(i\in G\) 定义

\[
\eta_i=f_i+s_iV_i-N\ge0.
\tag{40}
\]

则有准确余量恒等式

\[
\boxed{
\begin{aligned}
S_J-C_*
={}&(C_*-3)_+(N-1)+\Omega\\
&+\sum_{i\in G}\eta_i
+\sum_{i\notin G}(f_i-1+s_iV_i)\ge0.
\end{aligned}
}
\tag{41}
\]

特别地，

\[
\boxed{
\sum_{v\in\mathcal B}H_\partial(v)\ge C_{\mathcal B}\ge1.
}
\tag{42}
\]

**证明。** 在式 (35) 中，对 \(G\) 内每个方向代入 \(f_i+s_iV_i=N+\eta_i\)。当 \(C_*=1,2\)，有 \(|G|=3-C_*\)，剩余方向数为 \(C_*\)，所以 \(N\) 项抵消，各剩余方向减去一个单位恰共减去 \(C_*\)。当 \(C_*\ge3\)，有 \(G=\varnothing\)，且 \((C_*-3)N+3-C_*=(C_*-3)(N-1)\)。两种情形统一为式 (41)。

其右端每项均非负：\(N,f_i\ge1\)，\(\Omega\ge0\)，式 (39) 给 \(\eta_i\ge0\)，而 \(s_i,V_i\ge0\)。这证明式 (42)。证毕。

本证明既没有给不同根关系累加振幅，也没有对共享前驱重复分配容量。块由实际值不交分割，每个 \(H_\partial(v)\) 使用的仍是式 (5) 的原分配；原全链后接的 \(\kappa\ge3\) 部分没有被隐去。该结论与 [三表达反射稿](three-expression-reflection.md#最大值处的严格局部失败) 的真实 \(H_\partial(\mathcal M)=-1\) 族相容：本定理只要求块总和，并不重新断言逐值非负。本文没有重算该族或把它作为新覆盖。

## 与高表达分支衔接

令 \(\mathscr B_2\) 为全部二表达块，\(D_{\ge3}=\{v\in A:\kappa(v)\ge3\}\)。这些集合按实际值不交分割 \(D\)。所以不使用任何高表达支付结论，已经有

\[
\boxed{
\mathfrak R
\ge \sum_{\mathcal B\in\mathscr B_2}C_{\mathcal B}
+\sum_{v\in D_{\ge3}}H_\partial(v)
+X_D^\delta.
}
\tag{43}
\]

**合并结论（独立终审已通过）。** 已完成 [未参与者全文终审](review-three-expression-reflection.md) 的 [三表达反射稿](three-expression-reflection.md) 推论 3，在相同四次唯一性条件下给出全部 \(\kappa(v)\ge3\) 的 \(H_\partial(v)\ge0\)。采用该结论后，式 (43) 得到

\[
\boxed{
\mathfrak R=X_{\rm int}-X_U-Z_D
\ge X_D^\delta+\sum_{\mathcal B\in\mathscr B_2}C_{\mathcal B}\ge0.
}
\tag{44}
\]

该合并不需要 \(\min q_i\ge2\)，也不需要五次唯一性、关系之间的互素条件或准确进位表。三表达稿与本稿的独立全文终审均已完成并通过，见各自的 [三表达独审报告](review-three-expression-reflection.md) 与 [二表达块独审报告](review-two-expression-block-reflection.md)；因此式 (44) 已确立。两项独审均覆盖完整成稿，未以作者间纸面核对代替独立全文终审。

上述合并已经确立，式 (15) 仍只给出

\[
\boxed{
W\ge K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}
+X_D^\delta+\sum_{\mathcal B\in\mathscr B_2}C_{\mathcal B}.
}
\tag{45}
\]

右边尚未证明普遍非负。尤其 \(-A_{\rm cross}\) 必须保留；二表达块中使用的 \(a_\partial\) 本来就是这份原容量的逐边分配。若块纤维后接 \(\kappa\ge3\) 尾部，属于尾部的跨界差分与原全链顶部也继续按式 (9)–(14) 记录。原 \(Z_D\) 的负需求已包含在 \(\mathfrak R=X_{\rm int}-X_U-Z_D\) 中，不能在式 (44) 或式 (45) 外再领取一次。

## 空域与证据范围

若 \(D\) 为空，则没有二表达块或高表达后缀，\(A_{\rm cross},K_D^{\rm top},X_D^\delta,\mathfrak R\) 全为零，式 (15) 恢复原唯一表达预算。若只有 \(D_{\ge3}\) 而没有二表达块，块和为空，式 (43) 仍成立，采用高表达结论后式 (44) 也保持准确。单个非空块包含根偏移 \(0\)，所以式 (41) 的 \(N\ge1\) 和各 \(f_i\ge1\) 没有空集例外。

对于不出现在关系支撑中的方向，\(s_i=0\)，但其偏移纤维及 \(f_i\) 仍保留。若某个 \(p_i\ge c\) 是右侧 primitive，则任何包含它并再加一个正半群值的数都至少为 \(c+m>\mathcal M\)，不在 \(A\)；所以只有 \(\{0,p_i\}\) 这条非平凡轴链，其余均为单点链，全部 \(D\) 值在该方向的 \(\nu_i,\delta_i,r_i\) 为零。这样的方向没有被删除，也不会成为良好方向。

普通半群的全部 Apéry 值唯一，属于空 \(D\) 端点。\(S=\mathbb N_0\) 不是四生成元，不在本文块定理的范围内；其 \(c=n=W=0\) 仍然平凡满足 Wilf。本文没有另造一个以偏移域 \(J\) 为完整 Apéry 集的半群。

本稿完整读取并核对的原反射账本版本 SHA-256 为 cca67ec8a3554e36a2e36eb6130c9b17ee82c3137fff6ce48a3ff8437e1f711a。原量、轴链恒等式及二表达块支付在本文全部重新推导。

合并接口所读 [三表达反射稿](three-expression-reflection.md) 共五十个编号式，本文完整读取的初稿 SHA-256 为 467321d88a66610308b374aa43d273c8e37128184a9c18418d75364c345322fe。其独审完成后仅更新首尾两处审查状态，最终正文 SHA-256 为 20347dd89a5dff969e28df83c4fd600fa1e51f6385eedd6c34bd3f7cfbb73bd1；[独审报告](review-three-expression-reflection.md) 的最终 SHA-256 为 ef8e04ec930794d8350c2028662759a87e736e11f50db0db60e0a29c1cf934f2。该报告记录两处准确逆替换恢复初稿摘要，全部五十式与数学范围保持不变；本文已静态核对最终正文及报告摘要。本文只调用明确的高表达支付接口，没有充当该稿的未参与者全文终审。五次唯一性前沿已知，但没有进入本文证明。

作者的唯一纸面子任务先独立反查真实根、下闭偏移域、唯一偏移值、块间不可比与原轴链边界，再独立反查小 \(C_*\) 的良好方向数和原残数纤维望远镜。负责人随后逐式重建完整六步推导并授权将其整理为本稿。作者成稿后完整读回全部四十五式及正文，消除关系向量与余数的记号歧义后再次全文自读通过。成稿后的参与者全文交审与未参与者独立全文终审分别记录；本稿的未参与者独立全文终审已通过（PASS），见 [独立全文报告](review-two-expression-block-reflection.md)。

本稿作者与唯一子任务的数学程序执行次数均为零，没有参数扫描、联网检索或 Git 操作。工具仅用于读取原材料、静态摘要核对和新稿落盘；没有修改旧研究稿或仓库规则。成果是二表达真实关系块的准确反射支付；合并反射差的独审依赖与完整 Wilf 预算的剩余跨界项分别保留，没有主张一般 Wilf 猜想已经解决。
