# 短生成元模数与无限截面通量

后续更新：第十三批的 [conductor-flux.md](conductor-flux.md) 已给出 \(H_m>|L|\) 的真实无限族，并由本文桥式否定所选相容截面下的弱短模数预算。[redundant-modulus-window.md](redundant-modulus-window.md) 进一步给出充分大冗余模数的全目标最低值。下文保留第十二批的证明和当时的未决状态；桥式与原固定证书仍成立。

记录日期：2026-09-06。完整阅读 [ENTRY.md](../ENTRY.md)，未联网检索文献，未修改旧批次文件或执行 Git 操作。本记录研究允许模数冗余后的全目标命题，并证明它与原 multiplicity 截面之间的一条精确转换。

主要结论是：给定真实下闭 Apéry 截面 \(B_m\)，可把它延伸为无限截面，再限制到足够大的冗余模数 \(a\)。在同一目标 \(c-1\) 上有

\[
\boxed{U_a(c-1)=V=c-H_m,\qquad U_a(c-1)-g=n-H_m,}
\tag{1}
\]

其中 \(n=c-g\)，\(H_m\) 是原截面的实际模亏损，\(V\) 是无限截面跨过 conductor 切口的加权内部边通量。因此旧 \(H_m>0\) 的实例及无界族严格否定加强式 \(V\ge c\)，但没有自动否定本题要求的 \(U_a\ge g\)。后者在这套构造中恰等价于 \(H_m\le n\)。

## 原命题与有限恒等式

设 \(S=\langle a,\lambda_1,\ldots,\lambda_d\rangle\) 是数值半群，\(0<\lambda_i<a\)，各 \(\lambda_i\) 仍为最小生成元，暂允许 \(a\) 冗余。令 \(B_a\subseteq\mathbb N^d\) 是真实 \(\operatorname{Ap}(S,a)\) 的某一下闭分解截面，记

\[
b_a(y)=\sum_{i:y+e_i\notin B_a}(y_i+1),\qquad
f_r(y)=[r-\lambda\cdot y]_a,
\]

\[
R_a(r)=\sum_{y\in B_a}b_a(y)f_r(y),\qquad
U_a(r)=\sum_{y\in B_a}\sum_{i=1}^d
y_i\mathbf1_{\{f_r(y)\ge a-\lambda_i\}},
\]

\[
Q_a=\frac{(d-1)a(a-1)}2.
\]

所问为全部目标 \(0\le r<a\) 是否都有 \(R_a(r)\ge Q_a\)。沿每条坐标纤维求和，得到

\[
\sum_{y\in B_a}b_a(y)f_r(y)
=d\sum_{y\in B_a}f_r(y)
+\sum_{y\in B_a}\sum_{i:y_i>0}
y_i\bigl(f_r(y)-f_r(y-e_i)\bigr).
\]

短生成元条件 \(0<\lambda_i<a\) 给出

\[
f_r(y)-f_r(y-e_i)
=-\lambda_i+a\mathbf1_{\{f_r(y)\ge a-\lambda_i\}}.
\]

由于 \(f_r\) 遍历完整剩余系，并且真实 Apéry 值满足

\[
\sum_{w\in\operatorname{Ap}(S,a)}w
=ag+\frac{a(a-1)}2,
\]

有精确式

\[
\boxed{R_a(r)-Q_a=a\bigl(U_a(r)-g\bigr).}
\tag{2}
\]

因此原命题恰为 \(U_a(r)\ge g\)。式 (2) 不需要 \(a\) 是最小生成元；这里保留了真实半群、真实 Apéry 集和同一个下闭截面。\(S=\mathbb N\) 时 \(g=0\)，由 \(U_a(r)\ge0\) 即得所问不等式。以下桥接论证均设 \(S\ne\mathbb N\)。

## 从 Apéry 截面到无限截面

写 \(S\) 的全部最小生成元为

\[
m,\mu_1,\ldots,\mu_{e-1},
\qquad \Lambda=\max\{m,\mu_1,\ldots,\mu_{e-1}\},
\]

