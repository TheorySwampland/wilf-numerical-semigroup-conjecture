# 实际父图的团数与 Apéry 分解次数

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，先独立研究实际父边与分解次数，再与共同几何预算连接。本文证明：任意混合 Apéry 表达的总次数 \(D\ge3\) 强制实际左父图具有至少 \(\lfloor D/2\rfloor+1\) 个顶点的团；纯表达则有相应的左右次数界。这里不要求表达属于某个 canonical 截面，左右混合界均有真实无限族达到。

对 \(K_4\)-free 实际左父图，得到全部允许的高次表达类型；再结合 [三次影子图预算](clique-cubic-budget.md) 与 [混合高次层预算](mixed-layer-shadow.md)，证明全部 \(e\ge13\) 的 Wilf 不等式。\(e\le3\) 使用既有独立定理，本文未证明 \(4\le e\le12\) 的一般 \(K_4\)-free 情形。这些阈值是当前证明的适用范围，未声称最优。

全部新增结构推导、实例与独立复核均为纸面工作，没有数学程序运行、联网检索或 Git 操作。一般 Wilf 猜想仍未解决，本文不主张文献新颖性。

## 全部实际左父图

沿用

\[
L=S\cap[0,c),\qquad n=|L|,\qquad
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,
\]

\[
A=\operatorname{Ap}(S,m)\cap[1,c),\qquad
\lambda_x=\left\lceil\frac{c-x}{m}\right\rceil,\qquad
N=\sum_{x\in A}\lambda_x=n-q,\qquad W=en-c.
\tag{1}
\]

图 \(G\) 以全部实际值 \(A\) 为顶点；当 \(u+v\in A\) 时加入无序父边 \(\{u,v\}\)，允许环和 composite 端点，每个实际对只计一次。记 \(\omega(G)\) 为删去环后的团数，\(\nu_0(G)\) 为删去环后的普通匹配数。空顶点集的团数为零；有顶点的无边图的团数为一。分数匹配数 \(\nu_f(G)\) 仍让环在顶点度中计两次。

若 \(x\in\operatorname{Ap}(S,m)\)，则 \(x<c+m\)。若 \(x=y+z\)，其中 \(y,z\in S\setminus\{0\}\)，则 \(y-m\notin S\)，否则 \(x-m\in S\)；又有 \(y\le x-m<c\)。因此每个正真子和都是 \(A\) 中的实际值。这个性质不需要 canonical 选择，也不要求 \(x\) 本身在左侧。

任何 primitive Apéry 表达都不使用 \(m\)，其余根均大于 \(m\)。不同 primitive 之间没有非平凡倍数关系；有至少两个正项的和也不可能等于任何 primitive。这两点将保证下面的实际顶点去重。

## 一般实际团数下界

设一个 Apéry 实际值具有 primitive 表达

\[
x=\sum_{i=1}^{s}\alpha_i a_i,\qquad
\alpha_i\ge1,\qquad D=\sum_i\alpha_i,
\]

其中 \(a_1,\ldots,a_s\) 是互异的非 multiplicity primitive。

**混合次数定理。** 若 \(s\ge2,D\ge3\)，则

\[
\boxed{\omega(G)\ge\left\lfloor\frac D2\right\rfloor+1.}
\tag{2}
\]

**证明。** 令

\[
h_i=\left\lfloor\frac{\alpha_i}{2}\right\rfloor,\qquad
\ell=\sum_i h_i,\qquad
o=\#\{i:\alpha_i\text{ 为奇数}\}.
\]

于是 \(D=2\ell+o\)。若 \(\ell=0\)，全部指数均为一。每两个不同 primitive 的和都是 \(x\) 的正真子和，所以这 \(D\) 个实际根已组成一个团。

设 \(\ell\ge1\)。从零到 \(h=(h_i)\) 取一条每次增加一个单位的单调路径，保留其 \(\ell\) 个非零前缀。它们的实际权重严格递增，故互异。再加入除路径首项外的其他 \(s-1\) 个 primitive 根。路径中除首项外的点都是 composite，不能与这些 primitive 撞值。

两个不同路径前缀之和逐坐标不超过 \(2h\le\alpha\)。即使 \(o=0\)，它们的总次数也至多 \(2\ell-1<D\)，所以仍是正真子和。路径前缀加任何额外 primitive 也逐坐标不超过 \(\alpha\)：若 \(h_i\ge1\)，则 \(h_i+1\le2h_i\le\alpha_i\)；若 \(h_i=0\)，则 \(\alpha_i=1\)。其总次数至多 \(\ell+1<D\)，其中唯一可能失败的 \(\ell=1,o=0\) 正是已排除的 \(D=2\)。两个不同 primitive 的和同样是正真子和。

