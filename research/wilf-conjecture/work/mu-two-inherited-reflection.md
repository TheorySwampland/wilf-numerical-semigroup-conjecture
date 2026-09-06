# 二整数层的继承关系反射支付

记录日期：2026-09-07。本批完整重读 [探索入口](../ENTRY.md)、[内禀关系下降](intrinsic-relation-descent.md) 的相关完整接口，以及 [平面三支撑核定理](planar-core.md)。本文按 style-markdown 整理纸面证明，只新增本稿，没有运行数学程序、扫描参数、联网或操作 Git。

本文的主结果是：对全部四生成元数值半群，只要每个非 multiplicity primitive 都大于两倍 multiplicity，继承多表达值的有符号反射差便得到完整支付。这将此前的 \(\mu\ge3\) 门槛降到 \(\mu\ge2\)，无需四次值唯一性，也不限制关系数或首次值之间的交叠。证明先把逐值误差准确写成第二大坐标的余数，再利用表达数和最小支撑分支。

另一命题使用已证平面核定理所强制的三个四次值唯一性，支付 \(\mu=1\) 下含有“不独占任何坐标最大值的表达”的全部多表达点。两项结论都只支付有符号反射差，恢复完整轴链时的跨界容量扣项仍须保留。一般四生成元与一般 Wilf 猜想尚未解决。

审查状态：主证明已由作者与唯一互补理论子任务分别完成纸面推导；成稿后的未参与者独立全文审查已通过（PASS），见 [独立全文报告](review-mu-two-inherited-reflection.md)。

## 原实际表达与轴链

本节允许任意嵌入维数。设最小生成元为

\[
P=\{m,p_1,\ldots,p_d\},\qquad d=e-1,
\qquad A=\operatorname{Ap}(S,m),
\qquad \mathcal M=\max A=c+m-1.
\tag{1}
\]

保留全部非 \(m\) primitive，包括右侧 primitive。用 \([x]_m\) 表示最小非负剩余，并定义

\[
\lambda(v)=\left\lfloor\frac{\mathcal M-v}{m}\right\rfloor,
\qquad \tau(v)=[\mathcal M-v]_m,
\qquad p_i=mq_i+b_i,
\qquad q_i\ge1,\quad 0<b_i<m.
\tag{2}
\]

非 \(m\) primitive 不可能是 \(m\) 的倍数，所以最后一个严格不等式有效。对 \(v\in A\)，其全部生成元表达均不含 \(m\)。若 \(v=u+w\)、\(u,w\in S\)，则 \(u,w\in A\)：否则某个因子减去 \(m\) 后仍在 \(S\)，会使 \(v-m\in S\)。因而以下表达集非空且有限：

\[
\mathcal E(v)=\left\{\alpha\in\mathbb N_0^d:
v=\sum_i\alpha_i p_i\right\},\qquad
\nu_i(v)=\max_{\alpha\in\mathcal E(v)}\alpha_i,
\qquad E(v)=\sum_i\nu_i(v)p_i-v.
\tag{3}
\]

\(\nu\) 逐坐标支配每份表达，但不要求它本身是一份表达。令

\[
U=\{v\in A:|\mathcal E(v)|=1\},\qquad D=A\setminus U,
\qquad \kappa(v)=|\mathcal E(v)|,
\qquad s_{\min}(v)=\min_{\alpha\in\mathcal E(v)}|\operatorname{supp}\alpha|.
\tag{4}
\]

原点与每个非 \(m\) primitive 属于 \(U\)。在实际偏序 \(u\le_Sv\iff v-u\in S\) 下，\(U\) 下闭、\(D\) 上闭，因为给两份不同表达加上同一差的表达仍保持不同。

对方向 \(i\)，把 \(A\) 分成极大实际轴链 \(\{x,x+p_i,\ldots,x+(L-1)p_i\}\)，其中 \(x-p_i\notin S\)、\(L\ge1\)。链上第 \(j\) 个点满足 \(\nu_i(x+jp_i)=j\)。每条链恰有一个 \(U\) 前缀和一个 \(D\) 后缀，允许任一部分为空。