并记 \(F=c-1\)、\(M=F+m\)。令 \(B_m\subseteq\mathbb N^{e-1}\) 是 \(\operatorname{Ap}(S,m)\) 的真实下闭分解截面，不先要求它来自某个单项式序。

每个 \(v\in S\) 都唯一写成

\[
v=w+jm,\qquad w\in\operatorname{Ap}(S,m),\quad j\ge0.
\]

因此

\[
\boxed{B_\infty=B_m\times\mathbb N}
\tag{3}
\]

是整个 \(S\) 的真实下闭分解截面，坐标权重为 \((\mu_1,\ldots,\mu_{e-1},m)\)。这个无限集合仍然对每个半群数值只选择一个分解。

取任意整数

\[
\boxed{a\ge c+\Lambda.}
\tag{4}
\]

因为 \(S\ne\mathbb N\)，有 \(c\ge m\ge2\)。于是 \(a\in S\)、\(a>\Lambda\)，且 \(a\) 必为冗余元素。将无限截面限制为

\[
B_a=\{z\in B_\infty:\lambda\cdot z\in\operatorname{Ap}(S,a)\}.
\tag{5}
\]

权重显然双射到真实 Apéry 集。若 \(z\in B_a\) 的某个前驱 \(z-e_i\) 权重减去 \(a\) 已属于 \(S\)，加回 \(\lambda_i\) 便使 \(\lambda\cdot z-a\in S\)，与 \(z\) 的 Apéry 性质矛盾。所以式 (5) 仍下闭。

这里新截面的维数是 \(d=e\)，因为 \(a\) 冗余而全部 \(e\) 个真正的最小生成元都成为短轴。它与原 multiplicity 截面的维数 \(e-1\) 不同。

### 单项式序的条件

若原 \(B_m\) 由一个固定单项式序 \(\prec\) 逐 Apéry 值选择最小分解，则在 \(\mathbb N^{e-1}\times\mathbb N\) 上依次比较

\[
\bigl(\mu\cdot x,\ x\text{ 按原序 }\prec,\ j\bigr).
\tag{6}
\]

这是加法相容的全序，也是良序：第一量是非负整数；固定它后，因 \(\mu_i>0\)，非 \(m\) 指数 \(x\) 只有有限多种；末项 \(j\in\mathbb N\) 控制第一量中权重为零的方向。

对固定 \(v\in S\)，第一量最小化恰选出其模 \(m\) 的最小半群数值，即对应 Apéry 值；第二量选择原 \(B_m\) 中的分解，末项随总权重唯一确定。因此式 (6) 对整个 \(S\) 产生的标准截面恰为 \(B_\infty\)，并以同一个固定序实现每个式 (5) 的 \(B_a\)。

相容性不能从任意下闭性推出。[分解次序记录](factorization-order.md) 已有不相容的真实下闭截面。反过来，式 (4) 保证 \(a>M\)，故 \(B_a\) 含有 \(B_m\times\{0\}\)。如果这个 \(B_a\) 可由某个单项式序实现，将该序限制到非 \(m\) 坐标，就必须实现 \(B_m\)：原 Apéry 值的任何分解都不能含正的 \(m\) 坐标。因此在本构造中，\(B_a\) 相容当且仅当 \(B_m\) 相容。

式 (6) 并不保证是某个坐标字典序，也不保证等于预先指定的升序 lex。对任意下闭截面的桥接，与对相容截面的桥接，应分别保留这一量词。

## 跨切口通量

对无限截面定义固有边界重数

\[
b_\infty(z)=\sum_{i:z+e_i\notin B_\infty}(z_i+1).
\]

令

\[
T=\{z\in B_\infty:\lambda\cdot z<c\}.
\]

它是有限下闭集，且 \(|T|=n\)。定义跨过 conductor 切口的内部边通量

\[
V=\sum_{i=1}^{e}
\sum_{\substack{z\in B_\infty,\ z_i>0\\
\lambda\cdot(z-e_i)<c\le\lambda\cdot z}}
z_i.
\tag{7}
\]

