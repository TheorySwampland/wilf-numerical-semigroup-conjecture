# 首次关系振幅与唯一表达边界

记录日期：2026-09-06。本批先完整重读 [探索入口](../ENTRY.md)，再从 [实际轴链与多表达修正](intrinsic-axis-chain.md) 继续研究唯一表达混合值的需求。本文按 Markdown 技能整理纸面推导；作者与唯一理论子任务分别核验构造和主要公式，未参与构造的审查者已独立重建全部四十四式与全部参数端点，结论通过，见 [全文审查](review-first-relation-amplitude.md)。

本文证明唯一表达 Apéry 值构成实际半群偏序的下闭集，首次多表达值的全部表达具有两两不交的支撑，并建立沿实际偏序单调传播的关系振幅。振幅给出逐实际值的需求上界，每个目标只计一次。当非 \(m\) 方向恰有三个时，三支撑唯一表达值进入多表达域会遇到继承了较早关系的边界，因此只研究首次关系目标不足以处理这类边界。

另给出一个真实嵌入维数四的无限族：首次多表达目标的负需求为 \(2N\)，其唯一表达真前驱的正需求总和为 \(N(N-1)/2\)。当 \(N\ge6\) 时，首次目标独自支付全部这些前驱的规则失败。这个结论不否定完整实际容量判据，更不是 Wilf 反例。截断唯一表达域时必须保留的容量扣项与反射变化在文中单独列出。

本文作者与唯一理论子任务均未运行数学程序、扫描参数、联网或操作 Git；本路线只新增本文。这一执行记录限定于本文路线。

## 实际需求与表达

设 \(S\subseteq\mathbb N_0\) 为数值半群，最小生成元为

\[
P=\{m,p_1,\ldots,p_d\},\qquad d=e-1,\qquad p_i>m.
\]

全部非 \(m\) primitive 都包含在这些方向中，包含位于 conductor 右侧的 primitive。记

\[
A=\operatorname{Ap}(S,m),\qquad
\mathcal M=\max A=c+m-1,\qquad
\lambda(v)=\left\lfloor\frac{\mathcal M-v}{m}\right\rfloor,
\quad v\in A.
\tag{1}
\]

因此 \(\lambda(v)=\lceil(c-v)/m\rceil\ge0\)。记 \(n=|S\cap[0,c)|\)、\(g=c-n\) 及 \(W=en-c\)。Apéry 列给出

\[
n=\sum_{v\in A}\lambda(v),\qquad
g=\sum_{v\in A}\left\lfloor\frac vm\right\rfloor,
\qquad W=dn-g.
\tag{2}
\]

若 \(u\in S\) 且 \(v-u\in S\)、\(v\in A\)，则 \(u,v-u\in A\)：任一差去 \(m\) 后仍在 \(S\)，都会推出 \(v-m\in S\)。特别地，Apéry 值的任意生成元表达都不含 \(m\)。定义其全部 primitive 表达

\[
\mathcal E(v)
=\left\{\alpha\in\mathbb N_0^d:
v=\sum_i\alpha_i p_i\right\},
\qquad
\nu_i(v)=\max\{j\in\mathbb N_0:v-jp_i\in S\}.
\tag{3}
\]

表达集非空且有限，\(\nu_i(v)=\max_{\alpha\in\mathcal E(v)}\alpha_i\)。这些坐标最大值可由不同表达实现，不要求 \(\nu(v)\) 本身是一份表达。定义

\[
z_{\rm int}(v)
=\left\lfloor\frac vm\right\rfloor
-\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,
\qquad
Z_{\rm int}=\sum_{v\in A}z_{\rm int}(v).
\tag{4}
\]

\(z_{\rm int}(v)\) 是允许为负的逐值实际需求。对一份表达 \(\alpha\in\mathcal E(v)\)，另记