对 \(v\in D\)，按不同表达计数定义各坐标的第二大值；重复的坐标数值不能先去重。减去 \(j e_i\) 给出坐标至少为 \(j\) 的表达与 \(v-jp_i\) 的表达之间的双射，所以

\[
\delta_i(v)=\max\{j\in\mathbb N_0:v-jp_i\in D\},
\qquad r_i(v)=\nu_i(v)-\delta_i(v),
\qquad t_\delta(v)=|\{i:\delta_i(v)>0\}|.
\tag{5}
\]

这里 \(\delta_i\) 是原轴链中 \(D\) 后缀的位置，\(r_i\) 是同一原链的 \(U\) 前缀点数。尤其 \(r_i\) 在整条 \(D\) 后缀上恒定；它可以为零。

## 唯一最大值的归属

当 \(r_i(v)>0\) 时，恰有一份表达独占第 \(i\) 个坐标最大值。对 \(v\in D\) 定义

\[
R(v)=\sum_i r_i(v)p_i,
\qquad
R_\alpha(v)=\sum_{\substack{i:r_i(v)>0\\
\alpha\text{ 独占坐标 }i\text{ 的最大值}}}r_i(v)p_i.
\tag{6}
\]

每个正 \(r_i\) 恰归属一份表达，故 \(\sum_\alpha R_\alpha=R\)。若坐标最大值不由 \(\alpha\) 独占，则 \(\alpha_i\le\delta_i\)，于是

\[
E(v)=\sum_i(\nu_i(v)-\alpha_i)p_i\ge R(v)-R_\alpha(v),
\qquad
(\kappa(v)-1)R(v)\le\kappa(v)E(v),
\qquad R(v)\le2E(v).
\tag{7}
\]

中间不等式由前一式对全部 \(\kappa\) 份表达求和得到。若有一份表达不独占任何坐标最大值，前一式还给出 \(R\le E\)。这按实际表达和坐标归属计数，不把不同关系的权重相加作为供给。

## 原容量与后缀反射

为了明确本稿所支付的量，重述原模数下的完整接口。记 \(n=|S\cap[0,c)|\)、\(W=en-c\)。原 Apéry 列给出

\[
n=\sum_{v\in A}\lambda(v),\qquad
c-n=\sum_{v\in A}\left\lfloor\frac vm\right\rfloor,
\qquad W=dn-(c-n).
\tag{8}
\]

设一条原全链有 \(L\) 点、顶部 \(t\)，其 \(U\) 前缀有 \(r\) 点；\(r>0\) 时前缀顶部为 \(u\)。保留所有方向与单点链，定义

\[
\begin{aligned}
K_{\rm int}&=\sum_i\sum_{\mathcal C}L\lambda(t),&
K_U&=\sum_i\sum_{\mathcal C:r>0}r\lambda(u),\\
A_{\rm cross}&=\sum_i\sum_{\mathcal C:r>0}r(\lambda(u)-\lambda(t)),&
K_D^{\rm top}&=\sum_i\sum_{\mathcal C}(L-r)\lambda(t),\\
K_{\rm int}&=K_U-A_{\rm cross}+K_D^{\rm top}.&&
\end{aligned}
\tag{9}
\]

空前缀不取 \(u\)。这四个容量均非负，但 \(K_U-K_{\rm int}\) 不预设符号；恢复全链须扣回 \(A_{\rm cross}\)，同时加回 \(K_D^{\rm top}\)。

令 \(T_i(v)\) 为原全链顶部，\(T_{U,i}(v)\) 为 \(v\in U\) 所在唯一表达前缀顶部。对 \(V=U,D\)，定义

\[
\begin{aligned}
n_V&=\sum_{v\in V}\lambda(v),&
G_V&=\sum_{v\in V}\left\lfloor\frac vm\right\rfloor,\\
F_V&=\sum_{v\in V}\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,&
Z_V&=G_V-F_V,\\
X_{\rm int}&=\sum_i\sum_{v\in A}\mathbf1_{\{\tau(T_i(v))+[\nu_i(v)p_i]_m\ge m\}},&
X_U&=\sum_i\sum_{v\in U}\mathbf1_{\{\tau(T_{U,i}(v))+[\nu_i(v)p_i]_m\ge m\}}.
\end{aligned}
\tag{10}
\]

