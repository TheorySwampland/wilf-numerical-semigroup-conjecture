# 三次星形的全叶数预算

已完整阅读 [探索入口](../ENTRY.md)。本文将 [低左密度结构](low-density-structure.md) 中“存在纯三次左值”的结构分支单独闭合：只假设全部实际左父对图的分数匹配数小于二，不使用 \(N\le2q\)、叶数上界或生成元密度条件。全部推导与本批子审均为纸面工作，没有运行数学程序、联网检索研究文献或操作 Git，不声称文献新颖性。

## 命题与记号

设 \(S\) 为数值半群，\(m,c,e\) 分别为 multiplicity、conductor 与 embedding dimension，记

\[
q=\left\lceil\frac cm\right\rceil,
\qquad \rho=qm-c,
\qquad L=S\cap[0,c),
\qquad W=e|L|-c.
\]

令

\[
A=(\operatorname{Ap}(S,m)\cap L)\setminus\{0\},
\qquad
\lambda_u=\left\lceil\frac{c-u}{m}\right\rceil\quad(u\in A).
\]

以 \(A\) 为顶点，凡实际无序对 \(\{u,v\}\) 满足 \(u+v\in A\)，就加入一条父边。允许环，允许 composite 端点，每个实际对只计一次。记该图为 \(G\)。分数匹配要求每个顶点的加权度至多一，环的权计两次，最大总边权记为 \(\nu_f(G)\)。

**定理。** 若

\[
\nu_f(G)<2
\quad\text{且存在 primitive }a\in A\text{ 满足 }3a\in A,
\]

则 \(W\ge0\)。该结论不限制 \(N=\sum_{u\in A}\lambda_u\)、conductor 或混合叶数。

