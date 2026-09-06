# 右 primitive 窗口与 conductor 的严格余量

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，从上一批已经证明的最大 Apéry primitive 五维定理继续研究孤立坐标。新的结论覆盖 conductor 删除不是 strong 的分支，不以一般四生成元 Wilf 定理为前提。

**定理 1。** 若数值半群 \(S\) 满足 \(e(S)\le5\)，且 conductor \(c>m\) 是 primitive，则

\[
\boxed{W(S):=e(S)|S\cap[0,c)|-c\ge1.}
\tag{1}
\]

**定理 2。** 若 \(e(S)=5\)，且存在 primitive

\[
\boxed{
p\in\left[c,\ c+\left\lfloor\frac{m-1}{4}\right\rfloor\right],
}
\tag{2}
\]

则 \(W(S)\ge0\)。这个定理允许普通半群，不声明普遍严格余量。

此前 [最大 Apéry primitive 的五维定理](primitive-apery-five.md) 要求右窗最末点 \(c+m-1\) 为 primitive；定理 2 要求右窗前四分之一内出现 primitive，两者的位置要求不同，同一半群也可能同时满足两种条件。定理 1 进一步排除 conductor 位置的零余量。本文没有证明一般五生成元 Wilf 猜想。

末节给出任意数量孤立坐标的精确高度容量恒等式，并用六生成元计数下的抽象形状说明纯几何预算出现的新缺口；该形状随后被原循环标签排除，不是真实 Apéry 反例。

本文作者及本路线唯一理论子任务的全部数学推导为纸面工作，数学程序执行次数为零，没有参数扫描、研究联网、Git 操作或其他文件修改。此记录只覆盖本路线，不代表负责人其他并行工作的计算用量。

## 记号与已证输入

写

\[
\mathcal A=\operatorname{Ap}(S,m),\qquad
M=\max\mathcal A=c+m-1,\qquad
n=|S\cap[0,c)|,\qquad
q=\left\lceil\frac cm\right\rceil.
\]

对 \(w\in\mathcal A\)，定义实际左链长度

\[
\ell(w)=\left\lceil\frac{c-w}{m}\right\rceil.
\]

则 \(\ell(w)\ge0\)、\(\ell(0)=q\)，按原模 \(m\) 分拆左链得到

\[
n=\sum_{w\in\mathcal A}\ell(w),\qquad
\sum_{w\in\mathcal A}w=m(c-n)+\frac{m(m-1)}2.
\tag{3}
\]

第二式是同一完整 Apéry 集的 Selmer 公式。后面的剥离不会更换这个模数。

本文使用以下已证输入，并在需要处核对适用前提。

* [三分之一密度定理](low-density-structure.md) 给出 \(e\ge m/3\Rightarrow W\ge0\)。对五生成元负例，这意味着 \(m\ge16\)；这项非负定理本身不用于排除等号。
* [浅层严格界](frobenius-zero-boundary.md) 给出 \(m<c\le2m\) 时 \(W\ge(n-1)(2m-c)\)。因 \(n\ge2\)，开区间 \(m<c<2m\) 中严格为正。普通半群 \(c=m\) 满足 \(W=0\)。
* 同一 [Frobenius 零边界定理](frobenius-zero-boundary.md) 及其 [独立审稿](review-frobenius-zero-boundary.md) 已证明：\(e\le4,\ c>m\) 为 primitive 时 \(W\ge1\)。
* [纤维亏损锐界](deformation-sharpness.md) 适用于含全部单位点、正权重的有限下闭集：若不是完整总次数单纯形，其真实亏损至少为最大轴权重的一半。
* [五维最大 primitive 证明](primitive-apery-five.md) 及 [独立审稿](review-primitive-apery-five.md) 已给出三、四、五层的完整影子与差集分类。下文明确证明这些分类在新的权重上界下仍成立，不将其原定理直接应用于另一个半群。

## 右 primitive 的孤立坐标

先设 \(c>m\)，并取任意右 primitive

\[
p=c+\delta,\qquad 0\le\delta\le m-1.
\]

它属于 \(\mathcal A\)：否则 \(p-m\in S\)，会使 \(p\) 分解。任何含 \(p\) 的非平凡 primitive 表达都至少为 \(p+(m+1)>c+m-1=M\)，所以在固定的 canonical Apéry 截面中，\(p\) 的坐标只出现为一个孤立单位点。

当 \(e=5\) 且 \(p<M\) 时，删去该单位点得到