\(G_V\) 是原模数下的部分整数商和，不是新半群的 genus。对 \(D\) 后缀另定义

\[
F_\delta(v)=\sum_i\left\lfloor\frac{\delta_i(v)p_i}{m}\right\rfloor,
\qquad F_D^\delta=\sum_{v\in D}F_\delta(v),
\qquad
X_D^\delta=\sum_i\sum_{v\in D}\mathbf1_{\{\tau(T_i(v))+[\delta_i(v)p_i]_m\ge m\}}.
\tag{11}
\]

一条等差链以原顶部反射时有

\[
\lambda(t-jp_i)=\lambda(t)+\left\lfloor\frac{jp_i}{m}\right\rfloor
+\mathbf1_{\{\tau(t)+[jp_i]_m\ge m\}}.
\tag{12}
\]

分别在原全链、\(U\) 前缀与 \(D\) 后缀求和；后缀的位置是 \(\delta_i\)，前缀的位置仍是 \(\nu_i\)。得到

\[
\begin{aligned}
dn&=K_{\rm int}+F_U+F_D+X_{\rm int},\\
dn_U&=K_U+F_U+X_U,\\
dn_D&=K_D^{\rm top}+F_D^\delta+X_D^\delta,\\
X_{\rm int}-X_U-Z_D
&=A_{\rm cross}+F_D^\delta+X_D^\delta-G_D.
\end{aligned}
\tag{13}
\]

最后一式使用式 (9)，是准确的有符号差，不能将 \(X_{\rm int}-X_U\) 先当作非负计数。本稿的目标是支付

\[
X_{\rm int}-X_U\ge Z_D
\quad\Longleftrightarrow\quad
G_D\le A_{\rm cross}+F_D^\delta+X_D^\delta.
\tag{14}
\]

## 跨界取整的准确余数式

对 \(v\in D\)，定义逐值原跨界容量和进位指标

\[
a_\partial(v)=\sum_{i:r_i(v)>0}r_i(v)\bigl(\lambda(v-p_i)-\lambda(v)\bigr),
\qquad \varepsilon_i(v)=\mathbf1_{\{\tau(v)+b_i\ge m\}}.
\tag{15}
\]

正 \(r_i\) 保证 \(v-p_i\in A\)，零项不要求一个不存在的前驱。每条 \(D\) 后缀的 \(r_i\) 恒定，逐边差分望远镜相消，所以

\[
A_{\rm cross}=\sum_{v\in D}a_\partial(v),
\qquad a_\partial(v)=\sum_i r_i(v)(q_i+\varepsilon_i(v)).
\tag{16}
\]

这从原实际链精确分配同一份跨界容量。不同关系即使共享唯一表达前驱，也没有获得额外重复供给。

定义

\[
R_b(v)=\sum_i r_i(v)b_i,
\qquad \Delta(v)=E(v)-R_b(v),
\qquad B_\delta(v)=\sum_i[\delta_i(v)p_i]_m,
\qquad H_\partial(v)=a_\partial(v)+F_\delta(v)-\left\lfloor\frac vm\right\rfloor.
\tag{17}
\]

**引理 1（准确余数误差）。** 对任意嵌入维数及任意 \(v\in D\)，有

\[
\boxed{
H_\partial(v)=\sum_i r_i(v)\varepsilon_i(v)
-\left\lfloor\frac{B_\delta(v)-\Delta(v)}m\right\rfloor.
}
\tag{18}
\]

**证明。** 由 \(v=\sum_i\nu_i p_i-E\)、\(\nu_i=\delta_i+r_i\)，有

