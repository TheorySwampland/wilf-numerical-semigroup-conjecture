# 三表达反射支付与二表达局部边界

记录日期：2026-09-07。第二十七批完整重读 [探索入口](../ENTRY.md)，继续已经冻结的 [二整数层继承反射证明](mu-two-inherited-reflection.md)。本文按 style-markdown 整理纯纸面推导，只新增本稿，没有修改第二十六批文件，没有执行数学程序、参数扫描、联网或 Git 操作。

本文证明：四生成元半群的三个指定四次值若都唯一表达，则每个恰有三份表达的 Apéry 值都能支付原逐值反射差；结合此前四份及以上表达的支付，剩余类型缩为恰有两份表达。关键是三份表达的坐标顺序统计量给出一个真正的多表达 Apéry 因子，而不是把关系振幅误当作 Apéry 值。

本文也构造一个完整真实族，满足三个四次值和三个指定五次值全部唯一表达，但最大 Apéry 值处的逐值净量恰为负一。该族的整体反射差严格为正，且早已属于公因子下降支付的范围。因此它界定逐值判据的适用边界，不增加 Wilf 覆盖，也不是整体反射差或 Wilf 猜想的反例。

审查状态：作者全文自审、唯一互补理论子任务的参与者全文交审及未参与者独立全文终审均已通过（PASS），见 [独立全文报告](review-three-expression-reflection.md)。三项全文审查均覆盖完整成稿，未以先前的推导简报代替全文审查。

## 原实际量与全部表达

全文先设 \(S\) 恰有四个最小生成元，记

\[
P=\{m,p_1,p_2,p_3\},\qquad
A=\operatorname{Ap}(S,m),\qquad
\mathcal M=\max A=c+m-1,\qquad
n=|S\cap[0,c)|,\qquad W=4n-c.
\tag{1}
\]

保留全部三个非 \(m\) primitive，包括可能的右侧 primitive。以 \([x]_m\) 表示最小非负剩余，并定义

\[
\lambda(v)=\left\lfloor\frac{\mathcal M-v}{m}\right\rfloor,
\qquad \tau(v)=[\mathcal M-v]_m,
\qquad p_i=mq_i+b_i,
\qquad q_i\ge1,\quad 0<b_i<m,\quad p_{\min}=\min_i p_i.
\tag{2}
\]

严格余数界来自非 \(m\) primitive 不能是 \(m\) 的倍数。Apéry 值的全部生成元表达都不含 \(m\)，因此

\[
\mathcal E(v)=\left\{\alpha\in\mathbb N_0^3:
v=\sum_i\alpha_i p_i\right\},\qquad
\nu_i(v)=\max_{\alpha\in\mathcal E(v)}\alpha_i,
\qquad E(v)=\sum_i\nu_i(v)p_i-v
\tag{3}
\]

均准确使用全部表达。若 \(v=u+w\in A\)、\(u,w\in S\)，则 \(u,w\in A\)；否则其中一个因子减去 \(m\) 后仍在 \(S\)，会使 \(v-m\in S\)。这个因子性质也保证以下多次使用的前驱没有离开原 Apéry 集。

令 \(U\) 为唯一表达的值集，\(D=A\setminus U\)。对 \(v\in D\)，定义

\[
\begin{aligned}
\kappa(v)&=|\mathcal E(v)|,&
\delta_i(v)&=\max\{j\in\mathbb N_0:v-jp_i\in D\},\\
r_i(v)&=\nu_i(v)-\delta_i(v),&
t_\delta(v)&=|\{i:\delta_i(v)>0\}|.
\end{aligned}
\tag{4}
\]

\(\delta_i\) 是按不同表达计数的第二大坐标值；相等的坐标数值不能先去重。这来自减去 \(j e_i\) 的表达双射。原实际轴链中的 \(U\) 是前缀、\(D\) 是后缀，\(\nu_i\) 是全链位置，\(\delta_i\) 是后缀位置，\(r_i\) 是前缀点数。\(r_i\) 在整个后缀上恒定，允许等于零。

当 \(r_i>0\) 时，第 \(i\) 个坐标最大值由唯一一份表达独占。令