\[
\zeta(\alpha)
=\left\lfloor\frac vm\right\rfloor
-\sum_i\left\lfloor\frac{\alpha_i p_i}{m}\right\rfloor
=\left\lfloor\frac{\sum_i[\alpha_i p_i]_m}{m}\right\rfloor.
\tag{5}
\]

其中 \([\,\cdot\,]_m\) 表示最小非负剩余。若 \(\alpha\) 的支撑大小为 \(s>0\)，则 \(0\le\zeta(\alpha)\le s-1\)；原点的空表达满足 \(\zeta=0\)。唯一表达值有 \(\nu=\alpha\)，因而 \(z_{\rm int}=\zeta\ge0\)。

固定方向 \(i\)，\(A\) 按实际加法分成极大链

\[
\mathcal C=\{x,x+p_i,\ldots,x+(L-1)p_i\},
\quad x-p_i\notin S,
\quad t=x+(L-1)p_i,
\quad t+p_i\notin A.
\tag{6}
\]

\(L\ge1\) 是点数。链上 \(\nu_i(x+jp_i)=j\)。设 \(T_i(v)\) 为 \(v\) 所在链的顶部，并用 \(\tau(v)=[\mathcal M-v]_m\) 表示反射余数。原实际轴量为

\[
\begin{aligned}
K_{\rm int}&=\sum_i\sum_{\mathcal C}L\lambda(t),\\
F&=\sum_i\sum_{v\in A}
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,\\
X_{\rm int}&=\sum_i\sum_{v\in A}
\mathbf1_{\{\tau(T_i(v))+[\nu_i(v)p_i]_m\ge m\}}.
\end{aligned}
\tag{7}
\]

在每条链中反射 \(x+jp_i\mapsto t-jp_i\)，可得 \(K_{\rm int}+X_{\rm int}=dn-F\)。结合式 (2)、(4)，即

\[
W=K_{\rm int}-Z_{\rm int}+X_{\rm int}.
\tag{8}
\]

沿用前文的实际可加高度

\[
h_A(v)=\max\left\{\sum_i\gamma_i:
\gamma\in\mathbb N_0^d,
\ v+\sum_i\gamma_i p_i\in A\right\},
\qquad
C_{\rm int}=\sum_i\sum_{\mathcal C}Lh_A(t).
\tag{9}
\]

这是可加 primitive 的最大项数。因 \(\mathcal M-v\ge h_A(v)(m+1)\)，有 \(\lambda(v)\ge h_A(v)\)，故 \(0\le C_{\rm int}\le K_{\rm int}\)。一般 \(C_{\rm int}+X_{\rm int}\ge Z_{\rm int}\) 是否成立仍是本路线未解决的问题。

## 唯一表达域

在 \(A\) 上使用实际偏序

\[
u\le_S v\quad\Longleftrightarrow\quad v-u\in S,
\qquad
U=\{v\in A:|\mathcal E(v)|=1\},
\qquad
D=A\setminus U.
\tag{10}
\]

**命题 1。** \(U\) 是该偏序的下闭集，\(D\) 是上闭集。原点和全部非 \(m\) primitive 属于 \(U\)。每条实际轴链与 \(U\) 的交是前缀，允许空前缀或整条链。

**证明。** 若 \(u\le_S v\)、\(u\) 有两份不同表达，把 \(v-u\) 的任意 primitive 表达分别加到这两份表达上，得到 \(v\) 的两份不同表达。因此多表达向上继承。原点只有空表达；primitive 的非平凡第二表达会违反其最小生成元性质。链上每次加 \(p_i\) 都沿 \(\le_S\) 向上，所以一旦离开 \(U\)，便不能再进入。证毕。

令 \(\alpha(v)\) 为 \(v\in U\) 的唯一表达，则

\[
B_U=\{\alpha(v):v\in U\}\subseteq\mathbb N_0^d
\tag{11}
\]

是坐标下闭集。确实，\(0\le\beta\le\alpha(v)\) 对应 \(v\) 的实际因子，必在 \(U\)，其唯一表达就是 \(\beta\)。\(B_U\) 的权值模 \(m\) 两两不同，但当 \(D\ne\varnothing\) 时它只有 \(m-|D|<m\) 个值；不能据此给它配置新模数，或把它当成完整的剩余系。