端点的权重因子 \(z_i\) 等于前驱坐标加一；这里只数无限截面内实际存在的边。

有限下闭边界恒等式 \(\sum_{z\in T}b_T(z)=e|T|\) 中，每个离开 \(T\) 的方向要么已经离开 \(B_\infty\)，要么是一条跨越切口的内部边。因此

\[
\boxed{V=e n-K_\infty,\qquad
K_\infty=\sum_{z\in T}b_\infty(z).}
\tag{8}
\]

这条恒等式只使用真实边界，不是对通量的额外下界。

在式 (4) 下，目标 \(r=F=c-1\) 满足 \(0\le r<a\)，且 \(r+\lambda_i\le a-1\)。收费指标选出的剩余数恰为

\[
c,c+1,\ldots,c+\lambda_i-1.
\]

这些数全部属于 \(S\) 且小于 \(a\)，所以其模 \(a\) 的 Apéry 代表就是这些数本身。不存在额外的高层代表；每条被计边的前驱又由下闭性保留。于是

\[
\boxed{U_a(c-1)=V.}
\tag{9}
\]

临界值 \(a=c+\Lambda\) 也成立，最后一个可能贡献的值仅为 \(a-1\)。不能把 \(S=\mathbb N\) 直接放入这一步，因为其 \(F=-1\) 不是规范目标；该情形已在式 (2) 后单列。

## 与旧模亏损的精确关系

对 \(x\in B_m\)，写 \(w(x)=\mu\cdot x\)，并定义

\[
b_m(x)=\sum_{i:x+e_i\notin B_m}(x_i+1),\qquad
k_x=\left\lfloor\frac{M-w(x)}m\right\rfloor.
\]

旧点 \(x\) 在切片 \(T\) 中出现的复制数恰为

\[
\#\{j\ge0:w(x)+jm<c\}
=\left\lfloor\frac{F-w(x)}m\right\rfloor+1
=k_x\ge0.
\tag{10}
\]

最后一个方向在 \(B_\infty\) 中没有固有缺边，其余方向的缺边恰沿每个复制保留。因此

\[
\boxed{K_\infty=\sum_{x\in B_m}b_m(x)k_x=:K_m.}
\tag{11}
\]

为明确新旧维数，旧量定义为

\[
Q_m=\frac{(e-2)m(m-1)}2,\qquad
R_m=\sum_{x\in B_m}b_m(x)[M-w(x)]_m,\qquad
H_m=\frac{Q_m-R_m}{m}.
\]

[整数层恒等式](carry-bound.md) 给出 \(K_m-H_m=W\)。它也可在此直接复核：令 \(D_m=\sum_xb_m(x)(M-w(x))\)，使用

\[
\sum_xb_m(x)=(e-1)m,\qquad
\sum_xb_m(x)w(x)=e\sum_{w\in\operatorname{Ap}(S,m)}w,
\]

以及 Apéry 求和式，得到

\[
K_m-H_m=\frac{D_m-Q_m}{m}
=(e-1)c-eg=e n-c.
\tag{12}
\]

本论证只使用这个精确恒等式，没有对旧模数的长生成元调用任何补偿下界。结合式 (8)、(9)、(11)、(12)，得到

\[
U_a(c-1)=e n-K_m=c-H_m.
\]

再代入式 (2)，完整转换为

\[
\boxed{
R_a(c-1)-\frac{(e-1)a(a-1)}2
=a(n-H_m).
}
\tag{13}
\]

因此加强式 \(V\ge c\) 等价于旧 \(H_m\le0\)，而原短模数条件在这个目标上等价于 \(H_m\le n\)。若未来找到真实旧截面满足 \(H_m>n\)，式 (3)–(5) 将直接给出一个短模数反例；当前已知的 \(H_m>0\) 记录并不足够。

## 一个指定冗余模数

沿用 [十四点真实实例](carry-bound.md) 的半群

\[
S=\langle14,22,23,57,61,62,63\rangle,
\qquad (m,e,c,g,n)=(14,7,56,43,13).
\]