\[
R(v)=\sum_i r_i(v)p_i,
\qquad R_\alpha(v)=
\sum_{\substack{i:r_i(v)>0\\
\alpha\text{ 独占第 }i\text{ 个坐标最大值}}}r_i(v)p_i.
\tag{5}
\]

每个正 \(r_i\) 恰归属一份表达。对于不由 \(\alpha\) 独占的方向，有 \(\alpha_i\le\delta_i\)，所以

\[
E(v)\ge R(v)-R_\alpha(v),\qquad
(\kappa(v)-1)R(v)\le\kappa(v)E(v),\qquad R(v)\le2E(v).
\tag{6}
\]

中间一式由第一式对全部表达求和得到。若有一份表达不独占任何最大值，还得到 \(R\le E\)。这里没有把不同关系的振幅相加。

## 逐值反射误差与原跨界容量

对 \(v\in D\)，定义

\[
\begin{aligned}
\varepsilon_i(v)&=\mathbf1_{\{\tau(v)+b_i\ge m\}},\\
a_\partial(v)&=
\sum_{i:r_i(v)>0}r_i(v)\bigl(\lambda(v-p_i)-\lambda(v)\bigr)
=\sum_i r_i(v)(q_i+\varepsilon_i(v)),\\
A_{\rm cross}&=\sum_{v\in D}a_\partial(v).
\end{aligned}
\tag{7}
\]

正 \(r_i\) 保证 \(v-p_i\in A\)；零项不要求不存在的前驱。沿每条原 \(D\) 后缀求差，式 (7) 望远镜相消为该链的真实跨界容量，因而使用同一份原供给，不会为共享前驱重复计账。

记

\[
\begin{aligned}
F_\delta(v)&=\sum_i\left\lfloor\frac{\delta_i(v)p_i}{m}\right\rfloor,&
F_D^\delta&=\sum_{v\in D}F_\delta(v),\\
R_b(v)&=\sum_i r_i(v)b_i,&
\Delta(v)&=E(v)-R_b(v),\\
B_\delta(v)&=\sum_i[\delta_i(v)p_i]_m,&
H_\partial(v)&=a_\partial(v)+F_\delta(v)-\left\lfloor\frac vm\right\rfloor.
\end{aligned}
\tag{8}
\]

准确余数式为

\[
\boxed{
H_\partial(v)=\sum_i r_i(v)\varepsilon_i(v)
-\left\lfloor\frac{B_\delta(v)-\Delta(v)}m\right\rfloor.
}
\tag{9}
\]

为核对符号，由 \(v=\sum_i\nu_i p_i-E\)、\(\nu_i=\delta_i+r_i\)，直接分离整数商得

\[
\begin{aligned}
\left\lfloor\frac vm\right\rfloor
&=\sum_i\nu_iq_i+
\left\lfloor\frac{\sum_i\delta_i b_i+R_b-E}{m}\right\rfloor,\\
a_\partial+F_\delta
&=\sum_i\nu_iq_i+
\sum_i\left\lfloor\frac{\delta_i b_i}{m}\right\rfloor+
\sum_i r_i\varepsilon_i.
\end{aligned}
\tag{10}
\]

第一行再分离每个 \(\delta_i b_i\) 的整数商，两行相减即为式 (9)。分子为负时仍向下取整。

为保留完整预算，令 \(T_i(v)\) 为原全轴链顶部，\(T_{U,i}(v)\) 为唯一表达前缀顶部。对 \(V=U,D\) 定义

\[
\begin{aligned}
n_V&=\sum_{v\in V}\lambda(v),&
G_V&=\sum_{v\in V}\left\lfloor\frac vm\right\rfloor,\\
F_V&=\sum_{v\in V}\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,&
Z_V&=G_V-F_V,\\
X_{\rm int}&=\sum_i\sum_{v\in A}
\mathbf1_{\{\tau(T_i(v))+[\nu_i(v)p_i]_m\ge m\}},&&\\
X_U&=\sum_i\sum_{v\in U}
\mathbf1_{\{\tau(T_{U,i}(v))+[\nu_i(v)p_i]_m\ge m\}},&&\\
X_D^\delta&=\sum_i\sum_{v\in D}
\mathbf1_{\{\tau(T_i(v))+[\delta_i(v)p_i]_m\ge m\}}.&&
\end{aligned}
\tag{11}
\]