## 首次多表达值

称 \(w\in D\) 为首次多表达值，若不存在 \(u\in D\) 满足 \(u<_S w\)。这里“首次”指实际偏序极小，不是选取某个数值排序中的第一项。写

\[
\mathcal E(w)=\{\alpha^{(1)},\ldots,\alpha^{(r)}\},
\qquad r\ge2.
\tag{12}
\]

**命题 2。** 这些表达的支撑两两不交。全部真前驱恰为这些表达的因子盒删除顶部后的实际值之并；不同盒删除顶部后的值集仅在原点相交。

**证明。** 若两份不同表达都在坐标 \(i\) 上为正，各减去一个 \(p_i\) 会给 \(w-p_i\in A\) 两份不同表达，与首次性矛盾。

若 \(u<_S w\)，把 \(u\) 与 \(w-u\) 的表达相加，得到式 (12) 中某份 \(\alpha^{(\ell)}\)。所以 \(u\) 对应某个 \(0\le\beta<\alpha^{(\ell)}\)，其中严格号表示 \(\beta\ne\alpha^{(\ell)}\)。反过来，每个这样的因子都是 \(w\) 的真前驱，故唯一表达。若两个不同盒产生同一非零真前驱，它会具有支撑分别落在两个不交集合中的不同表达，矛盾。证毕。

记 \(s_\ell=|\operatorname{supp}\alpha^{(\ell)}|\)。每份表达非空，且

\[
\sum_{\ell=1}^r s_\ell\le d,
\qquad
\nu_i(w)=\sum_{\ell=1}^r\alpha_i^{(\ell)},
\qquad
\sum_i\nu_i(w)p_i=rw.
\tag{13}
\]

因此首次值的需求精确满足

\[
\begin{aligned}
z_{\rm int}(w)
&=\sum_{\ell=1}^r\zeta(\alpha^{(\ell)})
-(r-1)\left\lfloor\frac wm\right\rfloor,\\
-z_{\rm int}(w)
&\ge(r-1)\left\lfloor\frac wm\right\rfloor-d+r.
\end{aligned}
\tag{14}
\]

每个因子盒的支撑至多 \(d-1\)，因为至少还存在一份非空且支撑不交的表达。当 \(d=3\) 时，首次关系的支撑类型只有“两份纯幂”“纯幂与二支撑表达”或“三份纯幂”。所以首次多表达值的每个真前驱都至多使用两个方向。

还有一个说明边界位置的直接推论。设 \(u\in U\) 的唯一表达 \(\alpha\) 使用全部 \(d\) 个方向，且 \(w=u+p_i\in D\)。若 \(\beta\ne\alpha+e_i\) 是 \(w\) 的另一份表达，必有 \(\beta_i=0\)，否则减去 \(e_i\) 会使 \(u\) 多表达。选 \(j\in\operatorname{supp}\beta\)，则 \(j\ne i\)、\(\alpha_j>0\)，从而

\[
w-p_j
\quad\hbox{具有不同表达}\quad
\alpha+e_i-e_j\quad\hbox{与}\quad\beta-e_j.
\tag{15}
\]

于是 \(w-p_j\in D\)，\(w\) 并非首次多表达值。特别地，当 \(d=3\) 时，三支撑唯一表达值进入多表达域会遇到已有多表达前驱的目标。首次目标分析不能独自控制这类继承边界。

## 关系振幅与实际余数

对所有 \(v\in A\) 定义

\[
E(v)=\sum_i\nu_i(v)p_i-v\ge0,
\qquad
t(v)=|\{i:\nu_i(v)>0\}|,
\qquad
\zeta_\nu(v)
=\left\lfloor\frac{\sum_i[\nu_i(v)p_i]_m}{m}\right\rfloor.
\tag{16}
\]