原非 \(m\) 坐标依次为 \((22,23,57,61,62,63)\)。其升序 lex Apéry 截面是前两个坐标总次数至多三的十点单纯形，加上其余四个单位向量。旧记录及本次固定重构均给出

\[
M=69,\quad Q_m=455,\quad R_m=441,\quad
K_m=36,\quad H_m=1.
\]

取临界冗余模数

\[
a=c+\Lambda=56+63=119\in S,
\qquad r=55.
\]

用式 (6) 的 Apéry 正规化顺序选择新截面，其全部七个轴仍是真正的最小生成元，并且都小于 \(119\)。直接构造全部 \(119\) 个 Apéry 代表，得到

\[
\begin{aligned}
U_{119}(55)=V&=55, &V-c&=-1,\\
U_{119}(55)-g&=12, &K_\infty&=36,\\
Q_{119}&=42126, &R_{119}(55)&=43554.
\end{aligned}
\]

特别地，

\[
R_{119}(55)-Q_{119}=1428=119\cdot12.
\]

这是 \(V\ge c\) 的严格反例；它满足本题在该目标上的弱不等式。本文没有把另一个坐标次序下的通量值混入这个固定截面，也没有检查全部 \(119\) 个目标。

## 固定生成元个数下的无界失败

统一桥可以直接应用于已有的全参数证明，无须重新搜索。以 [固定八生成元族](maximal-residue-search.md) 为例，对 \(q\ge2\)，

\[
S_q=\langle14q,22q,23q,57q,61q,62q,63q,70q+1\rangle
\]

具有相容 Apéry 截面，并满足

\[
c_q=70q^2-14q,\qquad
n_q=35q^2-22q,\qquad H_q=q.
\]

取 \(a_q=c_q+(70q+1)=70q^2+56q+1\)，即可得到

\[
V_q-c_q=-q\longrightarrow-\infty,
\qquad
U_{a_q}(c_q-1)-g_q=35q^2-23q>0.
\]

所以加强式的失败幅度在固定 \(e=8\) 下无界，但这些点仍通过弱短模数条件。[固定六生成元族](review-concurrent-family.md) 同样有 \(H_q=q\)，代入桥后也给出固定 \(e=6\) 的无界通量失败；该推论沿用旧族的合法性与参数证明。

## 固定核验与剩余问题

[新核验脚本](short-modulus-check.py) 只处理上述一个半群、一个新模数 \(119\) 和目标 \(55\)，没有候选搜索。它使用有限整数成员闭包确认 conductor、genus、最小生成元及两个 Apéry 集，再以按整数值递增的独立动态规划计算式 (6) 的最小分解，逐个成员与 Apéry 正规化乘积公式比较。它直接检查新截面的下闭性、真实权重、全部边界重数、跨切口的每条边及其容量，最后分别从余数公式计算 \(U,R\) 并核对式 (13)。

脚本没有导入既有半群或分解辅助程序，入口拒绝 `-O/-OO`，进程 CPU 硬限制为五秒。单次固定执行实际使用 `0.001110` CPU 秒，全部断言通过。完整旧、新截面、跨切口边、数值与源码 SHA-256 保存于 [核验证书](short-modulus-verification.json)。复现命令为：

```sh
UV_CACHE_DIR=/private/tmp/uv-source-audit-cache uv run --offline --no-project python research/wilf-conjecture/work/short-modulus-check.py --output research/wilf-conjecture/work/short-modulus-verification.json
```

统一桥的模端点、复制数、零权方向的良序性以及相容量词均另经独立纯纸面审核。数学计算只包括上述指定证书；未将其他分支未归档的发现过程计数作为本记录证据。

原全目标短模数命题 \(U_a(r)\ge g\) 仍未证明，也未在此给出反例。现阶段不能据此断言 \(a\) 必须是最小生成元。已经排除的是把该命题进一步加强为通量 \(V\ge c\) 的路线；已经确立的是在真实下闭截面、相容截面各自范围内都适用的精确桥式 (13)。