每个量都使用原 \(m,\mathcal M,\lambda\)。\(G_V\) 是部分整数商和，不是新半群的 genus。设原全链有 \(L\) 点、顶部 \(z\)，其 \(U\) 前缀有 \(r\) 点；\(r>0\) 时顶部为 \(u\)。定义

\[
\begin{aligned}
K_{\rm int}&=\sum_i\sum_{\mathcal C}L\lambda(z),&
K_U&=\sum_i\sum_{\mathcal C:r>0}r\lambda(u),\\
K_D^{\rm top}&=\sum_i\sum_{\mathcal C}(L-r)\lambda(z),&
A_{\rm cross}&=\sum_i\sum_{\mathcal C:r>0}r(\lambda(u)-\lambda(z)),\\
K_{\rm int}&=K_U-A_{\rm cross}+K_D^{\rm top}.&&
\end{aligned}
\tag{12}
\]

式 (7) 与这里的 \(A_{\rm cross}\) 相等。空前缀不取 \(u\)，单点链仍保留；\(K_U-K_{\rm int}\) 不预设符号。

在全链、前缀与后缀中分别反射，使用 \(\lambda(z-jp_i)=\lambda(z)+\lfloor jp_i/m\rfloor+\mathbf1_{\{\tau(z)+[jp_i]_m\ge m\}}\)，得到

\[
\begin{aligned}
3n&=K_{\rm int}+F_U+F_D+X_{\rm int},\\
3n_U&=K_U+F_U+X_U,\\
3n_D&=K_D^{\rm top}+F_D^\delta+X_D^\delta.
\end{aligned}
\tag{13}
\]

原 Apéry 列又给 \(n=\sum_A\lambda\)、\(c-n=G_U+G_D\)。因此

\[
\boxed{
\begin{aligned}
X_{\rm int}-X_U-Z_D
&=A_{\rm cross}+F_D^\delta+X_D^\delta-G_D
=\sum_{v\in D}H_\partial(v)+X_D^\delta,\\
W&=K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}
+(X_{\rm int}-X_U-Z_D).
\end{aligned}}
\tag{14}
\]

所以逐值 \(H_\partial\ge0\) 是支付有符号反射差的一种充分途径。它不是式 (14) 第一行非负的必要条件，也没有支付第二行的全部剩余项。

## 四次唯一性与真实多表达因子

以下附加明确条件

\[
2p_1+p_2+p_3,\qquad p_1+2p_2+p_3,\qquad p_1+p_2+2p_3
\quad\text{全部属于 }U.
\tag{15}
\]