\[
\begin{aligned}
\left\lfloor\frac vm\right\rfloor
&=\sum_i\nu_iq_i+
\left\lfloor\frac{\sum_i\delta_i b_i+R_b-E}{m}\right\rfloor,\\
a_\partial+F_\delta
&=\sum_i\nu_iq_i+\sum_i\left\lfloor\frac{\delta_i b_i}{m}\right\rfloor
+\sum_i r_i\varepsilon_i.
\end{aligned}
\tag{19}
\]

在第一行中再分离每个 \(\delta_i b_i\) 的整数商，剩余和正是 \(B_\delta\)。两行相减即为式 (18)。整个推导允许 \(B_\delta-\Delta\) 为负，所用 floor 始终向下取整。证毕。

**引理 2（普遍局部界）。** 在任意嵌入维数，对 \(v\in D\)，

\[
\Delta(v)>0,
\qquad
H_\partial(v)\ge-\bigl(t_\delta(v)-1\bigr)_+.
\tag{20}
\]

其中 \(x_+=\max(x,0)\)。因此 \(t_\delta(v)\le1\) 时该点已支付；四生成元中每点的这一局部缺口至多为二。

**证明。** 因 \(p_i=mq_i+b_i>2b_i\)，若 \(R>0\)，式 (7) 给

\[
R_b<\frac R2\le E,
\qquad \Delta>0.
\tag{21}
\]

若 \(R=0\)，则 \(R_b=0\)，而两份不同表达使 \(\nu\) 严格支配其中至少一份表达的某个坐标，故 \(E>0\)，同样得到 \(\Delta>0\)。令 \(k=t_\delta\)。当 \(k\ge1\) 时，\(B_\delta<km\)，故 \(\lfloor(B_\delta-\Delta)/m\rfloor\le k-1\)；当 \(k=0\) 时，该 floor 至多为负一。式 (18) 的进位项非负，遂得式 (20)。证毕。

这个结论针对原逐边分配，未宣称不同点的局部缺口同时达到上界，也没有把它们当作已经实现的反例。

## 四生成元的振幅界

以下假设 \(e=4\)、\(d=3\)，并记

\[
p_{\min}=\min_i p_i,
\qquad \mu=\min_iq_i\ge1,
\qquad p_{\min}\ge\mu m+1.
\tag{22}
\]

**引理 3（两个振幅下界）。** 任意 \(v\in D\) 有

\[
E(v)\ge2p_{\min};
\qquad s_{\min}(v)=3\Longrightarrow E(v)\ge3p_{\min}.
\tag{23}
\]

**证明。** 任取不同表达 \(\alpha,\beta\)，取消共同坐标，令 \(\gamma_+=(\beta-\alpha)_+\)、\(\gamma_-=(\alpha-\beta)_+\)。它们具有不交支撑和同一个正权重 \(w\)。两边次数均至少为二，否则某个 primitive 被非平凡分解。又有

\[
\nu(v)\ge\max(\alpha,\beta)=\alpha+\gamma_+,
\qquad E(v)\ge w\ge2p_{\min}.
\tag{24}
\]

若 \(s_{\min}(v)=3\)，两边次数不可能都为二。在三个坐标中，次数都为二且支撑不交，只有两份纯平方，或一份纯平方与另两根的平方自由乘积。前者会使不同 primitive 相等；后者给出 \(2p_i=p_j+p_k\)。这时从任意三支撑表达出发，反复把 \(p_j+p_k\) 换成 \(2p_i\)，直到 \(j,k\) 中一个系数为零，便得到至多二支撑表达，矛盾。

因此至少一边次数为三或更大，\(w\ge3p_{\min}\)。结合式 (24) 即得第二界。该论证不要求混合二次或四次值唯一，也不依赖任何已经支付 Wilf 的形状定理。证毕。

## 二整数层的完整反射差支付

**定理 4。** 对任意四生成元数值半群，若 \(\mu\ge2\)，则每个 \(v\in D\) 满足

\[
\boxed{a_\partial(v)+F_\delta(v)\ge\left\lfloor\frac vm\right\rfloor.}
\tag{25}
\]

因此

\[
\boxed{
G_D\le A_{\rm cross}+F_D^\delta,
\qquad X_{\rm int}-X_U-Z_D\ge X_D^\delta\ge0.
}
\tag{26}
\]