非负性来自 \(\nu(v)\) 逐坐标支配任意一份表达。全域有

\[
0\le\zeta_\nu(v)\le(t(v)-1)_+.
\tag{17}
\]

其中 \((a)_+=\max(a,0)\)；原点满足 \(t=E=\zeta_\nu=0\)。\(t(v)\) 是全部实际表达支撑的并集大小，不是某份选定表达的支撑大小。

**命题 3。** 关系振幅沿实际偏序单调，且需求具有下列精确公式：

\[
u\le_S v\ \Longrightarrow\ E(u)\le E(v),
\qquad
z_{\rm int}(v)
=\zeta_\nu(v)
-\left\lfloor\frac{E(v)+[v]_m}{m}\right\rfloor.
\tag{18}
\]

**证明。** 取 \(v-u=\sum_i\gamma_i p_i\)。差的表达不含 \(m\)，否则 \(v-m\in S\)。对每个 \(i\)，

\[
v-(\nu_i(u)+\gamma_i)p_i
=(u-\nu_i(u)p_i)+\sum_{j\ne i}\gamma_jp_j\in S.
\]

因此 \(\nu_i(v)\ge\nu_i(u)+\gamma_i\)，乘以 \(p_i\) 求和，再减去 \(v=u+\sum_i\gamma_i p_i\)，得到振幅单调性。

另一方面，\(\sum_i\nu_i(v)p_i=v+E(v)\)，故

\[
\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor
=\left\lfloor\frac{v+E(v)}m\right\rfloor-\zeta_\nu(v)
=\left\lfloor\frac vm\right\rfloor
+\left\lfloor\frac{E(v)+[v]_m}{m}\right\rfloor
-\zeta_\nu(v).
\]

代入式 (4) 即得式 (18)。证毕。这里使用的是实际值余数 \([v]_m\)，与轴反射的 \(\tau(v)=[\mathcal M-v]_m\) 不同。

若 \(w\) 是首次多表达值，式 (13) 给出

\[
E(w)=(r(w)-1)w,
\qquad r(w)=|\mathcal E(w)|.
\tag{19}
\]

每个 \(v\in D\) 下方都有首次多表达值：在有限非空集合 \(\{u\in D:u\le_S v\}\) 中取极小元即可。故可定义最强首次祖先振幅

\[
a_*(v)
=\max_{\substack{w\le_S v\\w\text{ 为首次多表达值}}}
(r(w)-1)w,
\qquad v\in D.
\tag{20}
\]

结合式 (17)—(19) 得到

\[
\boxed{
z_{\rm int}(v)
\le t(v)-1
-\left\lfloor\frac{a_*(v)+[v]_m}{m}\right\rfloor,
\qquad v\in D.
}
\tag{21}
\]

该式在每个实际目标上使用一次。多个首次祖先提供的是同一振幅的不同下界，取最大值即可，不能把它们相加后重复降低同一目标的需求。式 (21) 保留首次关系的数值大小；它本身不证明其他目标或唯一表达前驱的需求已经得到容量支付。

## 截断唯一表达域的容量变化

在一条式 (6) 的全实际链中，设 \(U\) 前缀有 \(r\) 个点，\(0\le r\le L\)。当 \(r>0\) 时令 \(u=x+(r-1)p_i\) 为此前缀顶部，全链顶部仍记为 \(t\)。截断量始终使用原半群的 \(m\)、\(\mathcal M\) 和 \(\lambda\)。定义

\[
\begin{aligned}
K_U&=\sum_i\sum_{\mathcal C:r>0}r\lambda(u),\\
A_{\rm cross}&=\sum_i\sum_{\mathcal C:r>0}
r\bigl(\lambda(u)-\lambda(t)\bigr)\ge0,\\
K_D^{\rm top}&=\sum_i\sum_{\mathcal C}(L-r)\lambda(t)\ge0.
\end{aligned}
\tag{22}
\]