因此得到实际团

\[
\omega(G)\ge\ell+s-1.
\tag{3}
\]

当 \(s\ge3\) 时，\(s-1\ge\lfloor o/2\rfloor+1\)，式 (3) 已给出式 (2)。当 \(s=2,o\le1\) 时也直接成立。

只剩 \(s=o=2\)，即两个指数都为奇数。此时 \(\ell\ge1\)，选择一个满足 \(h_i\ge1\) 的坐标，再加入向量 \(h+e_i\) 对应的实际值。它比整条半路径的最大值还大，又是 composite，故不与任何旧顶点相同。它与半路径的和至多为

\[
2h+e_i=\alpha-e_j\qquad(j\ne i),
\]

所以是正真子和。它与额外 primitive 的和也逐坐标合法；若额外根就是 \(a_i\)，这里使用 \(h_i+2\le2h_i+1\)。总次数 \(\ell+2<2\ell+2=D\)，故仍为真子和。于是团数至少为 \(\ell+2=D/2+1\)，完成证明。

式 (2) 没有把不同分解向量一般性地当作不同实际值；实际去重仅使用单调增值及 primitive 不可分解性。\(D=2\) 必须保留为例外：右值 \(a+b\) 的两个父顶点未必由左边连接。

**纯次数界。** 若 \(Da\) 是 Apéry 值，则 \(\omega(G)\ge\lfloor D/2\rfloor\)。若 \(Da\in A\)，则进一步有

\[
\omega(G)\ge\left\lfloor\frac{D+1}{2}\right\rfloor.
\tag{4}
\]

第一式取顶点 \(a,2a,\ldots,\lfloor D/2\rfloor a\)，不同顶点的和值至多为 \((2\lfloor D/2\rfloor-1)a<Da\)。第二式允许边和等于左值 \(Da\)，故可再使用相应的最后一点。

因此对任意整数 \(r\ge1\)，若 \(\omega(G)\le r\)，则

\[
\boxed{
\begin{array}{ll}
\text{混合表达：}&D\le\max(2,2r-1),\\
\text{任意纯表达：}&D\le2r+1,\\
\text{左纯表达：}&D\le2r.
\end{array}}
\tag{5}
\]

这些界适用于每份实际表达，不只适用于某份保留截面。

## \(K_4\)-free 的六个禁止模式

对 \(\omega(G)\le3\)，式 (5) 已给出混合次数至多五、纯次数至多七。下表进一步精确排除部分五次及四次支持；各行四个顶点都实际互异，每条边和都是母表达的正真子和。

| Apéry 表达 | 被强迫的四个实际团顶点 |
| --- | --- |
| \(8a\) | \(a,2a,3a,4a\) |
| \(5a+b\) | \(a,2a,3a,b\) |
| \(3a+2b\) | \(a,b,2a,a+b\) |
| \(3a+b+d\) | \(a,b,d,2a\) |
| \(2a+2b+d\) | \(a,b,d,a+b\) |
| \(a+b+d+f\) | 四个互异 primitive \(a,b,d,f\) |

含三、四个字母的行均假定对应根互异。顶点 \(2a\)、\(3a\) 与其他根不相等，因为后者是 primitive；\(2a\ne a+b\) 则来自 \(a\ne b\)。

任意至少四根的表达都含最后一行。支撑为三时，出现指数至少三便含 \(3a+b+d\)，至少两个指数为二便含 \(2a+2b+d\)。支撑为二时，两个指数分别至少三和二便含 \(3a+2b\)，一个指数至少五且另一个非零便含 \(5a+b\)。因此所有次数至少四的允许形式恰被以下清单包含：

\[
\begin{array}{ll}
\text{纯表达：}&ja,\qquad4\le j\le7,\\
\text{混合四次：}&3a+b,\quad2a+2b,\quad2a+b+d,\\
\text{混合五次：}&4a+b.
\end{array}
\tag{6}
\]

式 (6) 是必要类型清单，未断言所有这些类型可以在任意给定半群中任意组合。左纯表达还需 \(j\le6\)；左混合五次则确实能够出现。

## 左右混合界的全团数锐族

取任意整数 \(r\ge2,t\ge1\)，令