**证明。** 现在每个 \(q_i\ge2\)，所以

\[
p_i=mq_i+b_i>3b_i,
\qquad R>0\Longrightarrow R_b<\frac R3.
\tag{27}
\]

若 \(R=0\)，由引理 3，\(\Delta=E\ge2p_{\min}\ge4m+2>2m\)。又 \(B_\delta<3m\)，故式 (18) 的 floor 至多为零，该点已支付。

以下设 \(R>0\)。若 \(\kappa\ge3\)，式 (7) 给 \(R\le\kappa E/(\kappa-1)\le3E/2\)，结合式 (27)、引理 3 得到

\[
\Delta=E-R_b>\frac E2\ge p_{\min}\ge2m+1>2m.
\tag{28}
\]

于是 \(B_\delta-\Delta<m\)，式 (18) 的 floor 仍至多为零。

剩下 \(\kappa=2\)，把两份表达记为 \(\alpha,\beta\)。按表达计数的第二大坐标此时准确为逐坐标较小者，所以

\[
\delta_i=\min(\alpha_i,\beta_i),
\qquad t_\delta\le s_{\min}(v),
\qquad \Delta>\frac E3.
\tag{29}
\]

最后一个严格不等式由 \(R\le2E\) 和式 (27) 得到。若 \(s_{\min}\le2\)，引理 3 给

\[
B_\delta<2m,
\qquad \Delta>\frac{2p_{\min}}3\ge\frac{4m+2}3>m,
\qquad B_\delta-\Delta<m.
\tag{30}
\]

若 \(s_{\min}=3\)，则使用引理 3 的加强部分：

\[
B_\delta<3m,
\qquad \Delta>\frac{3p_{\min}}3=p_{\min}\ge2m+1>2m,
\qquad B_\delta-\Delta<m.
\tag{31}
\]

所有分支均有 \(\lfloor(B_\delta-\Delta)/m\rfloor\le0\)，式 (18) 的另一项非负，证明式 (25)。对全部实际 \(D\) 值求和，用式 (16)、(13) 得到式 (26)。证毕。

这里未使用四次值唯一性、公因子限制、首次关系反链条件，或任何数值枚举。多表达点可以继承并交叠任意多个已有关系。证明没有使用 \(X_D^\delta\) 补差，所以得到的结论比式 (14) 略强。

## 一整数层中的附加支付

本节继续设 \(e=4\)，另外假设

\[
2p_1+p_2+p_3,\quad p_1+2p_2+p_3,\quad p_1+p_2+2p_3
\quad\text{全部属于 }U.
\tag{32}
\]

[平面三支撑核定理](planar-core.md) 的推论 2 已证明：四生成元若有 \(W<0\)，必满足式 (32)。本文只把这个已证结果用作本节的条件；定理 4 不依赖它。

**引理 5（四次唯一性给出的振幅）。** 在式 (32) 下，每个实际 \(v\in D\) 都有

\[
E(v)\ge4p_{\min}\ge4\mu m+4.
\tag{33}
\]

**证明。** 唯一表达的 Apéry 值的每个坐标因子仍是唯一表达 Apéry 值，因为任何替代表达可加回余因子。因此式 (32) 强制全部纯次数至多二，以及全部二支撑次数至多三的相应值唯一。

对引理 3 的任意消去关系 \(\gamma_+,\gamma_-\)，共同权重 \(w\) 是 \(v\) 的 Apéry 因子，并有这两份不同表达。故纯侧次数至少为三，二支撑侧次数至少为四。三个坐标中，两侧非空且支撑不交，只能是纯侧对纯侧，或纯侧对二支撑侧。前一种若两侧次数都为三，会使不同 primitive 相等；因此两种情况均至少有一侧次数为四或更大。于是 \(w\ge4p_{\min}\)，再用 \(E\ge w\)。这里只使用一份关系的下界，没有把多个关系的权重累加。证毕。

**命题 6。** 假设式 (32)。若 \(v\in D\) 有一份表达不独占任何坐标最大值，则该点满足式 (25)，即使 \(\mu=1\) 也成立。

