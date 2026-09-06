# Apéry 子和的反射体积与密度界

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)。本文从实际 Apéry 除子集的反射与模标签单射，直接给出左元素数的下界。结论适用于任意实际 primitive 表达；表达向量发生碰撞时，使用去重后的实际子和值。对 canonical 表达，体积才等于指数盒的乘积。

主要结果是：若存在 Wilf 反例，其每份左混合表达都必须满足 \(D<m/e\)，每份右混合表达都必须满足 \(D-1+1/D<m/e\)。更精确的界保留支撑数、完整子和体积、端点层数、外部 primitive 的链权与模窗口占位。左右无限族达到子和体积下界及反射计数等号；另一个实际例说明，链权为零的右 primitive 仍可通过模标签占位增强下界。

全部推导与独立理论复核为纸面工作，没有运行数学程序、联网检索研究文献或操作 Git。下文给出的是一般反例必须同时避开的定量条件，尚未证明所有真实半群必被这些条件支付，也不声称文献新颖性。

## 实际除子与链权

设 \(S\ne\mathbb N\) 为数值半群，\(m,e,c\) 分别为 multiplicity、嵌入维数与 conductor，记

\[
\mathcal A=\operatorname{Ap}(S,m),\qquad
n=|S\cap[0,c)|,\qquad
q=\left\lceil\frac cm\right\rceil,\qquad
\rho=qm-c.
\]

对 \(u\in\mathcal A\)，定义

\[
\lambda_u=\left\lceil\frac{c-u}{m}\right\rceil.
\]

每个 Apéry 值满足 \(u<c+m\)，因此 \(\lambda_u\ge0\)。按模 \(m\) 的链分拆全部左元素，得到

\[
\boxed{n=\sum_{u\in\mathcal A}\lambda_u,\qquad
\lambda_0=q,\qquad W=en-c.}
\tag{1}
\]

特别地，\(\lambda_u=0\) 恰好对应右 Apéry 值 \(u\ge c\)。

固定正 Apéry 值 \(x\)，令

\[
\mathcal D_x=\{u\in S:x-u\in S\}.
\]

这是一个有限实际值集合，包含 \(0,x\)，并在反射 \(u\mapsto x-u\) 下不变。若 \(u-m\in S\)，则 \(x-m=(u-m)+(x-u)\in S\)，矛盾，所以 \(\mathcal D_x\subseteq\mathcal A\)。当 \(0<u<x\) 时，\(x-u\ge m\)，故 \(u\le x-m<c\)：每个正真除子都在左侧。

不同实际 Apéry 值的模 \(m\) 标签互异。因此以下反射论证既可使用完整 \(\mathcal D_x\)，也可使用任意满足

\[
\{0,x\}\subseteq T\subseteq\mathcal D_x,\qquad x-T=T
\]

的实际子集。记 \(V=|T|\ge2\)。另取任意已知集合

\[
O\subseteq\mathcal A\setminus T.
\]

它将同时提供链权与剩余类占位；两者都来自同一份实际 Apéry 集。

## 带外部占位的反射定理

定义

\[
h=\lambda_x,\qquad
K=\left\lceil\frac{2c-x}{m}\right\rceil,\qquad
\delta=Km-(2c-x),\qquad
\eta=q+h-K.
\]

于是 \(0\le\delta<m\)，由两个实数的向上取整关系有 \(\eta\in\{0,1\}\)。再令

\[
\sigma_u=(u-c)\bmod m\in\{0,\ldots,m-1\},\qquad
E=\sum_{u\in O}\lambda_u,\qquad
z=\#\{u\in O:\sigma_u\le\delta\}.
\]

**定理 1。** 对上述任意 \(x,T,O\)，都有

\[
\boxed{
n\ge E+
\left\lceil
\frac{VK+\max\{0,V+z-\delta-1,2\eta\}}2
\right\rceil .
}
\tag{2}
\]

**证明。** 由 \(c-u=m\lambda_u-\sigma_u\)，反射对满足

\[
2c-x
=m(\lambda_u+\lambda_{x-u})
-(\sigma_u+\sigma_{x-u}).
\]

两个剩余数之和只能是 \(\delta\) 或 \(\delta+m\)。第一种情形中两者都不超过 \(\delta\)，第二种情形中两者都大于 \(\delta\)。所以准确有