\[
\boxed{
C\subseteq\mathbb N^3,\qquad |C|=m-1,\qquad
0,e_1,e_2,e_3\in C,\qquad
\max_{\alpha\in C}\operatorname{wt}(\alpha)=M.
}
\tag{4}
\]

三个轴权重 \(a_1,a_2,a_3\) 是其余非 multiplicity primitive，互异且至少为 \(m+1\)。由于 \(p<M\)，原最大值确实留在 \(C\) 中，式 (4) 的最大值是真实值。

被删去的 \(p\) 位于右侧，\(\ell(p)=0\)。因此

\[
\boxed{n=\sum_{\alpha\in C}\ell(\operatorname{wt}(\alpha)).}
\tag{5}
\]

\(C\) 中不同向量仍有互异的实际值及模 \(m\) 标签。它有 \(m-1\) 个点，并不因此成为任何新模数下的完整 Apéry 集。

记 \(N=m-1\)。从式 (3) 准确减去 \(p=c+\delta\)，得到

\[
\sum_C\operatorname{wt}
=(m-1)c-mn+\frac{m(m-1)}2-\delta.
\]

定义三维真实纤维亏损

\[
D_C=3NM-4\sum_C\operatorname{wt}.
\]

直接整理有

\[
\boxed{
D_C=4mn+N(m-3-c)+4\delta.
}
\tag{6}
\]

特别地，若 \(W=5n-c=-k\)，则

\[
\boxed{
D_C=N(m-3)-(m-5)n-Nk+4\delta.
}
\tag{7}
\]

式 (6) 不要求 \(W\) 的符号；式 (7) 在 \(k\ge0\) 时同时处理负值与零值。

### 八单位门槛

若 \(m\ge16\)，则

\[
\boxed{D_C>8.}
\tag{8}
\]

若 \(C\) 不是完整总次数单纯形，所引锐界适用，且最大轴权重 \(\Lambda\ge m+1\)，因此 \(D_C\ge\Lambda/2>8\)。若 \(C=\Delta_h^3\)，则 \(h\ge1\)、真实最大值为 \(h\Lambda\)，对称坐标求和给出

\[
D_C=hN(3\Lambda-a_1-a_2-a_3)\ge3hN>8.
\]

这里使用三个互异整数权重，保证括号至少为三。两种形状穷尽全部 \(C\)，且式 (4) 保证亏损使用的正是真实最大值。

## 放宽一单位后的三层接口

本节说明如何复用上一批分类。设一个固定下闭集 \(C\subseteq\mathbb N^3\) 满足

\[
|C|=m-1,\qquad 0,e_1,e_2,e_3\in C,\qquad
a_i\ge m+1,\qquad
\operatorname{wt}(\alpha)\le c+m-1,
\tag{9}
\]

其模 \(m\) 标签单射，且 \(n\) 是式 (5) 的链长和。若另有 \(m\ge16\)、\(q\in\{3,4,5\}\)，则上一批分类给出

\[
\boxed{
q=3:\ 5n>3m;\qquad
q=4:\ 5n\ge4m;\qquad
q=5:\ n\ge m.
}
\tag{10}
\]

与 [原证明](primitive-apery-five.md) 相比，唯一数值变化是原上界 \(c+m-2\) 放宽为 \(c+m-1\)。它只进入以下三个接口，严格性均保留。

**次数。** 若总次数至少为 \(q+1\)，实际权重至少为 \((q+1)(m+1)\)，仍超过 \(c+m-1\le(q+1)m-1\)。因此

\[
C\subseteq\Delta_q^3,\qquad
m=5+\sum_{j=2}^q f_j,\qquad
m\le1+\binom{q+3}{3},
\tag{11}
\]

其中 \(f_j\) 是 \(C\) 的次数 \(j\) 点数。

**逐链影子。** 若 \(\beta\le\alpha\in C\)，总次数差为 \(r=|\alpha|-|\beta|\ge1\)，则

\[
\operatorname{wt}(\beta)
\le c+m-1-r(m+1)
=c-(r-1)m-r-1<c-(r-1)m.
\]

所以 \(\ell(\operatorname{wt}(\beta))\ge r\)。对固定低次数的影子族仍逐层嵌套，故原逐链收费没有重计。

**五层重复根。** 若三次点 \(w\) 含至少两个 \(a_i\)，则删去第三个因子后