**证明。** 由式 (7) 有 \(R\le E\)。若 \(R>0\)，使用式 (21) 与引理 5 得到

\[
\Delta>\frac E2\ge2p_{\min}\ge2m+2>2m.
\tag{34}
\]

若 \(R=0\)，则 \(\Delta=E\ge4p_{\min}>2m\)。因为 \(B_\delta<3m\)，式 (18) 的 floor 至多为零，所以 \(H_\partial\ge0\)。证毕。

在三个坐标中，最多只有三份表达能够独占某个坐标最大值。因此满足式 (32) 的 \(\mu=1\) 半群中，全部 \(\kappa\ge4\) 的点，以及 \(\kappa=3\) 但有一份表达不独占最大值的点，都被命题 6 支付。结合引理 2，尚可能需要另行处理的逐值类型只有

\[
\begin{cases}
\kappa(v)=2,\quad t_\delta(v)\ge2;\\
\kappa(v)=3,\quad t_\delta(v)\ge2,
\quad\text{每份表达恰独占一个不同方向的最大值。}
\end{cases}
\tag{35}
\]

这是当前证明未覆盖的类型清单，不是这些点确实产生负 \(H_\partial\) 的存在断言。它也不是仅按表达数筛选的完整 Wilf 条件。

后一类型有一个准确的结构描述。按独占方向将表达记为 \(\alpha^{(1)},\alpha^{(2)},\alpha^{(3)}\)，并令 \(d^{(i)}=\nu-\alpha^{(i)}\)。则

\[
d_i^{(i)}=0,\qquad d_j^{(i)}\ge r_j>0\quad(j\ne i),
\qquad \sum_jd_j^{(i)}p_j=E(v)\quad(i=1,2,3).
\tag{36}
\]

因此三份缺陷向量分别在三个正二轴平面上具有同一实际权重。不能据此把 \(E(v)\) 当作 Apéry 值；没有这一步，就不能对这些缺陷向量再次直接调用式 (32) 的唯一性。本稿没有继续消去这一剩余分支。

## 完整预算中的剩余项

由式 (8)、(10)、(13)，始终有

\[
\begin{aligned}
W&=K_{\rm int}-Z_U-Z_D+X_{\rm int}\\
&=K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}
+(X_{\rm int}-X_U-Z_D)\\
&=K_U-Z_U+X_U+dn_D-G_D.
\end{aligned}
\tag{37}
\]

定理 4 或在所有 \(D\) 点上适用的命题 6，因而只给出

\[
W\ge K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}+X_D^\delta.
\tag{38}
\]

右边尚未证明普遍非负。不得删去 \(-A_{\rm cross}\)，也不得在这个式子上再免费加一次 \(-Z_D\)。本稿改进的是完整预算中已经准确指定的一项，未证明整个实际容量判据，更未证明一般 Wilf 猜想。

如果 \(D=\varnothing\)，全部后缀量与跨界量为零，定理的逐值断言为空，恒等式恢复原唯一表达预算。若有右侧 primitive \(p_i\ge c\)，其唯一非平凡原轴链为 \(\{0,p_i\}\)，两点均在 \(U\)，其余链是单点；所有 \(D\) 点在该方向的 \(\nu_i,\delta_i,r_i\) 都为零。这些方向仍保留在原 \(d\) 个方向求和中。

普通半群 \(m\ge2\) 的 Apéry 值全部唯一，故也由上述空后缀端点覆盖。对于 \(S=\mathbb N_0\)，有 \(m=1,d=0,A=\{0\},\mathcal M=c=n=W=0\)，所有轴和为空；任意维数的恒等式仍成立，而 \(\mu\) 与四生成元定理不适用于这个端点。

主定理的依赖是本文重证的全部表达、第二大坐标、归属不等式与原链反射接口，以及已在本文完整重证的四生成元振幅引理。只有一整数层附加命题借助平面核定理所提供的四次唯一性条件。本稿作者与唯一理论子任务均未执行数学程序；任何后续静态审查不会被记作独立数学执行。