\[
k=2r-1,\qquad m=2k,\qquad
a=m+2,\qquad b=mt+1,\qquad
S_{r,t}=\langle m,a,b\rangle.
\tag{7}
\]

三个数都是 primitive：\(m<a<2m\)，而 \(b\) 为奇数，不能由两个偶生成元产生。它们的最大公因数为一。关系

\[
ka=(k+1)m,\qquad 2b=(2t-1)m+a
\]

允许先将 \(b\) 指数约化到零或一，再将 \(a\) 指数约化到 \(0,\ldots,k-1\)，每次都提取正倍数的 \(m\)。因此每个半群元素都属于下列集合加 \(m\mathbb N\)：

\[
B_{\rm val}=\{ia+jb:0\le i\le k-1,\ 0\le j\le1\}.
\tag{8}
\]

其模 \(m\) 标签为 \(2i+j\)，恰覆盖所有 \(m=2k\) 个剩余类。因此式 (8) 正是完整 Apéry 集，没有隐藏的更低分解。其最大值及 conductor 为

\[
M=(k-1)a+b=m(k+t)-1,\qquad
c=M-m+1=m(k+t-1).
\tag{9}
\]

全部非零左 Apéry 值为

\[
P_i=ia\quad(1\le i\le k-1),\qquad
B_j=b+ja\quad(0\le j\le k-2).
\tag{10}
\]

纯层父边满足 \(i+i'\le k-1\)，包括 \(i=i'\) 的平方环；跨层边满足 \(i+j\le k-2\)。含 \(b\) 的层为独立集，因为两个该层值相加会由 \(2b\) 的关系提取至少一个 \(m\)。这描述了全部实际父边。

纯层的团数至多为 \(r-1\)：\(r\) 个不同正整数索引中最大的两个至少为 \(r,r-1\)，其和超过 \(k-1=2r-2\)。加上独立层中的至多一个顶点，整个团数至多为 \(r\)。顶点 \(a,2a,\ldots,(r-1)a,b\) 达到这个界，故 \(\omega(G)=r\)。配对

\[
P_i\longleftrightarrow B_{k-2-i},
\qquad1\le i\le k-2,
\]

给出 \(k-2\) 条不交边；\(P_{k-1}\)、\(B_{k-2}\) 是孤立点，所以 \(\nu_0(G)=k-2=2r-3\)。右点 \(M=(2r-2)a+b\) 的混合总次数恰为 \(2r-1\)，证明一般混合右界锐。

同一界在左侧也锐。令

\[
T_{r,t}=2S_{r,t}\cup[C,\infty),
\qquad C=2M+2=2m(k+t).
\tag{11}
\]

新 multiplicity 为 \(2m\)。所有小于 \(C\) 的元素为偶数，而 \(C-1\) 为缺口，所以 conductor 正是 \(C\)。完整 Apéry 集为

\[
\operatorname{Ap}(T_{r,t},2m)
=2B_{\rm val}\ \dot\cup\
\{C+1,C+3,\ldots,C+2m-1\}.
\tag{12}
\]

偶数部分沿用原半群的最小代表，全部小于 \(C\)；奇数部分是各奇剩余类在截断后第一次出现的位置。由于 \(C/2=c+m\)，截断没有新增偶数。每个所列奇数不能减去任何正偶元素，而后续同类奇数可以减去 \(2m\)，故这些恰为新增的 \(m\) 个 primitive。原来的三个偶 primitive 仍保留，所以 \(e(T_{r,t})=m+3=4r+1\)。