\[
2a_i\le w-(m+1)\le c-2.
\]

当 \(q=5\) 时，严格的 \(c>4m\) 仍给

\[
\boxed{a_i<c/2<c-2m,\qquad \ell(a_i)\ge3.}
\tag{12}
\]

原证明剩下的正规影子、小层分类与差集单射只使用固定截面、点数和原模标签，没有使用更强的实际权重上界。为明确覆盖范围，下面列出全部分支的支付接口。

令 \(r_j,v_j,u_j,t_j\) 分别是次数 \(j\) 层的一次、二次、三次、四次影子数，空层计零；令 \(v=f_2,u=f_3,t=f_4,s=f_5\)。逐链式准确给

\[
n\ge q+\sum_{j=2}^q r_j+\sum_{j=3}^q v_j
       +\sum_{j=4}^q u_j+\sum_{j=5}^q t_j.
\tag{13}
\]

正规影子比率仍为 \(f_3\le5v_3/3\)、\(f_4\le3u_4/2\)、\(f_5\le7t_5/5\)，以及同型的影子间比率；二次影子数至多为三、等于四、等于五时，支持的三次点分别至多为四、五、七。这些有限分类的完整纸面证书见原证明式 (7)–(10)。

**三层。** \(m\le21\) 而 \(f_3\ge5\)。三轴均出现且 \(v_3\ge4\)，式 (13) 给 \(n\ge13\)，所以 \(5n\ge65>63\ge3m\)。

**四层有四次点。** 原代入仍给

\[
5H_4-4m\ge-3r_2+\frac53r_3+5r_4+2u_4>0,
\]

其中 \(H_4\) 是式 (13) 的右侧。最后一步只用 \(r_2\le3,r_3\ge2,r_4,u_4\ge1\)；\(r_3\le1\) 会迫使 \(m\le13\)。

**四层无四次点。** \(n\ge10+v_3\)。\(v_3=4,5,6\) 且 \(u\le9\) 分别给 \((m,n)\) 界 \((16,14),(18,15),(20,16)\)，足够推出 \(5n\ge4m\)。唯一完整十项三次层强制 \(m=21\)，却需要二十八个互异差标签。

**五层有五次点。** 原影子代入仍给

\[
H_5-m\ge-r_2-\frac13r_3+r_4+r_5+\frac1{10}u_4+u_5.
\]

\(r_4\ge2\) 时严格为正；\(r_4=1\) 时只有同一条纯四、五次链，准确下界为 \(B+5\ge1\)，其中 \(B=r_2+r_3+v_3-v-u\ge-4\)。

**五层最高次数四。** \(H_5-m=B+K\)，\(K=r_4+v_4+u_4-t\)。\(r_4=2,3\) 的正规影子与两变量分类均给整数 \(K\ge4\)。\(r_4=1\) 时 \(K=2\)；唯一尚可能不足的两项是九个或十个三次点，分别强制 \(m=21,22\)，而相应原模差集分别至少有二十二、二十八个标签。

**五层最高次数三。** 记 \(r\) 为重复轴数。式 (12) 给 \(n\ge11+r+v_3\)；小影子分类给 \(u\le r+v_3\)，唯一完整十项三次仍由二十八差排除。因此 \(n\ge11+u\ge m\)。

所有差集排除都先给有限向量集 \(E,F\) 满足 \(E+F\subseteq C\)。两个差同余时，其交叉和是同一个 \(C\) 中的同标签点，故向量相等，得到 \(|E-F|\le m\)。二十八差取 \(E=\Delta_2^3,F=\Delta_1^3\)；删去一个三次点时，从 \(E\) 删去它的二次除子，分别剩二十五、二十三或二十二个差。原证明式 (11)–(13) 的这些集合与计数均未受权重上界放宽影响。

因此式 (10) 已覆盖全部三个层数。它不是对剥离集另用一次 Wilf 定理，而是对同一份实际左链与原模标签重复使用已经完整审定的组合分类。

## 右窗前四分之一

现在证明定理 2。反设 \(W=-k<0\)，其中整数 \(k\ge1\)。密度与浅层输入先给

\[
m\ge16,\qquad c>2m.
\]

因此式 (2) 中的 \(p\) 是非 multiplicity primitive，并且

\[
0\le\delta\le\left\lfloor\frac{N}{4}\right\rfloor<m-1.
\]

所以 \(p<M\)，式 (4)–(8) 全部适用。