这里 \(a\ne m\)，并且 \(a>m\)、\(c>3a>3m\)，所以本分支自动有 \(q\ge4\)。\(S=\mathbb N\) 与普通半群不满足本分支前提。\(e\le3\) 使用已有 [低嵌入维数证明](modular-proof.md#嵌入维数至多三的-wilf-推论)；以下设 \(e\ge4\)。

令 \(P_L^*\) 为不等于 \(m\) 的左 primitive 集，\(Z_L\) 为左 Apéry composite 集，并记

\[
p=1+|P_L^*|,
\qquad h=|Z_L|,
\qquad
N_P=\sum_{u\in P_L^*}\lambda_u,
\qquad
N_D=\sum_{z\in Z_L}\lambda_z.
\]

右窗口 \([c,c+m)\) 中的 primitive 数为 \(R\)，所以 \(e=p+R\) 且 \(|L|=q+N_P+N_D\)。后文所有集合与 composite 计数都按实际数值计数。

## 结构限制与右侧候选

Apéry 因子闭性表明，Apéry 值的每个正加法因子仍为 Apéry 值。右 Apéry 值的每个正真因子还必小于 \(c\)：该因子至多为右值减去 \(m\)，严格小于 \(c\)。

两条顶点不交的非环左父边会给出总权二的分数匹配，故不可能出现。由此得到下列针对每一份 primitive 表达的限制。

* 混合三次 \(2u+v\)，其中 \(u\ne v\) 为 primitive，不能在左侧：父边 \(\{u,u+v\}\)、\(\{v,2u\}\) 顶点不交。
* 三个不同 primitive 的和 \(u+v+w\) 不能在左侧：父边 \(\{u,v+w\}\)、\(\{v,u+w\}\) 顶点不交。
* 纯幂 \(5u\) 不能在左侧：父边 \(\{u,4u\}\)、\(\{2u,3u\}\) 顶点不交。

上述端点的互异性只使用 primitive 不等于正 composite、不同 primitive 互异，以及相应整数等式；不使用分解词的单射性。结合因子闭性，每份左 composite 表达只能是二次和或纯三次、纯四次。

因为 \(3a\in A\)，左父边 \(\{a,2a\}\) 已经存在。另一 primitive 根 \(u\ne a\) 若有 \(3u\in A\)，就会给出不交边 \(\{u,2u\}\)，故纯三次根唯一。每条不同 primitive 的左 PP 边也必须与 \(\{a,2a\}\) 相交；其端点都是 primitive，所以只能含 \(a\)。因此全部混合左二次和为

\[
a+b_1,\ldots,a+b_k,
\]

其中 \(b_i\ne a\) 为互异 primitive，称为混合叶。这里 \(k\) 没有上界，且

\[
p\ge k+2,\qquad e\ge\max(4,k+2).
\tag{1}
\]

这些混合和值彼此不同，也不等于任何纯幂 \(ja\)：否则 \(b_i=(j-1)a\)，违反 \(b_i\) 是不同于 \(a\) 的 primitive。

除 \(a\) 外至多一个 primitive \(d\) 能有左平方 \(2d\)。否则在 \(\{a,2a\}\) 上取权一，再在两个外部平方根的环上各取权 \(1/2\)，便得总权二。若 \(4a\in A\)，则这样的 \(d\) 一个也不能存在：父边 \(\{a,3a\}\) 权一、顶点 \(2a\) 的环权 \(1/2\)、外部根 \(d\) 的环权 \(1/2\)，又组成总权二。

于是，没有外部平方时，实际左 composite 集为

\[
\{2a,3a,a+b_1,\ldots,a+b_k\}
\]

或

\[
\{2a,3a,4a,a+b_1,\ldots,a+b_k\}.
\tag{2}
\]

外部平方只能出现在第一种情形。其根 \(d\) 可以是一叶，也可以不是；\(2d\) 可以是新值，也可以与 \(3a\) 或某个 \(a+b_i\) 相同，但不能等于 \(2a\)。

称右 Apéry composite 为“无 PP 右值”，是指它没有任何 primitive 二项表示。对这种值取一份 primitive 表达，长度至少三。其所有真子和都在左侧，因此右侧不能有混合四次或更高表达，也不能含三个不同 primitive：后三个根的两两和都须在左侧，而其中必有一条 PP 边不含 \(a\)。纯幂表达也受到上述左前缀限制。故无外部平方时，无 PP 右值只可能为

\[
\begin{cases}
4a,\ 2a+b_1,\ldots,2a+b_k,&4a\notin A,\\
5a,\ 2a+b_1,\ldots,2a+b_k,&4a\in A.
\end{cases}
\tag{3}
\]

若有外部平方 \(2d\)，只可能另外出现 \(3d\) 与 \(a+2d\)；后者在右侧会强制真因子 \(a+d\) 在左侧，所以要求 \(d\) 本身是一叶。这里只列可能值，绝不假设它们一定为 Apéry 值或一定没有 PP 表示。

不同形式候选可以代表同一个实际右值。以下允许给每个形式分别设出现指标，再保守重复收费；实际无 PP 右值数始终不超过这些指标之和，因此不会少算右侧需求。

## PP 预算与取整关系

为若干互异左 PP 父对保留总链权 \(Q\)。令 \(d_2\) 为有 PP 表示的实际右 Apéry composite 数，\(\varepsilon\) 为其余实际右 Apéry composite 数。全部 PP 无序对池，包括对角对，总链权为 \(pN_P\)。为每个不同右值选择一份 PP 表示后，所选对与保留的左对不交。右对链权至少 \(q-1\)，链权不足 \(q\) 的实际和值只能落在长度 \(\rho\) 的异常尾窗。因此 [PP 异常尾窗预算](low-density-structure.md#二次左值的-primitive-对保留) 给出

\[
qd_2\le pN_P-Q+\rho,
\qquad
m=e+h+d_2+\varepsilon.
\]

所以

\[
\begin{aligned}
W
&=e(N_P+N_D)-q(h+d_2+\varepsilon)+\rho\\
&\ge R N_P+eN_D+Q-q(h+\varepsilon)\\
&\ge eN_D+Q-q(h+\varepsilon).
\end{aligned}
\tag{4}
\]

这里没有假设被列出的 primitive 子集互素，也没有把任何子链当成另一个数值半群。

对左父对 \(u+v=z<c\) 及右父对分别有

\[
\lambda_u+\lambda_v\ge q+\lambda_z-1,
\qquad
u+v\in[c,c+m)\Longrightarrow\lambda_u+\lambda_v\ge q-1.
\tag{5}
\]

若 \(u=K_um+r_u\) 为非零 Apéry 值，则 \(K_u\ge1\)、\(0<r_u<m\)，并且

\[
q-\lambda_u\le K_u+1.
\tag{6}
\]

同一纯幂链的相邻左点满足

\[
K_u\le\lambda_{ju}-\lambda_{(j+1)u}\le K_u+1.
\tag{7}
\]

特别地，若 \(u+v\in[c,c+m)\)，则 \(c-v>u-m\)，从而 \(\lambda_v\ge K_u\)。这些不等式不使用任何 \(N\) 上界。

## 没有外部平方的任意叶数

记

\[
X=\lambda_a,\quad Y=\lambda_{2a},\quad Z=\lambda_{3a},
\qquad K=\left\lfloor\frac am\right\rfloor\ge1,
\]

并在 \(4a\in A\) 时记 \(T=\lambda_{4a}\)。对一叶 \(b_i\)，写

\[
B_i=\lambda_{b_i},\qquad V_i=\lambda_{a+b_i}.
\]

若形式值 \(2a+b_i\) 确为无 PP 右值，称该叶活跃，并记其指标为 \(\delta_i=1\)；否则 \(\delta_i=0\)。令 \(t\) 为活跃叶数。为 \(2a\) 保留对 \((a,a)\)，为每个混合左值保留 \((a,b_i)\)。式 (4) 中每个叶的整块贡献为

\[
eV_i+X+B_i-q(1+\delta_i).
\]

不活跃叶由左对 \((a,b_i)\) 给出

\[
eV_i+X+B_i-q\ge(e+1)V_i-1\ge e.
\tag{8}
\]

活跃叶同时有右父对 \((a,a+b_i)\)、\((b_i,2a)\)，并且 \(V_i\ge K\)。故

\[
\begin{aligned}
eV_i+X+B_i-2q
&\ge(e-1)V_i-Y-2\\
&\ge(e-1)K-Y-2.
\end{aligned}
\tag{9}
\]

### 没有活跃叶时的纯链块

若 \(t=0\)，式 (8) 允许直接丢掉所有叶。剩下纯链块已由 [纯幂链预算](additive-capacity.md#每条分配链的补偿) 支付；为使这里的使用可逐式检查，写 \(s=2\) 或 \(3\) 为纯链左 composite 数，\(M=\sum_{j=2}^{s+1}\lambda_{ja}\)，并令 \(\delta\) 为纯幂右候选 \((s+2)a\) 的无 PP 出现指标。需要支付的是

\[
eM+2X-q(s+\delta)\ge4M+2X-q(s+\delta).
\]

若 \(\delta=1\)，则

\[
M\ge\frac{Ks(s+1)}2,
\qquad q\le(s+2)(K+1),
\]

所以

\[
4M+2X-q(s+1)
\ge s(s+1)(K-1)\ge0.
\tag{10}
\]

若 \(\delta=0\)，令 \(U=\lambda_{(s+1)a}\ge1\)，则

\[
M\ge sU+\frac{Ks(s-1)}2,
\qquad q\le U+(s+1)(K+1),
\]

从而

\[
4M+2X-qs
\ge(3s+2)U+s(s-1)(K-1)>0.
\tag{11}
\]

两式均使用 \(q-X\le K+1\)，且只涉及原半群的链长。

### 三次左链与至少一个活跃叶

现在设 \(4a\notin A\)、\(t\ge1\)，以 \(\delta_0\in\{0,1\}\) 表示 \(4a\) 的无 PP 右出现。保守计数给 \(h=k+2\)、\(\varepsilon\le t+\delta_0\)。由式 (8)–(9)，

\[
W\ge
(e-t)Y+eZ+2X-q(2+\delta_0)
 +(e-1)tK-2t.
\tag{12}
\]

若 \(\delta_0=0\)，两倍左对 \((a,2a)\) 给出 \(2(X+Y)\ge2q+2Z-2\)，所以式 (12) 至少为

\[
(e-t-2)Y+(e+2)Z+(e-1)tK-2t-2
\ge e+(e-3)t>0.
\tag{13}
\]

若 \(\delta_0=1\)，右父对 \((a,3a)\) 的两倍加上 \((2a,2a)\) 给出

\[
2(X+Z)+2Y\ge3q-3.
\]

于是式 (12) 至少为

\[
(e-t-2)Y+(e-2)Z+(e-1)tK-2t-3
\ge e-5+(e-3)t\ge0.
\tag{14}
\]

这里 \(e\ge\max(4,t+2)\)，故被丢弃的 \(Y\) 项非负；最后一个边界 \(e=4,t=1\) 允许等号。

### 四次左链与至少一个活跃叶

设 \(4a\in A\)、\(t\ge1\)，此时没有外部平方。令 \(\delta_0\) 为 \(5a\) 的无 PP 右出现指标。现在 \(h=k+3\)，同理得到

\[
W\ge
(e-t)Y+e(Z+T)+2X-q(3+\delta_0)
 +(e-1)tK-2t.
\tag{15}
\]

若 \(\delta_0=0\)，用 \(2Y\ge q+T-1\) 及 \(2X\ge2q-2K-2\)，式 (15) 至少为

\[
\begin{aligned}
&(e-t-2)Y+eZ+(e+1)T
 +\bigl((e-1)t-2\bigr)K-2t-3\\
&\hspace{12mm}\ge2e-4+(e-3)t>0.
\end{aligned}
\tag{16}
\]

若 \(\delta_0=1\)，两倍右父对 \((a,4a)\)、\((2a,3a)\) 给出

\[
2(X+T)+2(Y+Z)\ge4q-4.
\]

式 (15) 至少为

\[
\begin{aligned}
&(e-t-2)Y+(e-2)(Z+T)+(e-1)tK-2t-4\\
&\hspace{12mm}\ge3e-10+(e-4)t\ge2.
\end{aligned}
\tag{17}
\]

式 (16)–(17) 只用各链长至少一、\(K\ge1\) 与 \(e\ge\max(4,t+2)\)。至此无外部平方的全部叶数均已支付。

## 外部平方的碰撞与独立平方块

以下有唯一外部平方根 \(d\ne a\)，故 \(4a\notin A\)。先处理 \(2d\) 与已有左值重合的情形。

若 \(2d=3a\) 且 \(3d\) 在右侧，则

\[
3d=3a+d,
\]

其正真因子 \(2a+d=3d-a\) 必在左侧，违反混合三次禁用。若 \(2d=a+b_j\) 且 \(3d\) 在右侧，则真因子 \(d+b_j\) 必在左侧。这里 \(d\ne b_j\)，否则 \(2d=a+d\) 会强迫 \(d=a\)；因此左 PP 边 \(\{d,b_j\}\) 不含 \(a\)，同样不可能。故两种碰撞都排除右 \(3d\)。

同时，形式值 \(a+2d\) 分别等于 \(4a\) 或 \(2a+b_j\)，已经属于原候选表。因此碰撞时，实际左 composite 集和全部无 PP 右候选仍由前节完整计入。额外的平方父对 \((d,d)\) 可以不保留，直接沿用前节证明。

现设 \(2d\) 是新左值，写

\[
D=\lambda_d,\qquad T=\lambda_{2d},
\qquad J=\left\lfloor\frac dm\right\rfloor\ge1.
\]

若 \(d\) 不是叶，则 \(a+2d\) 不可能在右侧，否则真因子 \(a+d\) 使它成为叶。若 \(d\) 是叶，但 \(a+2d\) 不是无 PP 右值，也没有这项额外需求。在这两种情形中，原有叶均可按前节处理，再为新平方保留对 \((d,d)\)。若 \(\beta\) 表示 \(3d\) 的无 PP 右出现指标，新增加的整块为

\[
eT+2D-q(1+\beta).
\tag{18}
\]

当 \(\beta=0\) 时，左平方父对给出式 (18) 至少为 \((e+1)T-1\ge e\)。当 \(\beta=1\) 时，右 \(3d\) 给 \(T\ge J\)，式 (6) 给 \(q-D\le J+1\)，因此

\[
eT+2D-2q\ge(e-2)J-2\ge0.
\tag{19}
\]

这证明了所有非叶外部平方，以及叶平方新值但没有额外 \(a+2d\) 需求的情形。

## 叶平方新值的加强核

只剩 \(d\) 是一叶、\(2d\) 是新左值，并且 \(a+2d\) 确为无 PP 右值。记

\[
X=\lambda_a,\quad Y=\lambda_{2a},\quad Z=\lambda_{3a},
\quad D=\lambda_d,\quad U=\lambda_{a+d},\quad T=\lambda_{2d},
\]

\[
K=\left\lfloor\frac am\right\rfloor,
\qquad J=\left\lfloor\frac dm\right\rfloor.
\]

核的四个形式右候选为

\[
4a,\qquad 2a+d,\qquad a+2d,\qquad 3d.
\tag{20}
\]

令 \(s\) 为这四个形式分别确为无 PP 右值的指标之和。这里第三个指标固定为一，\(1\le s\le4\)；如有实际值碰撞，\(s\) 保守重复收费。

**核引理。** 令

\[
F=4(Y+Z+U+T)+3X+3D-q(4+s).
\tag{21}
\]

则同时有

\[
\boxed{F\ge0,\qquad F\ge Y-3K+2.}
\tag{22}
\]

**证明。** 因为 \(3a<c\le a+2d\)，必有 \(d>a\)。于是 \(J\ge K\ge1\)，左 \(3a\) 与右 \(a+2d<c+m\) 给出

\[
Y\ge K+1\ge2,\qquad U\ge J,\qquad T\ge K.
\tag{23}
\]

记 \(H=F+q(4+s)=4(Y+Z+U+T)+3X+3D\)，分四类处理。

第一类，\(s\le2\)。右值 \(a+2d\) 的父对 \((a,2d)\)、\((d,a+d)\) 给出

\[
\begin{aligned}
H
&=3\bigl((X+T)+(D+U)\bigr)+4(Y+Z)+U+T\\
&\ge6(q-1)+4(Y+Z)+U+T.
\end{aligned}
\]

因此

\[
F\ge(2-s)q+4Y+4Z+U+T-6\ge4Y.
\tag{24}
\]

式 (22) 随即成立。

第二类，\(s=3\)，并且 \(4a\) 是无 PP 右值。使用右父对 \((a,3a)\)、\((d,a+d)\)、\((2a,2a)\)，有

\[
\begin{aligned}
H
&=3(X+Z)+3(D+U)+2Y
 +(2Y+Z+U+4T)\\
&\ge7(q-1)+(2Y+Z+U+4T).
\end{aligned}
\]

所以

\[
F\ge2Y+Z+U+4T-7\ge3,
\]

\[
F-Y+3K-2\ge Y+Z+U+4T+3K-9\ge2.
\tag{25}
\]

第三类，\(s=3\)，且 \(4a\) 不是无 PP 右值。其余三个形式都在右窗口。令 \(\Delta=d-a\)，则

\[
0<2\Delta=3d-(2a+d)<m,
\qquad
3a<c\le2a+d=3a+\Delta.
\]

从而

\[
Z=1,\quad J\in\{K,K+1\},\quad
K+1\le Y\le K+2,
\quad U,T\ge J,
\quad q\le2K+J+3.
\tag{26}
\]

这里 \(U\ge J\) 来自右 \(a+2d\)，\(T\ge J\) 来自右 \(3d\)；\(Y\le\lceil d/m\rceil=J+1\) 来自 \(c\le2a+d\)。由 \(q-X\le K+1\)、\(q-D\le J+1\)，

\[
\begin{aligned}
F
&\ge4(Y+U+T)-q-3K-3J-2\\
&\ge4(Y+U+T)-5K-4J-5\\
&\ge
\begin{cases}
3K-1,&J=K,\\
3K+3,&J=K+1.
\end{cases}
\end{aligned}
\tag{27}
\]

两种下界均为正。又因 \(Y-3K+2\le4-2K\)，在 \(K=1\) 以及 \(K\ge2\) 时分别直接得到第二个下界。

第四类，\(s=4\)。继续使用第三类的 \(\Delta\)。由 \(4a<c+m\le2a+d+m\)，有

\[
a<m+\Delta<\frac32m,
\qquad d=a+\Delta<2m.
\]

因此

\[
K=J=1,\quad 3m<c\le3a+\Delta<5m,
\quad q\in\{4,5\},\quad Y=2,\quad Z=1.
\tag{28}
\]

若 \(q=4\)，则 \(X\ge3\)、\(D\ge2\)、\(U,T\ge1\)。其中 \(X\ge3\) 来自 \(c-a>2a>2m\)，而 \(D\ge2\) 来自 \(c-d>2a-\Delta>3m/2\)。直接有

\[
F-Y+1
=3Y+4Z+4U+4T+3X+3D-8q+1\ge2.
\tag{29}
\]

若 \(q=5\)，则 \(c>4m\)、\(X,D\ge3\)。此外 \(4a<c+m\)、\(3d<c+m\) 给出

\[
c-a-d>\frac{5c-7m}{12}>m,
\]

所以 \(U\ge2\)。连同 \(T\ge1\)，得到

\[
F-Y+1\ge1.
\tag{30}
\]

因为 \(Y=2\)，两种情形同时给出式 (22)。四类穷尽全部形式出现指标，核引理证毕。

## 任意其他叶的吸收

继续处于上一节的叶平方新值情形。将 \(d\) 单独留在核中，其余叶中有 \(t\) 个活跃叶。式 (1) 给出

\[
e\ge\max(4,t+3).
\tag{31}
\]

保留核的 PP 对 \((a,a),(a,d),(d,d)\)，其总权为 \(3X+3D\)，再保留其他叶的 PP 对。四个核左 composite \(2a,3a,a+d,2d\) 互不相同，其他混合左值也不与它们相同；其中涉及 \(2d\) 的互异性正是本节“新值”的前提。

对其他不活跃叶用式 (8)，对其他活跃叶用式 (9)。由式 (4) 与保守右候选计数，

\[
\begin{aligned}
W\ge{}&F+(e-4)(Y+Z+U+T)\\
&-tY+(e-1)tK-2t.
\end{aligned}
\tag{32}
\]

若 \(t=0\)，由 \(F\ge0\) 立即成立。若 \(e\ge t+4\)，则 \(Y\) 的合并系数 \(e-4-t\) 非负，其余新项也均非负，因为 \((e-1)K-2\ge1\)。

只需处理 \(e=t+3\)、\(t\ge1\)。当 \(t\ge2\) 时，利用 \(Y\le Z+K+1\)，式 (32) 除 \(F\) 外的部分至少为

\[
\begin{aligned}
&-Y+(t-1)(Z+U+T)+t(t+2)K-2t\\
&\ge(t-2)Z+(t-1)(U+T)
 +(t^2+2t-1)K-2t-1\\
&\ge t^2+3t-6>0.
\end{aligned}
\tag{33}
\]

最后，\(t=1,e=4\) 时，式 (32) 恰为

\[
W\ge F-Y+3K-2\ge0,
\tag{34}
\]

这正是核引理保留加强下界的用途。所有叶数均已处理。

## 结论边界与审查

结构分类穷尽了 \(\nu_f(G)<2\) 且存在纯三次左值的全部情形：没有外部平方、外部平方撞值、非叶外部平方，以及叶平方新值都已支付。因此本分支的 \(W\ge0\) 得证，全文没有使用 \(N\le2q\)、\(e\ge m/3\) 或叶数上界。

纯链预算与 \(e\le3\) 的引用是明确的已有依赖；PP 预算、图匹配证书、右真因子闭性、形式候选重复收费和核的两种取整边界均在正文展开。结构分类与加强核已经过独立纸面子审，完整稿的独立复核另见 [审查记录](review-cubic-star-budget.md)。

这只是低分数匹配结构中的三次分支。它不处理没有纯三次左值时的所有二次星或三角形，也不声称证明一般 Wilf 猜想。