全部非零左 Apéry 集就是 \(2B_{\rm val}\setminus\{0\}\)。缩放不改变父图的组合关系：纯边仍满足 \(i+i'\le k-1\)，跨边现在满足 \(i+j\le k-1\)，含 \(b\) 的层仍独立。因此团数仍为 \(r\)。配对 \(P_i\leftrightarrow B_{k-1-i}\)、\(1\le i\le k-1\)，在所有实际值乘二后给出 \(k-1\) 条不交边；最大混合点孤立，故 \(\nu_0=k-1=2r-2\)。左值 \(2M=(2r-2)(2a)+2b=C-2\) 达到同一混合次数 \(2r-1\)。

取 \(r=3,t=1\)，得到右例 \(\langle10,11,12\rangle\)、\(c=50\)、右点 \(59=4\cdot12+11\)，以及左例 \(\langle20,22,24\rangle\cup[120,\infty)\)、左点 \(118=4\cdot24+22\)。后一个例子的 embedding dimension 为十三，不是四生成元例。这些族只证明结构边界锐，未声称它们落在此前 Wilf 充分条件的未覆盖区域。

## 纯界与三方向四次实例

纯界由 \(S_r=\langle2r+2,2r+3\rangle\)、\(r\ge1\) 达到。记 \(a=2r+3\)，其完整 Apéry 集是 \(\{ja:0\le j\le2r+1\}\)，全部左顶点为 \(a,\ldots,2ra\)，右顶点为 \((2r+1)a\)。父边按 \(i+j\le2r\) 判定，团数恰为 \(r\)，普通匹配数为 \(r-1\)：配对 \(i\leftrightarrow2r-i\)、\(1\le i\le r-1\) 达到上界，而最大顶点 \(2r\) 孤立。因此左纯 \(2r\) 与右纯 \(2r+1\) 同时达到式 (5)。

三方向四次也不能从式 (6) 中删除。对任意整数 \(u\ge0\)，令

\[
U_u=\langle12,16,14,21+6u\rangle,\qquad
a=16,\quad b=14,\quad d=21+6u.
\tag{13}
\]

四个生成元都是 primitive，且

\[
3a=4m,\qquad2b=m+a,\qquad
2d=(u+1)m+a+b,\qquad m=12.
\]

这些关系均提取正倍数的 \(m\)，得到完整 Apéry 盒

\[
\operatorname{Ap}(U_u,12)
=\{ia+jb+\ell d:0\le i\le2,\ 0\le j,\ell\le1\}.
\tag{14}
\]

模十二时，\(ia+jb\) 覆盖全部偶剩余类；加上奇数 \(d\) 后覆盖全部奇剩余类。因此十二个值互异且为完整最小代表。最大值与 conductor 是

\[
2a+b+d=67+6u,\qquad c=56+6u.
\tag{15}
\]

最大值是唯一右 Apéry 点，因为删去任一根至少减少十四，足以落在 \(c\) 以下。两个左点之和为左父边，当且仅当指数和仍在盒内且不是这个右顶点。

若有四点团，\(b\) 坐标和 \(d\) 坐标各至多出现在其中一个顶点上。因此至少两个团顶点是纯 \(a\) 点；它们只能是 \(a,2a\)，但 \(3a=4m\) 不是 Apéry 值，矛盾。所以实际图 \(K_4\)-free。三个 primitive \(a,b,d\) 组成三角形，且 \(\{a,a+b\},\{b,a+d\},\{d,2a\}\) 是三条实际不交父边。该族保持原始 embedding dimension 为四，并保留右混合四次 \(2a+b+d\) 的全部三个方向。

## Canonical 半盒的补充团证书

另取一份共同 canonical Apéry 截面 \(B\subseteq\mathbb N^{e-1}\)，以及一个保留向量 \(\alpha\in B\)。向下闭性和实际值单射保证：\([0,\alpha]\) 中不同向量确实对应不同实际值。此处的单射是本节必需前提，不能把以下乘积界套用到任意未选分解。

令

\[
h_i=\left\lfloor\frac{\alpha_i}{2}\right\rfloor,\qquad
P=\prod_i(h_i+1),\qquad
o=\#\{i:\alpha_i\text{ 为奇数}\}.
\]

半盒 \([0,h]\setminus\{0\}\) 中任意两个不同向量之和都不超过 \(\alpha\)。若它们的和等于 \(\alpha\)，必有所有指数为偶数，且两个向量都等于 \(h\)，与互异矛盾。因此这些实际点组成一个团，得到

\[
\boxed{P-1\le\omega(G).}
\tag{16}
\]

若 \(o=2\)，任选一个奇坐标 \(i\)，可以再加入 \(h+e_i\)：它与半盒点之和仍缺另一个奇坐标的一单位，故是真子和。若 \(o\ge3\)，则全部 \(o\) 个点 \(h+e_i\) 都可以加入，任意两个新增点之和仍至少缺第三个奇坐标的一单位。因此

\[
\omega(G)\ge
\begin{cases}
P,&o=2,\\
P-1+o,&o\ge3.
\end{cases}
\tag{17}
\]

这些新增点均在 \([0,\alpha]\) 中且在半盒之外，实际去重由同一个 canonical 截面保证。式 (16)–(17) 可能比仅依赖总次数的式 (2) 强，但两种证书的去重依据和适用量词不同。

## \(K_4\)-free 的大嵌入维数接口

设全部实际左父图 \(G\) 无 \(K_4\)，在全部 \(d=e-1\) 个非 multiplicity primitive 坐标上取共同 canonical 截面 \(B\)，并令

\[
B_0=B\cap\{|z|\le3\},\qquad
F_3=B\cap\{|z|=3\},\qquad
J'(B)=\sum_{z\in B}\max(|z|-2,0).
\]

所有几何量都在原来的 \(d\) 个坐标中计算，包含没有参与高次表达的右 primitive 坐标。既有 [层数下界](carry-bound.md) 和 [共享进位式](correlated-carry.md) 给出

\[
W\ge C(B)-J'(B).
\tag{18}
\]

式 (6) 保证全部高次点都属于 [混合高次层预算](mixed-layer-shadow.md) 的允许类型：纯次 \(4,\ldots,7\)，三种混合四次，以及唯一混合五次 \(4a+b\)。该预算允许所有类型同时出现，只要求向下闭与全部单位点；不需要标签或父图条件。在 \(d\ge12\) 时，它给出

\[
C(B)-J'(B)\ge C(B_0)-|F_3|.
\tag{19}
\]

若有高次点，该增量甚至严格为正；没有高次点时两端相等。

接着只看三次层的二次影子。其混合边对应 primitive 对，而每个二次前驱都是实际左 Apéry 值。因此影子混合图的非孤立部分是 \(G\) 在左 primitive 顶点上的子图，其余原坐标仅提供孤立点，整个影子混合图也无 \(K_4\)。[三次影子图预算](clique-cubic-budget.md) 对任意这样的影子图与任意平方集给出

\[
d\ge7\quad\Longrightarrow\quad C(B_0)-|F_3|\ge0.
\tag{20}
\]

这项预算没有补齐缺失平方；它允许异色 twin 类之间同时复制邻域和平方标记来同化，在全部图及平方集上证明下界。这里仅引用其已经明确证明的 \(d\ge7\) 范围。

当 \(e\ge13\) 时，\(d=e-1\ge12\)，式 (18)–(20) 同时适用，所以

\[
\boxed{e\ge13,\quad G\text{ 的非环部分无 }K_4
\quad\Longrightarrow\quad W\ge0.}
\tag{21}
\]

此证明保留同一个 \(B\)、原环境坐标数与原模数 \(m\)，没有把 \(|B_0|\) 改作模数，也没有把各右值的分解独立重新选择。两个纯形状定理自身均不以式 (21) 为前提，所以这里没有循环证明。\(e\le3\) 另由既有 [二维模端点与 Apéry 定理](modular-proof.md) 支付。本文未闭合 \(4\le e\le12\) 的一般 \(K_4\)-free 图；其中此前已经覆盖的无三角形等子区域仍然有效。

## 团数与一般匹配预算

对任意非空 \(A\)，最大实际左值 \(x_*\) 为孤立点。既有 [分数匹配链权证书](parent-matching-theorem.md) 给出

\[
N\ge q\nu_f(G)+\lambda_{x_*}\ge q\nu_f(G)+1.
\]

一个大小为 \(k\ge2\) 的非环团有分数匹配权 \(k/2\)：给每条团边权 \(1/(k-1)\) 即可。因此

\[
N\ge\frac{qk}{2}+1,\qquad
e\left(1+\frac k2\right)\ge m
\quad\Longrightarrow\quad W>0.
\tag{22}
\]

将式 (2)、(4) 代入，任何潜在 Wilf 反例的每份混合表达 \(D\ge3\) 必须满足

\[
m>\frac e2\left(\left\lfloor\frac D2\right\rfloor+3\right),
\tag{23}
\]

每份纯表达 \(D\ge4\) 则必须满足

\[
m>\frac e2\left(\left\lfloor\frac D2\right\rfloor+2\right).
\tag{24}
\]

这里的次数下限保证用于式 (22) 的团至少有两个顶点。空 \(A\) 时，所有非零 Apéry 元素都是右 primitive，从而 \(e=m,n=q,W=\rho\ge0\)，已经单独支付。

式 (23)–(24) 只是一般反例的额外必要条件，未替代完整剩余容量预算。实际团证书、canonical 半盒证书、三次影子与高次层预算各自保留了明确前提；一般 Wilf 猜想仍未解决。

三份正文的独立重建、逐稿全文审读、原坐标与模式接口核查，以及各审查者的参与范围，见 [联合审查记录](review-clique-parent-structure.md)。