先排除 \(n\ge m\)。若 \(n=m,k=1\)，则 \(c=5m+1\)，使 Frobenius 数 \(c-1=5m\) 属于 \(S\)，矛盾。其他两种情况由式 (7) 分别给

\[
\begin{aligned}
n=m,\ k\ge2
&\quad\Longrightarrow\quad D_C\le5-m+4\delta\le4,\\
n\ge m+1,\ k\ge1
&\quad\Longrightarrow\quad D_C\le9-m+4\delta\le8.
\end{aligned}
\tag{14}
\]

这里使用 \(m-5>0\) 及 \(4\delta\le N\)。两者都违反 \(D_C>8\)，所以 \(n\le m-1\)。

再由式 (6)，

\[
0<D_C
\le N(5m-3-c)+4\delta
\le N(5m-2-c).
\]

右侧括号是正整数，故

\[
\boxed{m\ge16,\qquad n\le m-1,\qquad 2m<c\le5m-3.}
\tag{15}
\]

式 (10) 排除三个可能的 \(q\)：三层、四层直接给 \(5n\ge c\)，五层给 \(n\ge m\)。因此负例不存在，定理 2 得证。

该证明只在负例反设之后剥离 \(p\)。普通半群 \(c=m=e=5\) 已有 \(W=0\)，不需要把 multiplicity 本身当作一个 canonical 坐标。

## conductor primitive 的严格结论

定理 1 的 \(e\le4\) 情形继承所引旧严格定理。下面固定 \(e=5,c>m\) 为 primitive，并反设

\[
W=-k\le0,\qquad k\ge0,\qquad c=5n+k.
\]

若 \(m<c<2m\)，浅层严格界已矛盾；若 \(c=2m\)，则 \(c\) 不是 primitive。因此必须 \(c>2m\)。

### \(m\ge16\)

直接剥离 \(p=c\)，即 \(\delta=0\)。式 (7)–(8) 给

\[
D_C=N(m-3)-(m-5)n-Nk>8.
\]

若 \(n\ge m+1\)，右侧最多为八。若 \(n=m,k\ge1\)，最多为四。剩下 \(n=m,k=0\) 会使 \(c=5m\)，也不是 primitive。因此

\[
n\le m-1.
\]

式 (6) 又给

\[
0<D_C\le N(5m-3-c),
\]

从而

\[
\boxed{n\le m-1,\qquad 2m<c\le5m-4.}
\tag{16}
\]

再次使用式 (10)。三层直接严格为正；四层若仍有 \(W\le0\)，只能 \(5n=c=4m\)，违反 conductor 的 primitive 性；五层与 \(n\le m-1\) 矛盾。这排除了大 multiplicity 的全部零值和负值，并没有把非负密度定理误用为严格定理。

### \(m\le15\)：混合四次的反射

使用原完整 canonical 集 \(B\subseteq\mathbb N^4\)，其中 conductor 坐标是孤立单位。若存在任意总次数至少四的混合点，下闭性保证存在一个混合四次除子 \(\alpha\)。

令 \(x=\operatorname{wt}(\alpha)\)。其完整指数盒在同一 canonical 集中单射，故实际子和值数

\[
V=\prod_i(\alpha_i+1)\ge8.
\]

这个最小值由指数型 \(3+1\) 取得。又因 \(x\ge4(m+1)\) 且 \(x<c+m\le(q+1)m\)，必有 \(q\ge4\)。

盒子在反射 \(u\mapsto x-u\) 下不变，全部子和值都是不同的实际 Apéry 值。每个反射对满足

\[
\ell(u)+\ell(x-u)
\ge\left\lceil\frac{2c-x}{m}\right\rceil\ge q-1.
\]

端点 \(0,x\) 的链长和另有下界 \(q\)。去掉这两个端点，其余至少六个点配对，允许中点固定，因此

\[
\boxed{
n\ge q+\frac{(V-2)(q-1)}2\ge4q-3,
\qquad
W\ge(20-m)q-15\ge5.
}
\tag{17}
\]

这里的反射同时适用于左、右 \(x\)，因为只用了 \(\ell(x)\ge0\)。这也可直接视为 [子和反射定理](apery-subbox-bound.md) 保留端点的特例。

因此在当前反设下，所有四次及以上点只能为纯轴。

### \(m\le15\)：孤立方向的严格容量

以下使用组合容量与实际 Wilf 账本之间的已有接口。对同一环境 \(\mathbb N^D\) 中的下闭集 \(A\)，定义