\[
\lambda_u+\lambda_{x-u}
=K+\mathbf1_{\{\sigma_u>\delta\}}.
\]

记 \(H_T=\#\{u\in T:\sigma_u>\delta\}\)。对整个反射集合求和，得到

\[
\boxed{
2\sum_{u\in T}\lambda_u=VK+H_T.
}
\tag{3}
\]

标签窗口 \(\{0,\ldots,\delta\}\) 共有 \(\delta+1\) 个位置，集合 \(O\) 已占其中 \(z\) 个。由于 \(T\cup O\) 的模标签互异，\(T\) 在此窗口中至多占 \(\delta+1-z\) 个位置，故

\[
H_T\ge V+z-\delta-1.
\]

端点对 \(\{0,x\}\) 的链权恰为 \(q+h=K+\eta\)。当 \(\eta=1\) 时，两个端点都落在高窗口，因此另有 \(H_T\ge2\eta\)。结合 \(H_T\ge0\)、式 (3)、整数性以及式 (1) 中集合 \(O\) 的独立链权，得到式 (2)。证毕。

这里的占位与链权并未重复计数：占位只限制 \(T\) 内可以使用哪些标签，\(E\) 则计算与 \(T\) 不交的实际链。即使某个 \(u\in O\) 的 \(\lambda_u=0\)，它仍可能增加 \(z\)。

保留端点的准确链权，另可直接得到较简洁的界

\[
\boxed{
\begin{aligned}
n&\ge q+h+
\left\lceil\frac{(V-2)K}{2}\right\rceil+E,\\
n&\ge1+
\left\lceil\frac{V(q+h-1)}2\right\rceil+E.
\end{aligned}}
\tag{4}
\]

第一式把其余点按反射配对；若有固定点 \(u=x/2\)，它的链权至少为 \(\lceil K/2\rceil\)。第二式使用 \(K\ge q+h-1\)。式 (2) 包含第一式的端点增量，并可能因低窗口拥挤进一步增强。

## 任意表达的实际子和体积

设

\[
x=\sum_{i=1}^{s}\alpha_i a_i,\qquad
\alpha_i\ge1,\qquad
D=\sum_{i=1}^{s}\alpha_i,
\]

其中 \(a_1,\ldots,a_s\) 是互异的非 multiplicity primitive。定义实际去重子和集

\[
T_\alpha=
\left\{\sum_i\beta_i a_i:0\le\beta_i\le\alpha_i\right\}.
\]

它包含 \(0,x\)，在反射下不变，因而可以作为定理 1 的 \(T\)。完整 \(\mathcal D_x\) 则是 \(x\) 的全部 primitive 表达所给子和集的并：任意 \(u,x-u\in S\) 的 primitive 表达拼合起来，就得到 \(x\) 的一份表达。

**定理 2。** 任意上述表达都满足

\[
\boxed{
|T_\alpha|\ge
sD-\frac{s(s-1)}2+1.
}
\tag{5}
\]

特别地，纯表达有 \(|T_\alpha|=D+1\)，混合表达有 \(|T_\alpha|\ge2D\)。

**证明。** 对任意有限实际集合 \(U\subseteq\mathbb N\) 和正整数 \(a\)，每个被 \(U\) 占据的模 \(a\) 类都有一个最大元素 \(v\)；\(v+a\) 属于 \(U+a\) 而不属于 \(U\)。这些新增点彼此不同，所以

\[
|U\cup(U+a)|-|U|
\ge\#\{u\bmod a:u\in U\}.
\]

当 \(a\) 是 primitive 时，零与其他互异 primitive 的模 \(a\) 类也互异。某个其他根若与零同余，便是 \(a\) 的非平凡倍数；两个不同根若同余，较大的根就是较小的根加正倍数的 \(a\)。两种情况都违反 primitive 性。

现在从集合 \(\{0\}\) 出发，先依次放入每种根一份。放入第 \(j\) 种根时，已有零及前面的 \(j-1\) 个根，因此至少增加 \(j\) 个实际子和。放完全部根后已有至少

\[
1+1+2+\cdots+s=1+\frac{s(s+1)}2
\]

个值。再逐份放入其余 \(D-s\) 个根；每一步原集合都包含零与其余 \(s-1\) 种根，所以至少增加 \(s\) 个值。这就得到式 (5)。

当 \(s\ge2\)、\(D\ge s\) 时，

\[
sD-\frac{s(s-1)}2+1-2D
=(s-2)D-\frac{s(s-1)}2+1
\ge\frac{(s-1)(s-2)}2\ge0.
\]

纯表达的 \(D+1\) 个不同倍数则直接给出等号。证毕。

这个证明只对实际集合计数，不要求表达属于 canonical 截面。模 \(a_i\) 的类数用于证明增长，实际 Apéry 的模 \(m\) 单射用于反射窗口；两种模数承担不同步骤，并未替换原半群的 multiplicity。

若 \(P\) 为全部 primitive，可以取

\[
O_\alpha=P\setminus\{m,a_1,\ldots,a_s\}.
\]

它与 \(T_\alpha\) 不交，因为一个 primitive 不可能等于含至少两项的子和。必须使用真实的 \(E=\sum_{O_\alpha}\lambda_u\)，不能把它替换成 \(e-1-s\)：外部根可能全在右侧，链权为零。若 \(x\) 是 composite，则所有右 primitive 都在 \(T_\alpha\) 外，它们仍可通过式 (2) 的占位数 \(z\) 提供信息。

## Canonical 乘积与碰撞边界

若 \(\alpha\) 属于同一份向下闭、按实际 Apéry 值单射的 canonical 截面，则其全部子向量都被保留。于是

\[
\boxed{
|T_\alpha|=\prod_{i=1}^{s}(\alpha_i+1).
}
\tag{6}
\]

它通常比式 (5) 更强，但必须保留这一单射前提。

例如取真实半群

\[
S=\langle100,105,106,107\rangle,\qquad
x=424=105+2\cdot106+107.
\]

四个生成元都小于二百，确为 primitive；相邻根保证 gcd 为一。由于

\[
3\cdot107=321<324=x-100<400=4\cdot100,
\]

\(x-100\) 不能由三个以下或四个以上的生成元组成，所以 \(x\) 是 Apéry 值。但子向量给出

\[
105+107=2\cdot106=212.
\]

形式盒有十二个向量，实际子和只有十一个值。因此这份表达不能作为一个下闭单射截面的保留顶点。任意实际表达仍可使用定理 1、2，体积取实际去重数。

## 一般反例的密度限制

令 \(r=m/e\)。若 \(x\) 位于左侧，则 \(h\ge1\)，并且

\[
K=\left\lceil\frac{2c-x}{m}\right\rceil\ge q.
\]

由式 (4)，

\[
n\ge \frac{qV}{2}+h+E.
\]

因此

\[
\boxed{
x<c,\quad eV\ge2m
\quad\Longrightarrow\quad W>0.
}
\tag{7}
\]

任何潜在反例的每个左反射子集都必须满足 \(r>V/2\)。

设 \(x\) 具有总次数 \(D\ge1\) 的 primitive 表达。每个根大于 \(m\)，故

\[
Dm<x<c+m\le(q+1)m,
\]

从而 \(q\ge D\)。若 \(x\) 在右侧，\(h=0\)，式 (4) 给出

\[
n\ge1+\frac{V(q-1)}2.
\]

因为 \(V\ge2\)，上式除以 \(q\) 后的下界随 \(q\) 不减。于是

\[
\frac nq\ge
\frac V2-\frac{V-2}{2D}
=\frac{V(D-1)+2}{2D}.
\]

而 \(en<c=qm-\rho\) 必使 \(r>n/q\)。因此任何反例都必须满足

\[
\boxed{
\begin{array}{ll}
x<c:&\displaystyle r>\frac V2,\\[2mm]
x\ge c:&\displaystyle r>\frac{V(D-1)+2}{2D}.
\end{array}}
\tag{8}
\]

这里的 \(V\) 可以取 \(T_\alpha\) 的实际体积，也可以取包含它的完整 \(\mathcal D_x\) 的体积；后一种选择仍使用这份表达给出的 \(q\ge D\)。

对混合表达 \(s\ge2\)，代入 \(V\ge2D\)，得到

\[
\boxed{
\begin{array}{ll}
\text{左混合表达：}&D< m/e,\\[1mm]
\text{右混合表达：}&D-1+1/D<m/e.
\end{array}}
\tag{9}
\]

所以反例的全部实际混合表达均满足 \(D<m/e+1\)。右二次表达也包含在式 (9) 中；证明使用反射链权，未把右和值当作一条左父边。

对纯表达 \(V=D+1\)，对应条件是

\[
\boxed{
\begin{array}{ll}
\text{左纯表达：}&\displaystyle r>\frac{D+1}{2},\\[2mm]
\text{右纯表达：}&\displaystyle r>\frac{D^2+1}{2D}.
\end{array}}
\tag{10}
\]

式 (5) 则给出同时依赖支撑数 \(s\) 与次数 \(D\) 的更强必要条件。

对一份 canonical 表达，式 (6)、(8) 进一步给出

\[
\boxed{
\begin{array}{ll}
x<c:&\displaystyle\prod_i(\alpha_i+1)<2r,\\[2mm]
x\ge c,\ D\ge2:&
\displaystyle\prod_i(\alpha_i+1)<\frac{2Dr-2}{D-1}.
\end{array}}
\tag{11}
\]

这些限制同时作用于原截面中满足相应次数与位置条件的点，并未对不同右值重新选择彼此不兼容的分解。

当 \(m\mid c\) 时还有一个有用的端点：\(K=q+h\)。右值 \(h=0\) 因而满足 \(n\ge\lceil Vq/2\rceil+E\)，所以此时 \(eV\ge2m\) 已足以推出 \(W\ge0\)。一般情况下可以直接使用式 (2) 的余数与外部占位，保留比式 (8) 更精细的信息。

## 体积与反射计数的左右锐族

任取整数 \(D\ge2,t\ge1\)，令

\[
m=2D,\qquad a=m+2,\qquad b=mt+1,\qquad
S_{D,t}=\langle m,a,b\rangle.
\tag{12}
\]

三个生成元都是 primitive：\(m,a<2m\)，而奇数 \(b\) 不能由两个偶根生成。关系

\[
Da=(D+1)m,\qquad
2b=(2t-1)m+a
\]

允许先约化 \(b\) 指数，再约化 \(a\) 指数，每次提取正倍数的 \(m\)。候选

\[
\boxed{
\mathcal A=
\{ia+jb:0\le i\le D-1,\ 0\le j\le1\}
}
\tag{13}
\]

具有互异标签 \(2i+j\pmod m\)，覆盖全部 \(m\) 个剩余类，所以是完整最小 Apéry 集。

其最大值及 conductor 是

\[
M=(D-1)a+b=m(D+t)-1,\qquad c=m(D+t-1).
\]

表达 \(M=(D-1)a+b\) 的总次数为 \(D\)，整个实际子和集就是式 (13)，所以

\[
\boxed{
V=2D,\qquad
q=D+t-1,\qquad h=0,\qquad K=q,\qquad
n=D(D+t-1)=c/2.
}
\tag{14}
\]

这里 \(\delta=m-1\)，式 (3) 的高窗口为空，反射计数精确取等。因而混合体积下界 \(V\ge2D\) 对每个 \(D\ge2\) 都锐。

同一体积等号可以位于左侧。定义

\[
T_{D,t}=2S_{D,t}\cup[C,\infty),\qquad
C=2M+2=2m(D+t).
\tag{15}
\]

新 multiplicity 为 \(\mu=2m\)。小于 \(C\) 的元素全为偶数，\(C-1\) 是缺口，所以 conductor 恰为 \(C\)。因 \(C/2=c+m\)，截断没有新增偶数，完整 Apéry 集为

\[
2\mathcal A\ \dot\cup\
\{C+1,C+3,\ldots,C+2m-1\}.
\]

所列奇数不能拆成一个已存在奇数与一个正偶数，后续同类奇数可减去 \(\mu\)，因此恰新增 \(m\) 个 primitive；原三个偶 primitive 保留。

取左值 \(x=2M=C-2\)，其实际子和体积仍为 \(V=2D\)。准确有

\[
\boxed{
e(T_{D,t})=2D+3,\qquad
q=D+t,\qquad h=1,\qquad K=q+1,\qquad
n=D(D+t+1).
}
\tag{16}
\]

此时 \(\delta=\mu-2\)，偶子和的标签全在低窗口，所有外部奇 Apéry 链权为零，反射计数再次精确取等。这些例族显示体积与计数界的锐性，不声称它们在此前 Wilf 充分条件之外。

例如 \(D=5,t=1\) 的原族为 \(\langle10,11,12\rangle\)。对 \(x=59\)，\(V=10,q=K=5\)，反射直接给出准确的 \(n=25\)。同例的实际父图团数为三，见 [实际团数锐族](clique-parent-structure.md)；仅把该团数代入既有 [分数匹配链权证书](parent-matching-theorem.md)，只能得到 \(n\ge14\)。这里的增强来自完整实际子和的反射配对。

## 零链权的右根仍能占位

取

\[
S=\langle6,7,16,17\rangle.
\]

数值 \(15\) 是缺口，\(16,\ldots,21\) 均在 \(S\)，所以 \(c=16\)。六个互异剩余类的最小代表为

\[
\mathcal A=\{0,7,14,21,16,17\}.
\]

其最小性也可直接核对：每个非零代表减六后均为缺口。四个所列生成元均不可分解，故 \(m=6,e=4\)。

取 \(x=21=3\cdot7\)，以及

\[
T=\{0,7,14,21\},\qquad O=\{16,17\}.
\]

这里 \(q=3,h=0,K=2,\delta=1,\eta=1,V=4\)。各点的链权与标签如下。

| \(u\) | \(0\) | \(7\) | \(14\) | \(21\) | \(16\) | \(17\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \(\lambda_u\) | 3 | 2 | 1 | 0 | 0 | 0 |
| \(\sigma_u=(u-16)\bmod6\) | 2 | 3 | 4 | 5 | 0 | 1 |

两个右 primitive 都有零链权，但恰占据整个低窗口，所以 \(E=0,z=2\)。只用端点或不保留外部占位时，下界是五；式 (2) 则给出

\[
\boxed{
n\ge\left\lceil\frac{4\cdot2+4}{2}\right\rceil=6.
}
\tag{17}
\]

实际左集 \(\{0,6,7,12,13,14\}\) 正好有六个元素。这是实际标签占位的严格改进，没有把右 primitive 的坐标数误算成正链权。

## 单盒差集的准确边界

若有限实际集合 \(E_0,F_0\subseteq S\) 满足 \(E_0+F_0\subseteq\mathcal A\)，则差集 \(E_0-F_0\) 的模 \(m\) 标签也是单射的。事实上，两个差同余给出

\[
e_1+f_2\equiv e_2+f_1\pmod m.
\]

两个交叉和都是实际 Apéry 值，因而必须实际相等，原来的差也相等。因此

\[
\boxed{|E_0-F_0|\le m.}
\tag{18}
\]

不过，对同一个指数盒作逐坐标分拆 \(\alpha=\beta+\gamma\)，并取 \(E_0=T_\beta,F_0=T_\gamma\)，准确有

\[
E_0+F_0=T_\alpha,\qquad
E_0-F_0=T_\alpha-\sum_i\gamma_i a_i.
\]

后一等式只是在每个坐标把区间 \([-\gamma_i,\beta_i]\) 平移为 \([0,\alpha_i]\)。因此这种单盒差集的基数仍是 \(V\)，即使存在实际表达碰撞也一样；它不会自动给出大于原子和体积的新限制。

多个表达可以通过完整实际除子集 \(\mathcal D_x\) 合并，非盒形的交叉和条件也仍可使用式 (18)。若要从差集继续得到额外排除，必须证明相应的交叉和确实属于同一份实际 Apéry 集，不能把尚无合法标签的抽象形状作为真实反例。

## 范围与剩余问题

本稿的反射下界直接使用式 (1) 的实际左链计数。一般表达先按实际值去重；canonical 表达再使用指数乘积；外部根保留真实链权与真实模窗口。所有公式都使用原 multiplicity，没有对截断或子盒另设模数。

独立理论审查先自行推导反射与残数窗口公式，再核对实际体积增长引理、左右密度条件、外部占位及全部锐族参数。协作提出的改进与独立重建的部分分别保留其参与事实。作者已完整回读成稿，独立全文审查另见 [独立审稿](review-apery-subbox-bound.md)。

\(x=0\) 时只计 \(\lambda_0=q\)，不使用重复端点；\(S=\mathbb N\) 直接有 \(W=0\)。本稿未把局部条件的充分性提升为一般 Wilf 证明。仍需解释：当全部子和反射下界和指数限制同时不足时，真实半群的其他链权、不同除子集的关系或缺失标签如何共同补足余量。总高次需求也不能仅由逐个子盒的成功重复相加，重叠链必须继续按实际值处理。