已冻结的 [平面三支撑核定理](planar-core.md#类别定理与内禀必要条件) 证明：四生成元若有 \(W<0\)，必满足式 (15)。本稿的反射命题以式 (15) 为明确前提。

**引理 1。** 在式 (15) 下，对每个真实多表达 Apéry 值 \(z\in D\)，同时有

\[
z\ge4p_{\min},\qquad E(z)\ge4p_{\min}.
\tag{16}
\]

**证明。** 唯一表达的 Apéry 值的坐标因子仍唯一；任何替代表达都能加回余因子，产生顶端的第二表达。因此纯次数至多二和二支撑次数至多三的相应值都唯一。

任取 \(z\) 的两份不同表达 \(\alpha,\beta\)，取消共同坐标，令 \(\gamma_+=(\beta-\alpha)_+\)、\(\gamma_-=(\alpha-\beta)_+\)，向量正部逐坐标取 \(\max(x,0)\)。两侧支撑不交、非空且同权，记其权重为 \(w\)。它是 \(z\) 的真实 Apéry 因子，并有两份不同表达。故纯侧次数至少三，二支撑侧次数至少四。在三个坐标中，两侧只能为纯侧对纯侧，或纯侧对二支撑侧；纯侧对纯侧若两边次数都等于三，会使两个不同 primitive 相等。因此至少一侧次数为四或更大，且

\[
4p_{\min}\le w\le z,\qquad
\nu(z)\ge\alpha+\gamma_+,\qquad E(z)\ge w.
\tag{17}
\]

这分别证明式 (16) 的两个界。这里的 \(z\) 与 \(w\) 都已经证明属于原 Apéry 集；没有把任意缺陷向量的权重当作 Apéry 值。证毕。

## 三份表达的顺序统计恒等式

**定理 2（三表达支付）。** 假设式 (15)。若 \(v\in D\) 恰有三份表达，则 \(H_\partial(v)\ge0\)。

**证明。** 按三份表达取逐坐标最小值，令

\[
h_i=\min_{\alpha\in\mathcal E(v)}\alpha_i,\qquad
G=\sum_i h_i p_i,\qquad u=v-G.
\tag{18}
\]

从任一表达减去 \(h\) 便得到 \(u\in S\)，因子性质给 \(u\in A\)。每份 \(v\) 的表达都逐坐标至少为 \(h\)，而每份 \(u\) 的表达加回 \(h\) 都是 \(v\) 的表达。因此

\[
\mathcal E(u)=\{\alpha-h:\alpha\in\mathcal E(v)\},\qquad
|\mathcal E(u)|=3,\qquad u\in D.
\tag{19}
\]

这个双射涉及全部表达，没有只选三份代表后忽略其他表达。

每个坐标的三项按重数排序后恰为 \(\nu_i,\delta_i,h_i\)，即使出现相等的坐标值也成立。三份表达的权重相加，得到

\[
\begin{aligned}
3v&=\sum_i(\nu_i+\delta_i+h_i)p_i
=2(v+E(v))-R(v)+G,\\
\boxed{u=2E(v)-R(v).}
\end{aligned}
\tag{20}
\]

由 \(p_i=mq_i+b_i>2b_i\)，当 \(R>0\) 时有 \(R_b<R/2\)，因而 \(\Delta>E-R/2=u/2\)；当 \(R=0\) 时准确有 \(\Delta=E=u/2\)。现在对真正的多表达 Apéry 因子 \(u\) 使用引理 1，得到

\[
\Delta(v)\ge\frac u2\ge2p_{\min}\ge2m+2>2m.
\tag{21}
\]

因为 \(B_\delta<3m\)，所以 \(\lfloor(B_\delta-\Delta)/m\rfloor\le0\)。式 (9) 的另一项非负，遂有 \(H_\partial(v)\ge0\)。证毕。

此证明不要求三份表达各自独占一个方向，也不要求 \(\mu=\min_iq_i\) 至少为二；尤其覆盖此前 \(\mu=1\) 的全部三表达剩余类型。它不依赖五次唯一性条件。

**推论 3。** 在式 (15) 下，所有 \(\kappa(v)\ge3\) 的点均满足 \(H_\partial(v)\ge0\)。

当 \(\kappa\ge4\)，最多三份表达能够独占某个坐标最大值，故有一份表达不独占任何最大值。式 (6) 给 \(R\le E\)。若 \(R>0\)，则 \(\Delta>E/2\ge2p_{\min}>2m\)；若 \(R=0\)，则 \(\Delta=E\ge4p_{\min}>2m\)。仍由式 (9) 支付。这重述了此前四份及以上表达的证明，与定理 2 合并即可。

另外，式 (6) 和 \(p_i>2b_i\) 对任意多表达点给 \(\Delta>0\)。若 \(t_\delta\le1\)，则 \(B_\delta<m\)，也直接得到 \(H_\partial\ge0\)。此前的二整数层定理已经覆盖全部 \(\mu\ge2\)。所以在式 (15) 下，尚未由这些逐值证明覆盖的点必须满足

\[
\boxed{\mu=1,\qquad \kappa(v)=2,\qquad t_\delta(v)\ge2.}
\tag{22}
\]

下面的真实族证明，这个剩余类型中确有负逐值净量，甚至可同时满足三个指定五次值唯一性。

## 真实族的完整基底

以整数 \(t\) 为参数，避免与 genus \(g(S)\) 混称。定义

\[
t\ge3,\qquad \gcd(t,17)=1,\qquad
a=17(t+1),\qquad
S_t=\langle17t,24t,32t,a\rangle.
\tag{23}
\]

因为 \(17t<a<24t<32t<34t\)，四根互异，三个非 \(17t\) 根都严格位于 \((17t,34t)\)，故均为 primitive，multiplicity 恰为 \(17t\)。四根的最大公因数是 \(\gcd(t,a)=\gcd(t,17)=1\)，所以 \(S_t\) 是数值半群，且 \(e=4,\mu=1\)。以下方向固定为 \(p_1=24t,p_2=32t,p_3=a\)。

先令

\[
H=\langle3,4\rangle=\mathbb N_0\setminus\{1,2,5\},\qquad
T=\langle17,24,32\rangle=17\mathbb N_0+8H.
\tag{24}
\]

等式中的 gap 表可直接证明：六、七、八已在 \(H\)，不断加三覆盖全部更大整数；一、二、五不能由三与四组成。又有 \(17=3\cdot3+2\cdot4\in H\)。因此

\[
\begin{aligned}
B:=\operatorname{Ap}(H,17)
&=(H\cap[0,16])\cup\{18,19,22\}\\
&=\{0,3,4,6,7,8,9,10,11,12,13,14,15,16,18,19,22\}.
\end{aligned}
\tag{25}
\]

区间只取整数点。任一 \(h\in H\) 可写为 \(b+17r\)、\(b\in B,r\ge0\)。从而任一 \(T\) 元素可写为 \(8b+17s\)、\(s\ge0\)。因为 \(\gcd(8,17)=1\)，十七个 \(8b\) 的剩余类互异。

若 \(8b-17=17k+8h'\in T\)，则 \(8(b-h')=17(k+1)\)，于是 \(k+1=8\ell\)、\(\ell\ge1\)。这给 \(b-17=h'+17(\ell-1)\in H\)，违反 \(b\in B\)。故

\[
A_0:=\operatorname{Ap}(T,17)=8B,\qquad
|A_0|=17,\qquad \max A_0=176.
\tag{26}
\]

这里 \(T\) 的 multiplicity 为十七，另外两根二十四、三十二也都在 \((17,34)\)，所以基底确为三生成元半群。

## 全分层与全部表达双射

因为 \(a\in T\)，将原 \(a\) 次数除以 \(t\)，准确得到以下分层，层下标 \(k\) 均取整数：

\[
S_t=\bigsqcup_{k=0}^{t-1}(ka+tT),\qquad
\operatorname{Ap}(S_t,17t)
=\bigsqcup_{k=0}^{t-1}(ka+tA_0)
=\{ka+8tx:0\le k<t, x\in B\}.
\tag{27}
\]

不同层模 \(t\) 不同，因为 \(a\) 模 \(t\) 可逆。在同一层中减去 \(17t\)，恰对应基底减去十七，所以第二式是完整 Apéry 集，不是子截面。

还必须检查关系是否跨层产生额外表达。设 \(v=ka+tz\)、\(z\in A_0\)，其任一 Apéry 表达写成 \(24t\alpha+32t\beta+\ell a\)。模 \(t\) 强制 \(\ell=k+th\)，其中 \(h\ge0\)。若 \(h\ge1\)，则

\[
z-17=24\alpha+32\beta+(h-1)a+(a-17)\in T,\qquad
a-17=17t\in T,
\tag{28}
\]

与 \(z\in A_0\) 矛盾。因此 \(h=0\)，而每份基底表达当然都可以提升。全表达公式准确为

\[
\boxed{
\mathcal E_{S_t}(ka+8tx)
=\{(\alpha,\beta,k):\alpha,\beta\in\mathbb N_0, 3\alpha+4\beta=x\}.
}
\tag{29}
\]

特别地，全部表达向量组成的集合

\[
\mathscr F=
\{(\alpha,\beta,k)\in\mathbb N_0^3:0\le k<t,\ 3\alpha+4\beta\in B\}
\tag{30}
\]

有限且下闭。若减少某些坐标，新值是原 Apéry 值的实际因子，仍在原集合；也可直接使用 \(B\) 在 \(H\) 偏序下的下闭性。这保证每份表达的全部有限下闭祖先都已包括。\(\mathscr F\) 是全部表达的集合，允许不同向量表示同一值，不能把它的大小当作 multiplicity。

## 四次与五次唯一值

以 \(w(y)=\sum_i y_i p_i\) 记原向量权重。令 \(\alpha_i=(1,1,1)+e_i\)，并令 \(\theta_{ij}=(1,1,1)+e_i+e_j\)。由式 (29)，下表给出所需的全部验证。

| 向量 | 基底值 \(x\in B\) | 层 \(k\) | 基底的唯一 \((\alpha,\beta)\) |
| --- | ---: | ---: | --- |
| \(\alpha_1=(2,1,1)\) | 10 | 1 | \((2,1)\) |
| \(\alpha_2=(1,2,1)\) | 11 | 1 | \((1,2)\) |
| \(\alpha_3=(1,1,2)\) | 7 | 2 | \((1,1)\) |
| \(\theta_{12}=(2,2,1)\) | 14 | 1 | \((2,2)\) |
| \(\theta_{13}=(2,1,2)\) | 10 | 2 | \((2,1)\) |
| \(\theta_{23}=(1,2,2)\) | 11 | 2 | \((1,2)\) |

这些二变量解的唯一性可由模三确定 \(\beta\) 后直接核对非负性。全部层都在 \(0,\ldots,t-1\) 内，因为 \(t\ge3\)。所以不只是一个，而是三个 \(\theta_{ij}\) 全部唯一表达。

其各自的 \(2p_i+2p_j\) 因子也唯一且在左 Apéry 集：若 \(k\) 为剩余方向，则

\[
2p_i+2p_j=w(\theta_{ij})-p_k
\le\mathcal M-(m+1)=c-2.
\tag{31}
\]

这里的 \(w\) 只是向量的原生成元权重。族本身已直接满足这些条件，不需要先假设它是 Wilf 负例，也不依赖五次必要性定理来验证其唯一表达。

## 完整多表达集与唯一祖先

方程 \(3\alpha+4\beta=x\) 的不同解之差为 \((4h,-3h)\)。出现第二份非负表达恰要求某份表达含四个三或三个四，即 \(x\in12+H\)。在式 (25) 的完整 \(B\) 中，

\[
B\cap(12+H)=\{12,15,16,18,19,22\}
=12+\{3i+4j:i,j\in\mathbb N_0,\ 0\le i\le2,\ 0\le j\le1\}.
\tag{32}
\]

这些值全小于二十四，因而不可能有三份表达：三个不同解的最外两份，其第一坐标相差至少八、第二坐标相差至少六，故权重至少二十四。每个式 (32) 的值恰有两份表达，其他十一个 \(B\) 值唯一。

于是原全部多表达值准确为

\[
\boxed{
D=96t+
\{24ti+32tj+ka:i,j,k\in\mathbb N_0,\ 0\le i\le2,\ 0\le j\le1,\ 0\le k<t\},
\qquad |D|=6t,\quad |U|=11t.
}
\tag{33}
\]

对 \(v=96t+24ti+32tj+ka\)，式 (29) 给出的全部表达恰为

\[
(i+4,j,k),\qquad(i,j+3,k),
\qquad
\nu(v)=(i+4,j+3,k),\quad
\delta(v)=(i,j,k),\quad r(v)=(4,3,0).
\tag{34}
\]

式 (33) 是实际上闭的多表达子集，没有被当作完整 Apéry 集或下闭截面。它的共同因子盒对应 \(x\in\{0,3,4,6,7,10\}\)，均为唯一表达的 Apéry 值；两份表达的其他所有祖先也由式 (30) 完整保留。

本族唯一的实际首次多表达值是 \(96t=4p_1=3p_2\)：它的两份表达支撑不交，所以不存在多表达真前驱；式 (33) 中其余值均从它加上正的实际共同因子得到。全部多表达点都是同一个首次关系的继承值或该首次值本身，表达数一直恰为二。

三个方向的整数商和余数为

\[
q_1=q_2=q_3=1,\qquad
(b_1,b_2,b_3)=(7t,15t,17),\qquad
E(v)=96t,\quad R_b(v)=73t,\quad\Delta(v)=23t
\quad(v\in D).
\tag{35}
\]

第三方向 \(r_3=0\) 源于两份表达的第三坐标相等；这一原轴链全部属于 \(D\)，不是被删去了。

## 最大值处的严格局部失败

由式 (27)，原最大值及其全部表达为

\[
\mathcal M=(t-1)a+176t=17t^2+176t-17,\qquad
\mathcal E(\mathcal M)=\{(6,1,t-1),(2,4,t-1)\}.
\tag{36}
\]

此时 \(i=2,j=1,k=t-1\)，所以

\[
\delta(\mathcal M)=(2,1,t-1),\qquad
B_\delta(\mathcal M)=14t+15t+17(t-1)=46t-17,\qquad
\tau(\mathcal M)=0.
\tag{37}
\]

其中第三个余数准确为 \([(t-1)a]_{17t}=17(t-1)\)。因为全部 \(b_i<m\)，式 (9) 的三个 \(\varepsilon_i(\mathcal M)\) 均为零。对于 \(t\ge3\)，有 \(17t\le23t-17<34t\)，因此

\[
\boxed{
H_\partial(\mathcal M)
=-\left\lfloor\frac{23t-17}{17t}\right\rfloor=-1.
}
\tag{38}
\]

不使用余数式也可核对：\(a_\partial(\mathcal M)=4+3=7\)，而

\[
F_\delta(\mathcal M)
=\left\lfloor\frac{48}{17}\right\rfloor+
\left\lfloor\frac{32}{17}\right\rfloor+
\left\lfloor\frac{t^2-1}{t}\right\rfloor=t+2,\qquad
\left\lfloor\frac{\mathcal M}{17t}\right\rfloor=t+10.
\tag{39}
\]

两种计算都给负一。因此“式 (15) 加上三个五次候选全部唯一，就能使每个 \(H_\partial\ge0\)”是一个被真实无限族否定的陈述。

## 全部不变量与旧支付范围

直接对式 (25) 求和，

\[
\sum_{x\in B}x
=\sum_{x=0}^{16}x-(1+2+5)+(18+19+22)=187,\qquad
\sum_{z\in A_0}z=1496.
\tag{40}
\]

于是 \(T\) 的 conductor 为一百六十，genus 与左元素数都为八十。对式 (27) 的全部 \(17t\) 个原 Apéry 值求和，得到

\[
\sum_{v\in\operatorname{Ap}(S_t,17t)}v
=1496t^2+17a\frac{t(t-1)}2,\qquad
c=\mathcal M-17t+1=17t^2+159t-16.
\tag{41}
\]

用原 Apéry genus 公式 \(g(S)=m^{-1}\sum_Av-(m-1)/2\)，准确有

\[
\boxed{
g(S_t)=n(S_t)=\frac{17t^2+159t-16}{2}=\frac c2,\qquad
W(S_t)=4n-c=c>0.
}
\tag{42}
\]

分子为偶数，因为 \(17t^2+159t\equiv t(t+1)\pmod2\)。这里 \(t\) 始终是族参数，\(g(S_t)\) 始终是 genus。

本族还满足 \(\gcd(m,p_1,p_2)=t>1\)、\(a\in T\)，恰在 [原公因子下降](intrinsic-relation-descent.md#公因子的全-apéry-分层下降) 的三生成元基底分支内。式 (42) 直接确认整个族已付。它不满足最小 multiplicity 四生成元负例所必须具有的全部含 \(m\) 三元 gcd 等于一的条件。

取 \(t=3\) 时，得到可手工核对的固定成员

\[
S_3=\langle51,68,72,96\rangle,\qquad
\mathcal M=664,\quad c=614,\quad g(S_3)=n(S_3)=307,\quad W(S_3)=614.
\tag{43}
\]

它仍只是前述纸面无限族的一个成员，本稿没有运行程序来核验这个固定例。

## 局部负值与整体严格支付并存

式 (33)–(35) 还允许在原 \(m=17t\) 下完整求和，明确说明局部失败不导致整体反射差失败。对多表达基值按 \(x=12,15,16,18,19,22\) 排列，\(8x\) 除以十七的商与余数分别为

\[
(5,7,7,8,8,10),\qquad (11,1,9,8,16,6).
\tag{44}
\]

在第 \(k\) 层中，\(ka/(17t)=k+k/t\)。对整数 \(0<r<17\)，恰有 \(\lfloor tr/17\rfloor\) 个 \(k\in\{0,\ldots,t-1\}\) 使 \(r/17+k/t\ge1\)。余数成三对 \((11,6),(1,16),(9,8)\)；因 \(17\nmid t\)，每对的两个 floor 之和均为 \(t-1\)。因此

\[
\begin{aligned}
G_D
&=45t+3t(t-1)+3(t-1)\\
&=\boxed{3t^2+45t-3}.
\end{aligned}
\tag{45}
\]

从式 (34) 的完整共同因子盒求 \(F_D^\delta\)，三个方向分别贡献 \(6t,3t,3t(t-1)\)：前两方向使用 \(\lfloor24i/17\rfloor=i\)、\(\lfloor32j/17\rfloor=j\)，第三方向使用 \(\lfloor ka/(17t)\rfloor=k\)。故

\[
F_D^\delta=\boxed{3t^2+6t}.
\tag{46}
\]

原跨界分配在每个 \(D\) 点上准确为 \(a_\partial=7+4\varepsilon_1+3\varepsilon_2\ge7\)。这仍是原三条实际轴方向上的分配，不是给每份表达各领取七单位。因此

\[
A_{\rm cross}\ge7|D|=42t,\qquad
\sum_{v\in D}H_\partial(v)
=A_{\rm cross}+F_D^\delta-G_D\ge3t+3>0.
\tag{47}
\]

代回原完整反射恒等式 (14)，得到

\[
\boxed{
X_{\rm int}-X_U-Z_D\ge X_D^\delta+3t+3>0.
}
\tag{48}
\]

所以本族不仅满足 Wilf，而且整体有符号反射差严格支付。最大值处的负一只排除了逐值非负这一更强要求。

作为同一全表达接口的额外校准，式 (34) 的原位置 \(\nu\) 在三个方向对 \(F_D\) 的贡献分别为 \(40t,36t,3t(t-1)\)，故

\[
F_D=3t^2+73t,\qquad Z_D=G_D-F_D=-28t-3.
\tag{49}
\]

该负需求没有在式 (47)–(48) 之外被再领取一次。

## 结论范围与端点

三表达支付只需要式 (15) 的三个四次值唯一性；真实局部失败族则直接满足更强的三个五次值全部唯一。族的全 Apéry 分层、全部表达双射、唯一值、继承值及其全部祖先均在原 \(m=17t\) 下证明，没有更换模数，也没有遗漏其他 primitive。

若 \(D=\varnothing\)，全部后缀与跨界量为零，三表达定理为空断言，式 (14) 恢复唯一表达预算。右侧 primitive 若存在，只贡献原链 \(\{0,p_i\}\) 及单点链，所有多表达点在该方向的 \(\nu_i,\delta_i,r_i\) 都为零；这些方向仍保留。普通半群属于空 \(D\) 情形。\(S=\mathbb N_0\) 不是四生成元，不在本文主定理或真实族范围内，其 \(c=n=W=0\) 端点仍然平凡满足 Wilf。

对任何满足式 (15) 且全部 \(D\) 点都落在已支付逐值类型中的半群，式 (14) 仍只能推出

\[
W\ge K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}+X_D^\delta.
\tag{50}
\]

这里必须保留 \(-A_{\rm cross}\)，不能把右边未经证明的非负性视为完成 Wilf 猜想。一般二表达继承关系的整体反射差、以及完整 Wilf 预算的剩余项，仍需另行研究。

本文作者与唯一理论子任务的全部新工作均为纸面推导，没有数学执行或扫描。作者全文自审、唯一理论子任务的参与者全文交审与未参与者独立全文终审均已通过（PASS），见 [独立全文报告](review-three-expression-reflection.md)。本文写成时列出的二表达待解范围仅指本文自身尚未覆盖的部分。本稿没有主张文献新颖性，也没有把这个已付族作为新的反例残域覆盖。