空前缀对前两项贡献零；全在 \(U\) 中的链有 \(r=L\)、\(u=t\)，对后两项贡献零。逐链恒等式

\[
r\lambda(u)-L\lambda(t)
=r\bigl(\lambda(u)-\lambda(t)\bigr)-(L-r)\lambda(t)
\]

在 \(r=0\) 时把含 \(u\) 的项约定为零，便给出

\[
\boxed{K_{\rm int}=K_U-A_{\rm cross}+K_D^{\rm top}.}
\tag{23}
\]

所以截断链顶形成 \(A_{\rm cross}\) 项，同时移除 \(K_D^{\rm top}\)；两者的净效应不预设符号。将截断容量用于完整问题时，必须按式 (23) 扣回前者并恢复后者。

为把反射差也保留，令 \(V\) 分别为 \(U,D\)，定义

\[
n_V=\sum_{v\in V}\lambda(v),
\qquad
G_V=\sum_{v\in V}\left\lfloor\frac vm\right\rfloor,
\qquad
F_V=\sum_i\sum_{v\in V}
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,
\qquad Z_V=G_V-F_V.
\tag{24}
\]

\(G_U,G_D\) 只是原模数下的部分整数商和，未被赋予新半群的 genus 含义。对 \(v\in U\)，令 \(T_{U,i}(v)\) 为其 \(U\) 前缀顶部，定义

\[
X_U=\sum_i\sum_{v\in U}
\mathbf1_{\{\tau(T_{U,i}(v))+[\nu_i(v)p_i]_m\ge m\}}.
\tag{25}
\]

每条 \(U\) 前缀仍从原链起点开始，所以 \(\nu_i(v)\) 仍是其前缀内的位置。反射前缀 \(x+jp_i\mapsto u-jp_i\) 给出

\[
K_U+X_U=dn_U-F_U.
\tag{26}
\]

这一步只是对前缀做有限置换，不需要 \(U\) 是完整剩余系。与式 (7)、(8) 的全链关系相减，得到

\[
(K_{\rm int}-K_U)+(X_{\rm int}-X_U)
=dn_D-F_D,
\tag{27}
\]

以及完整的截断账本

\[
\boxed{
W=K_U-Z_U+X_U+dn_D-G_D.
}
\tag{28}
\]

\(X_{\rm int}-X_U\) 不保证非负，也不等于只在 \(D\) 上计数的进位，因为 \(U\) 中每个点使用的链顶可能变化。式 (23)、(27)、(28) 表示同一份容量变化；不能保留截断容量 \(K_U\)，又把 \(-Z_D\) 作为独立供给加上去而漏掉边界与反射变化。

所有单点链和空前缀均包含在这些式子中。若某 \(p_i\ge c\)，该方向唯一可能的非单点链为 \(\{0,p_i\}\)：对非零 \(v\in A\)，有 \(v\ge m+1\)，故 \(v+p_i>\mathcal M\)。\(\{0,p_i\}\) 全在 \(U\)，其他点仍作为单点链保留，因而右方向也不造成例外。若 \(D=\varnothing\)，则 \(A_{\rm cross}=K_D^{\rm top}=0\)，全部截断式恢复全链式。ordinary 半群 \(\{0\}\cup[m,\infty)\)、\(m\ge2\) 的 Apéry 值全部唯一表达；\(S=\mathbb N_0\) 时 \(m=1\)、\(d=0\)、\(A=\{0\}\)、\(c=\mathcal M=n=W=0\)，空轴和使所有式子直接成立。

## 首次目标拥挤的真实无限族

以下 \(M\) 是辅助半群的 multiplicity，不是式 (1) 的 \(\mathcal M\)。对整数 \(N\ge2\)，令

\[
\begin{aligned}
M&=N(N+1),& B&=(N+1)^2,& C&=B+1,\\
w&=(N-1)B+NC=(2N+1)M-1,\\
T&=\langle M,B,C\rangle,
&S_N&=\langle2M,2B,2C,w\rangle.
\end{aligned}
\tag{29}
\]