\[
b_A(y)=\sum_{i:y+e_i\notin A}(y_i+1),\qquad
h_A(y)=\max_{z\in A,\ z\ge y}(|z|-|y|),
\]

\[
\mathfrak C(A)=\sum_{y\in A}b_A(y)h_A(y),\qquad
J'(A)=\sum_{y\in A}(|y|-2)_+.
\tag{18}
\]

对于原完整实际集 \(B\)，[整数层补偿](carry-bound.md) 与 [模相关界](correlated-carry.md) 给出

\[
\boxed{W\ge\mathfrak C(B)-J'(B).}
\tag{19}
\]

只对三次截断 \(B_0=B\cap\{|y|\le3\}\) 作组合计数，始终保持原环境 \(D=4\)。记三次点数为 \(u\)、二次影子数为 \(v\)、三次层活跃轴数为 \(r\le3\)，全部单位点容量为 \(U_0\)。逐二次前驱求和准确给

\[
\mathfrak C(B_0)-J'(B_0)=U_0+6v-4u.
\]

若 \(u>0\)，每个三次活跃根在 \(B_0\) 中有高度二，而沿孤立 conductor 坐标的后继不存在，提供一份权重为一的缺边。因此 \(U_0\ge2r\)。正规影子又给 \(u\le5v/3,v\le2r\)，所以

\[
\boxed{
\mathfrak C(B_0)-J'(B_0)
\ge2r-\frac23v
\ge\frac23r>0.
}
\tag{20}
\]

若 \(u=0\) 但存在二次点，参与该二次点的根有高度一，同一个孤立方向给 \(U_0\ge1\)，而 \(J'(B_0)=0\)。若二次点也不存在，下闭性排除全部高次点，原 \(B\) 只有原点与四个单位点，故 \(m=e=5\)。此时 \(n\ge\lceil c/m\rceil\)，且 \(c>m\) 为 primitive 迫使 \(m\nmid c\)，也有 \(mn-c>0\)。

最后把纯高尾加回。记第 \(i\) 条纯轴最高次数为 \(a_i^\ast\ge4\)，其全部混合二次邻居数为 \(\lambda_i\)，\(2e_i\) 的混合三次邻居数为 \(\kappa_i\)。[多纯尾精确式](multi-tail-shadow.md) 在同一环境 \(D=4\) 中给出净增量

\[
\begin{aligned}
G_i
&=(a_i^\ast-3)
\left[\frac{(D-2)a_i^\ast}{2}+D-1-\lambda_i-\kappa_i\right]\\
&\ge(a_i^\ast-3)^2>0,
\end{aligned}
\tag{21}
\]

因为 \(0\le\kappa_i\le\lambda_i\le D-1=3\)。任意多条高轴的非零容量基点不交，精确式允许任意三次层，故这些增量可以相加。于是三次基底的严格正余量在加回全部纯尾后仍保持。只在这时对原完整 \(B\) 使用式 (19)，得到 \(W>0\)。

大、小 multiplicity 两部分穷尽全部 \(m\)，而 \(W\) 是整数，因此 \(W\ge1\)，定理 1 得证。

### 常数与删除解释

常数一仍然锐。对任意整数 \(Q\ge2\)，取

\[
T_Q=\{0,5,10,\ldots,5(Q-1)\}\cup[5Q-1,\infty).
\]

其 conductor 为 \(5Q-1\)，左元素数为 \(Q\)。四个非零 Apéry 基点分别位于剩余类 \(1,2,3,4\)，均在右窗口，不能减五或分解为两个正元素，所以连同 multiplicity 共五个 primitive。于是

\[
\boxed{e(T_Q)=5,\qquad W(T_Q)=5Q-(5Q-1)=1.}
\tag{22}
\]

conductor 本身为 primitive，\(Q\) 可以任意大。

若从五生成元 \(T\) 删除 primitive conductor \(x=c(T)>m(T)\)，则 \(n\) 保持、conductor 增加一。strong 删除还保持 \(e\)，而非 strong 删除使 \(e\) 减少一。由此分别有

\[
W(T)=W(T\setminus\{x\})+1,\qquad
W(T)=W(T\setminus\{x\})+n(T)+1.
\tag{23}
\]

定理 1 直接在原 \(T\) 中证明严格余量，因此同时覆盖这两种来源。它不声称非 strong 子半群本身满足一般四生成元 Wilf；所得结论在该子半群上只是 \(W(T\setminus\{x\})\ge-n(T)\)。

## 任意数量孤立坐标的精确接口

这里暂不限制嵌入维数。设有限下闭集 \(B\subseteq\mathbb N^{d+R}\) 包含全部单位点，其中最后 \(R\) 个坐标只以孤立单位点出现。删去它们后得到 \(C\subseteq\mathbb N^d\)。记

\[
h=\max_{y\in C}|y|,\qquad
\mathcal H(C)=\sum_{y\in C}h_C(y).
\]

对每个正点 \(y\in C\)，准确有

\[
h_B(y)=h_C(y),\qquad b_B(y)=b_C(y)+R.
\]

原点在两个环境中的边界都为零，且 \(h_C(0)=h\)；新增孤立单位的高度为零。因此

\[
\boxed{
\mathfrak C(B)=\mathfrak C(C)+R\bigl(\mathcal H(C)-h\bigr),
\qquad J'(B)=J'(C).
}
\tag{24}
\]

\(C=\{0\}\) 时取 \(h=\mathcal H(C)=0\)，公式仍成立。这里 \(\mathfrak C(C)\) 在其自己的 \(d\) 个坐标中计算，\(\mathfrak C(B)\) 在原来的 \(d+R\) 个坐标中计算，差异已由右侧的精确项完整记录。

实际半群的每个非 multiplicity 右 primitive 都提供一个这样的孤立坐标；可以选择其中任意 \(R\) 个。普通半群中的 \(m\) 本身虽然也在右侧，却不是 canonical 的非 multiplicity 坐标，不能把它计入 \(R\)。

### 六维时的抽象缺口

取抽象形状 \(C=\Delta_3^d\)，再加一个孤立单位点，令 \(R=1\)。在 \(C\) 中，只有最高层可能有缺失后继，而该层高度为零，所以 \(\mathfrak C(C)=0\)。另一方面

\[
\mathcal H(C)-h=2d+\binom{d+1}{2}=\frac{d(d+5)}2,
\qquad
J'(C)=\binom{d+2}{3}.
\]

故

\[
\boxed{
\mathfrak C(B)-J'(B)=\frac{d(13-d^2)}6.
}
\tag{25}
\]

\(d=3\) 时该差为二；\(d=4\) 时，形状具有六生成元的坐标计数，但

\[
|B|=36,\qquad \mathfrak C(B)=18,\qquad J'(B)=20.
\]

这说明孤立方向的额外高度不能在任意维数、任意抽象下闭形状上自动保证 \(\mathfrak C\ge J'\)。

但这不是一个真实 Apéry 形状。若它在原模 \(36\) 下具有 canonical 标签，取

\[
E=\Delta_2^4,\qquad F=\Delta_1^4,
\qquad E+F=\Delta_3^4\subseteq B.
\]

交叉和单射迫使差标签也单射。差集包含十五个非负、总次数至多二的向量，以及四种唯一负坐标为 \(-1\) 的部分；其余三个坐标非负且总和至多二，每部分有十点。因此

\[
\boxed{|E-F|=15+4\cdot10=55>36,}
\tag{26}
\]

矛盾。式 (25) 是纯几何预算的障碍，式 (26) 则指出实际加法标签仍能排除它。一般维数的后续机制需要同时保留孤立方向高度与合法交叉和域，不能把抽象负容量误报为 Wilf 反例。

## 证据与范围

conductor 本身的孤立坐标由唯一理论子路线先提出，作者独立重建 Selmer 亏损、全部上界接口及严格结论。小 multiplicity 的反射排除和额外单位容量由作者提出，子路线完整阅读所用反射与纯尾稿后逐式交审。右窗前四分之一由负责人提出，作者独立核对全部整数分支和上界，特别保留 \(n=m,k=1\) 的 Frobenius 例外。一般孤立坐标恒等式与六维抽象例也已由两条路线分别核验。

上述交审者参与了本批构造，交审与未参与推导者的独立全文终审区分记录。本稿冻结后另交完整独审，不以局部核验代替全部二十六式及依赖范围的检查。

本文完整证明 conductor 为 primitive 时的全部 \(e\le5\) 严格余量，以及五生成元右窗前四分之一的非负条件。一般五生成元半群可能没有这些 primitive 位置；更高维孤立坐标虽有精确容量式，也仍需要新的实际加法控制。一般 Wilf 猜想保持未解决。