\(M\) 为偶数，\(w\) 为奇数。\(B,C\) 相邻，所以 \(T\) 的生成元最大公因数为一；它们满足 \(M<B<C<2M\)，其中最后一个不等式等价于 \(N^2>2\)。因此三者均为 primitive，\(T\) 是 multiplicity 为 \(M\) 的数值半群。

### 辅助矩形的完整 Apéry 证明

有两条严格降低非 \(M\) 部分实际值的关系

\[
NB=(N+1)M,
\qquad
(N+1)C=2B+NM.
\tag{30}
\]

因此任何 \(iB+jC\) 若不在矩形 \(0\le i<N\)、\(0\le j\le N\) 中，就可使用其中一条关系，写成较小的非负 \(B,C\) 组合加上正倍数 \(M\)。非 \(M\) 部分的实际值严格下降，故反复操作必终止。

矩形中共有 \(N(N+1)=M\) 个值，而且剩余类两两不同。若

\[
iB+jC\equiv i'B+j'C\pmod M,
\]

先模 \(N+1\) 得 \(j\equiv j'\pmod{N+1}\)，由 \(0\le j,j'\le N\) 得 \(j=j'\)；再模 \(N\)，由 \(B\equiv1\pmod N\) 及 \(0\le i,i'<N\) 得 \(i=i'\)。于是

\[
A_T=\operatorname{Ap}(T,M)
=\{iB+jC:0\le i<N,\ 0\le j\le N\}.
\tag{31}
\]

为同时证明最小性和全部表达的唯一性，设矩形值 \(a\) 有任意生成元表达 \(a=hM+i'B+j'C\)。将右边的非 \(M\) 部分按式 (30) 降到矩形。剩余类唯一性强制终值仍为 \(a\)，而整个过程提取的 \(M\) 系数非负，发生任何一次降阶就严格为正。实际值相等遂强制 \(h=0\)、无任何降阶、\((i',j')\) 等于 \(a\) 的原坐标。这既排除了 \(a-M\in T\)，也穷尽了全部生成元表达。每个 \(A_T\) 值均唯一表达。

矩形的最大值为 \(w\)，所以辅助 conductor 为 \(c_T=w-M+1=2NM\)。

### 原半群的 primitive 与完整表达

由于 \(w\in T\) 且为奇数，奇根次数按奇偶归并给出不交并

\[
S_N=2T\ \sqcup\ (w+2T).
\tag{32}
\]

这也说明 \(S_N\) 为数值半群。直接地，偶生成元的最大公因数为二，加入奇数 \(w\) 后最大公因数为一。又有

\[
2M<2B<2C<4M,
\qquad
w-2C=(N+1)(2N^2-N-2)-3>0
\quad(N\ge2).
\]

所以 \(m(S_N)=2M\)。\(2B,2C\) 均小于两倍 multiplicity，必为 primitive；\(w\) 不能由偶生成元表示，因此也是 primitive。故 \(e(S_N)=4\)，非 \(m\) 方向恰为

\[
p_1=2B,\qquad p_2=2C,\qquad p_3=w.
\tag{33}
\]

在式 (32) 中分别减去 \(2M\) 可知

\[
A_N=\operatorname{Ap}(S_N,2M)
=2A_T\ \sqcup\ (w+2A_T),
\qquad
\max A_N=3w,
\qquad
c_N=3w-2M+1=(6N+1)M-2.
\tag{34}
\]

这里恰有 \(2M\) 个 Apéry 值。其全部表达如下，括号为式 (33) 的三坐标：

| 实际值 | 参数条件 | 全部 primitive 表达 |
| --- | --- | --- |
| \(2(iB+jC)\) | \(0\le i<N,\ 0\le j\le N,\ (i,j)\ne(N-1,N)\) | \((i,j,0)\) |
| \(2w\) | \((i,j)=(N-1,N)\) | \((N-1,N,0)\)、\((0,0,2)\) |
| \(w+2(iB+jC)\) | \(0\le i<N,\ 0\le j\le N,\ (i,j)\ne(N-1,N)\) | \((i,j,1)\) |
| \(3w\) | \((i,j)=(N-1,N)\) | \((N-1,N,1)\)、\((0,0,3)\) |

**穷尽性证明。** Apéry 值的表达不含 \(2M\)。对偶值 \(2a\)、\(a\in A_T\)，奇根 \(w\) 的次数为偶数；因为 \(2a\le2w\)，该次数只能是零或二。次数二强制 \(a=w\)，且其他项全零；次数零则由式 (31) 的唯一性固定另外两坐标。对奇值 \(w+2a\le3w\)，奇根次数只能是一或三。次数三强制 \(a=w\)，其他项全零；次数一又归结为 \(a\) 在 \(A_T\) 中的唯一表达。表中因而没有遗漏。

于是整个 \(A_N\) 中恰有两个多表达值

\[
D_N=\{2w,3w\},
\qquad
v_*=2w=2\cdot w=(N-1)(2B)+N(2C).
\tag{35}
\]

\(3w=2w+w\) 有多表达前驱 \(2w\)，所以唯一首次多表达值是 \(v_*\)。该族也确实含三支撑唯一表达点：例如 \(w+2(B+C)\) 对应 \((1,1,1)\)，当 \(N\ge2\) 时 \((1,1)\ne(N-1,N)\)，故属于表中的唯一表达行。

### 全部真前驱与精确需求

\(v_*\) 的全部实际真前驱为

\[
\{u\in S_N:u<_S v_*\}
=\{2(iB+jC):0\le i<N,\ 0\le j\le N,\ (i,j)\ne(N-1,N)\}
\ \sqcup\ \{w\}.
\tag{36}
\]

这些值自动属于 \(A_N\)。每个列出的偶值都是真前驱，因为其与 \(2w\) 的差为

\[
2\bigl((N-1-i)B+(N-j)C\bigr)\in S_N\setminus\{0\}.
\]

若奇值 \(w+2a\) 是前驱，则奇差 \(w-2a\in S_N\) 按式 (32) 必须写为 \(w+2t\)、\(t\in T\)。这迫使 \(a=t=0\)，故唯一奇前驱为 \(w\)。表中的全部这些真前驱均唯一表达，再次直接验证首次性。

对偶真前驱 \(u=2(iB+jC)\)，其需求就是唯一表达的余数进位：

\[
z_{\rm int}(u)
=\zeta(i,j,0)
=\left\lfloor\frac{iB+jC}{M}\right\rfloor
-\left\lfloor\frac{iB}{M}\right\rfloor
-\left\lfloor\frac{jC}{M}\right\rfloor.
\tag{37}
\]

当 \(0\le j<N\) 时，

\[
[iB]_M=i(N+1),\qquad [jC]_M=j(N+2),
\]

两者均小于 \(M\)。其和为 \((i+j)(N+1)+j\)。若 \(i+j\le N-1\)，此和至多 \((N-1)(N+2)=M-2\)；若 \(i+j\ge N\)，此和至少 \(N(N+1)=M\)。因此

\[
z_{\rm int}\bigl(2(iB+jC)\bigr)
=\begin{cases}
1,&0\le j<N\ \text{且}\ i+j\ge N,\\
0,&0\le j<N\ \text{且}\ i+j<N.
\end{cases}
\tag{38}
\]

当 \(j=N\) 时，\(NC=(N+1)M+N\)，所以 \([NC]_M=N\)，且

\[
[iB]_M+[NC]_M=i(N+1)+N\le M-1.
\]

故该行的全部真前驱需求为零。唯一奇前驱 \(w\) 为纯幂一次项，也有需求零。原点同样贡献零。这穷尽了式 (36) 中每个真前驱的需求，而不只是它们的支撑估计。

式 (38) 的正需求必须满足 \(1\le j\le N-1\)，固定 \(j\) 后 \(N-j\le i\le N-1\)，恰有 \(j\) 项。于是

\[
\boxed{
\sum_{u<_S v_*}\bigl(z_{\rm int}(u)\bigr)_+
=\sum_{j=1}^{N-1}j
=\frac{N(N-1)}2.
}
\tag{39}
\]

在首次目标 \(v_*=2w\)，表中的两份表达支撑不交，且

\[
\nu(v_*)=(N-1,N,2),
\quad
\left\lfloor\frac{v_*}{2M}\right\rfloor=2N,
\quad
\left(
\left\lfloor\frac{(N-1)B}{M}\right\rfloor,
\left\lfloor\frac{NC}{M}\right\rfloor,
\left\lfloor\frac{2w}{2M}\right\rfloor
\right)=(N-1,N+1,2N).
\]

因此

\[
\boxed{z_{\rm int}(v_*)=-2N.}
\tag{40}
\]

式 (39)、(40) 给出精确差和比例

\[
\sum_{u<_S v_*}\bigl(z_{\rm int}(u)\bigr)_+
-\bigl(-z_{\rm int}(v_*)\bigr)
=\frac{N(N-5)}2,
\qquad
\frac{\sum_{u<_S v_*}(z_{\rm int}(u))_+}{-z_{\rm int}(v_*)}
=\frac{N-1}{4}.
\tag{41}
\]

所以在全部合法参数 \(N\ge2\) 中，\(N=2,3,4\) 的首次目标负需求大于这些前驱的总正需求，\(N=5\) 两者相等，\(N\ge6\) 则严格不足，而且不足量和比例都无界。被否定的具体局部规则是

\[
\sum_{u<_S v_*}\bigl(z_{\rm int}(u)\bigr)_+
\le -z_{\rm int}(v_*).
\tag{42}
\]

这条规则试图只用单个首次目标的负需求支付其全部唯一表达真前驱，未计完整实际轴容量。

### 此族中的截断净项

全表达表还给出 \(\nu(3w)=(N-1,N,3)\)。第三坐标的整数商与 \(\lfloor3w/(2M)\rfloor\) 相消，其余两坐标商之和为 \(2N\)，故 \(z_{\rm int}(3w)=-2N\)。另一方面，式 (34) 的 \(\mathcal M=3w\) 给出

\[
\lambda(2w)=\left\lfloor\frac{w}{2M}\right\rfloor=N,
\qquad \lambda(3w)=0,
\qquad
\left\lfloor\frac{2w}{2M}\right\rfloor=2N,
\qquad
\left\lfloor\frac{3w}{2M}\right\rfloor=3N+1.
\]

所有等式在 \(N=2\) 时也成立，因为 \(M\ge6\)。所以

\[
n_D=N,\qquad G_D=5N+1,\qquad Z_D=-4N,
\qquad dn_D-G_D=-2N-1
\quad(d=3).
\tag{43}
\]

代入式 (28)，本族准确满足

\[
W=K_U-Z_U+X_U-2N-1.
\tag{44}
\]

这并不判断式 (44) 右边的总符号。它只说明：即便两个多表达点都有负需求，将它们与唯一表达截断域合并时，容量和反射的变化仍然不可省略。不能仅把 \(-Z_D=4N\) 加到 \(K_U-Z_U+X_U\) 上去。

## 结论的范围

一般结构结论包括唯一表达域下闭、实际链中的唯一表达前缀、首次表达的支撑分离、关系振幅的单调传播，以及式 (23)、(27)、(28) 的完整截断账本。真实无限族否定的是式 (42) 的单目标支付规则。

目前仍缺少处理唯一表达混合区域、继承关系边界与完整实际链容量的联合估计。本文没有证明或否定一般 \(C_{\rm int}+X_{\rm int}\ge Z_{\rm int}\)，也没有把该族宣称为完整容量判据的失败实例或 Wilf 反例。一般 Wilf 猜想仍未解决。
