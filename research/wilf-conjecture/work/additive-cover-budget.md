# 至多一个左 Apéry 分解元素的加法预算

记录日期：2026-09-06。本批从已同步基线继续，完整重读 [探索入口](../ENTRY.md)，没有搜索研究文献或操作 Git。本记录推导适用于任意 conductor 的 Wilf 充分区域，不声称文献新颖性，也不声称已解决一般猜想。

主要结论是：**conductor 以下至多有一个可分解的非零 Apéry 元素时，Wilf 不等式成立。** 先证明没有这种元素时的精确非负预算，再利用唯一分解元素对右窗口三次幂的限制完成扩展。另独立证明 conductor 以下至多有两个 primitive 的区域，允许左 Apéry 元素包含任意长的幂链。

这些证明使用无序对的链长度预算和两生成元列的反向配对，不需要选择 PF 树。主要结论只有一个 \(e=3\) 端点引用本地已经证明的 [低嵌入维数结论](modular-proof.md#嵌入维数至多三的-wilf-推论)。它们支付了 Frobenius 双缺口集的普通需求，尚未支付附加局部误差。

## 共同记号与窗口

设 \(S\ne\mathbb N\)，multiplicity 为 \(m\)、conductor 为 \(c\)、最小生成元集为 \(P\)，并记

\[
L=S\cap[0,c),\qquad n=|L|,\qquad e=|P|,
\qquad W=en-c.
\tag{1}
\]

全部区间均取整数点。设

\[
q=\left\lceil\frac cm\right\rceil,\qquad
\rho=qm-c,\qquad 0\le\rho<m.
\tag{2}
\]

窗口 \(R=[c,c+m)\) 的 \(m\) 个整数全部属于 \(S\)。记 \(D\) 为其中 decomposable 元素的数量，\(p=|P\cap L|\) 为左 primitive 数。所有 primitive 都小于 \(c+m\)，因为 \(z\ge c+m\) 时 \(z=m+(z-m)\)。因此

\[
e=p+m-D.
\tag{3}
\]

当 \(c=m\) 时，\(S=\{0\}\cup[m,\infty)\)，有 \(n=1,e=m,W=0\)。以下证明中的非普通情形均假设 \(c>m\)，此时 \(m\in P\cap L\)，且 \(n\ge q\)。记

\[
N=n-q.
\]

由式 (2)、(3) 恒等地得到

\[
\boxed{
W=\bigl(pn-qD+\rho\bigr)+(m-D)N.
}
\tag{4}
\]

第二项非负。前两个定理直接证明括号中的项非负；第三个定理还使用第二项的容量，并在一个端点引用已有 \(e=3\) 结论。这个分解不把 Wilf 本身作为假设。

## 左 Apéry 全为 primitive 的区域

**定理 1。** 若

\[
\operatorname{Ap}(S,m)\cap[1,c)\subseteq P,
\tag{5}
\]

则 \(en\ge c\)。

**证明。** 普通情形已处理。把非零左 Apéry 元素列为 \(a_1,\ldots,a_k\)。每个不等于 \(m\) 的 primitive 都在 Apéry 集中：否则 \(a-m\in S\)，就给出正分解。因此假设 (5) 保证

\[
p=k+1.
\tag{6}
\]

令

\[
\ell_i=\left\lceil\frac{c-a_i}{m}\right\rceil\ge1.
\]

对应剩余类在 \(L\) 中的元素恰为 \(a_i,a_i+m,\ldots,a_i+(\ell_i-1)m\)。零剩余类有 \(q\) 个左元素，故

\[
n=q+\sum_{i=1}^k\ell_i,
\qquad N=\sum_{i=1}^k\ell_i.
\tag{7}
\]

窗口 \(R\) 在每个模 \(m\) 剩余类恰有一个代表。其代表不是 Apéry 元素，当且仅当该剩余类的 Apéry 基点小于 \(c\)。这些基点共有 \(k+1=p\) 个，其窗口代表都可减去一个 \(m\)，因此都是 decomposable。

令 \(d\) 为窗口中的 Apéry decomposable 数，便有精确式

\[
D=p+d.
\tag{8}
\]

每个这样的 Apéry 元素 \(z\) 都能写成 \(a_i+a_j\)。事实上，取任意正分解 \(z=u+v\)。由 \(z<c+m\) 和 \(u,v\ge m\)，有 \(u,v<c\)；若 \(u-m\in S\)，则 \(z-m\in S\)，违反 \(z\in\operatorname{Ap}(S,m)\)，对 \(v\) 同理。所以 \(u,v\) 都是非零左 Apéry 元素，再由假设知它们是所列 primitive。

对每个不同的 \(z\) 选一个无序表示 \(\{i,j\}\)，允许 \(i=j\)，得到 \(d\) 个互不重复的无序对，记为 \(\mathcal E\)。不同的 \(z\) 不可能选择同一个对，因为一个对的实际和值唯一。

写成

\[
a_i=c-\ell_i m+r_i,\qquad 0\le r_i<m.
\tag{9}
\]

若所选对的和 \(z=a_i+a_j\) 属于 \(R\)，由 \(z<c+m\) 得

\[
(\ell_i+\ell_j)m>c-m+r_i+r_j.
\]

因此

\[
\ell_i+\ell_j\ge q-1.
\tag{10}
\]

若恰等于 \(q-1\)，则

\[
z=c+m-\rho+r_i+r_j<c+m,
\]

故这种和值属于长度为 \(\rho\) 的尾窗

\[
[c+m-\rho,c+m).
\tag{11}
\]

记此类所选对数为 \(b\)。和值互不相同给出 \(b\le\rho\)；尤其 \(\rho=0\) 时没有此类。

全部 \(k\) 个顶点的无序对，包括对角线，其总链权为

\[
\sum_{1\le i\le j\le k}(\ell_i+\ell_j)
=(k+1)\sum_i\ell_i=pN.
\tag{12}
\]

每个非对角对在两个端点各使用一份链，对角对在同一端点使用两份；每个顶点总共出现 \(k+1\) 次。由于 \(\mathcal E\) 只是这些对的子集，式 (10)—(12) 给出

\[
qd
\le \sum_{\{i,j\}\in\mathcal E}(\ell_i+\ell_j)+b
\le pN+\rho.
\tag{13}
\]

结合 \(n=q+N\)、\(D=p+d\)，得到

\[
pn-qD+\rho=pN-qd+\rho\ge0.
\]

最后使用式 (4) 即得 \(W\ge0\)。\(k=0\) 时各个空和为零，上述证明同样成立。证毕。

### 非负余量的精确分解

上述证明保留了一个可逐项检查的分解。对固定选对 \(\mathcal E\)，令

\[
U=pN-\sum_{\{i,j\}\in\mathcal E}(\ell_i+\ell_j)\ge0,
\]

\[
V=\sum_{\substack{\{i,j\}\in\mathcal E\\ \ell_i+\ell_j\ge q}}
(\ell_i+\ell_j-q)\ge0.
\]

那么

\[
\boxed{W=U+V+(\rho-b)+(m-D)N.}
\tag{14}
\]

四项分别来自没有用于不同右 Apéry 和的无序对、所选对超出阈值的链长度、没有被异常和值占用的短尾窗、以及右 primitive 的额外左链容量。这是式 (4)、(8)、(12) 的恒等整理，不需要单射到 PF 支持，也不把未经证明的累计误差上界代入预算。

### 两个直接子域

若所有不等于 \(m\) 的 primitive 都至少为 \(c/2\)，则条件 (5) 自动成立。非零左 Apéry 元素的任意分解都不含 \(m\)；若它使用至少两个 primitive，其值至少为 \(c\)，矛盾。因而

\[
\min(P\setminus\{m\})\ge \frac c2
\quad\Longrightarrow\quad W\ge0.
\tag{15}
\]

条件 (5) 比式 (15) 更宽。例如固定半群 \(\langle6,9,52,56\rangle\) 的 \(c=60\)，非零左 Apéry 元素为 \(9,52,56\)，全为 primitive；但第二个 primitive \(9<c/2\)。其 \(n=22,e=4,W=28\)。

另一个便于按层使用的子域是

\[
c=4m,\qquad S\cap[m,2m)=\{m\}.
\tag{16}
\]

此时非零左 Apéry 元素只可能位于第二、第三层，并且全为 primitive：任何正分解中的加项若不含 \(m\)，都至少为 \(2m\)，和值至少为 \(4m=c\)。因此式 (16) 允许第二、第三层任意，只要求加法闭合与实际 conductor。

还可直接给出这一子域的粗余量。设第二、第三层的 Apéry 数分别为 \(u,v\)，则

\[
n=4+2u+v,\qquad p=1+u+v.
\]

右 Apéry 的分解只能来自第二层两个元素之和，所以

\[
D\le1+u+v+\binom{u+1}{2}.
\]

于是

\[
pn-4D\ge v(3u+v+1),
\]

\[
\boxed{W\ge v(3u+v+1)+(m-D)(2u+v)\ge0.}
\tag{17}
\]

## 至多两个左 primitive 的区域

**定理 2。** 若 \(p=|P\cap[0,c)|\le2\)，则 \(en\ge c\)。

这项结论由协作子路线独立推导，再逐项复核。它允许左 Apéry 中存在分解元素，因而不是定理 1 的直接推论。

**证明。** 普通情形 \(c=m\) 已处理。对 \(c>m\)，有 \(p\ge1\)。

若 \(p=1\)，唯一左 primitive 为 \(m\)。每个左元素都由左 primitive 生成，所以

\[
L=\{0,m,\ldots,(q-1)m\},\qquad n=q.
\]

任何右窗口 decomposable 的正加项都小于 \(c\)，因此右窗口恰有一个 decomposable，即其中唯一的 \(m\) 的倍数。故 \(D=1,e=m,W=\rho\ge0\)。

以下设 \(p=2\)，写左 primitive 为 \(m,a\)。令 \(T=\langle m,a\rangle\)，这里不要求 \(\gcd(m,a)=1\)。因为每个左元素的分解只使用左 primitive，

\[
S\cap[0,c)=T\cap[0,c).
\tag{18}
\]

右窗口中可分解的 \(z=u+v\) 有 \(u,v<c\)，所以属于 \(T\)。反过来，\(T\cap[c,c+m)\) 的元素大于两个生成元 \(m,a<c\)，必可分解。故

\[
D=|T\cap[c,c+m)|.
\tag{19}
\]

令

\[
M=\frac{m}{\gcd(m,a)}.
\]

每个 \(T\) 元素有唯一的列表示

\[
ja+hm,\qquad 0\le j<M,\quad h\ge0.
\]

存在性来自把 \(j\) 模 \(M\) 化简，并把 \(Ma\) 加到 \(m\) 的系数；唯一性来自 \(ja\) 的模 \(m\) 剩余类互异。

设

\[
r=\bigl|\{j:0\le j<M,\ ja<c+m\}\bigr|.
\]

这些指标恰为 \(0,\ldots,r-1\)。每列在窗口恰有一个元素，其余列在窗口为空，故 \(D=r\le M\le m\)。对这些指标定义

\[
h_j=\left\lceil\frac{c-ja}{m}\right\rceil\ge0,
\qquad z_j=ja+h_jm\in[c,c+m).
\tag{20}
\]

注意允许 \(h_j=0\)：某列可能只在右窗口出现，不能把它从配对中删除。窗口元素 \(z_j\) 两两不同，而

\[
n=\sum_{j=0}^{r-1}h_j.
\tag{21}
\]

取 \(j'=r-1-j\)，并记 \(b_0=(r-1)a<c+m\)。则

\[
m(h_j+h_{j'})=z_j+z_{j'}-b_0>c-m.
\]

由 \(c=qm-\rho\)，得到

\[
h_j+h_{j'}\ge q-1.
\tag{22}
\]

若恰等于 \(q-1\)，则

\[
z_j\le b_0+(q-1)m-c<c+\rho,
\]

故此类指标对应的 \(z_j\) 位于长度为 \(\rho\) 的头窗 \([c,c+\rho)\)。不同指标的 \(z_j\) 不同，所以坏指标至多有 \(\rho\) 个。对全部 \(r\) 个指标求和，即得

\[
\boxed{2n\ge qr-\rho.}
\tag{23}
\]

这里按指标计数，即使 \(j=j'\) 也直接成立，无须假设所有配对都是两个不同元素。

最后，\(e=m-r+2\)、\(n\ge q\)，从而

\[
W=(2n-qr+\rho)+(m-r)(n-q)\ge0.
\tag{24}
\]

证毕。

## 至多一个左 Apéry 分解元素

**定理 3。** 若

\[
\bigl|\bigl(\operatorname{Ap}(S,m)\cap[1,c)\bigr)\setminus P\bigr|\le1,
\tag{25}
\]

则 \(en\ge c\)。条件不限制 conductor 的层数，也不限制其他左 Apéry primitive 的位置或数量。

**证明。** 没有左 Apéry 分解元素的情形由定理 1 覆盖，\(p\le2\) 由定理 2 覆盖。以下设 \(p\ge3\)，且恰有一个左 Apéry 分解元素 \(z\)。把其余非零左 Apéry 元素，即 primitive，列为 \(a_1,\ldots,a_k\)，其中 \(k=p-1\)。令

\[
\ell_i=\left\lceil\frac{c-a_i}{m}\right\rceil,\qquad
h=\left\lceil\frac{c-z}{m}\right\rceil\ge1,
\qquad N_P=\sum_i\ell_i,\qquad N=N_P+h.
\tag{26}
\]

任何 Apéry 元素的 primitive 分解都不含 \(m\)，且每个非零子分解仍是 Apéry 元素，否则整个元素也可减去 \(m\)。对于右 Apéry 元素 \(w<c+m\)，任意真子分解 \(u\) 还满足

\[
u\le w-m<c.
\tag{27}
\]

因此，\(z\) 的每个 primitive 分解都恰有两个加项：若有至少三个，任取两个便得到一个小于 \(z\) 的左 Apéry 分解元素，违反唯一性。

同样，若右 Apéry 元素 \(w\) 有三个 primitive 加项 \(a,b,d\)，其三个两项和都必须等于 \(z\)。相减得 \(a=b=d\)，故唯一可能是

\[
z=2a,\qquad w=3a.
\tag{28}
\]

四项或更多也不可能，因为其中一个两项子和与一个三项子和会给出两个不同的左 Apéry 分解元素。这些论证只用实际和值的大小和 Apéry 性，不假设分解唯一。

把右 Apéry decomposable 分成两个不交部分。第一部分是能表示成两个 primitive 之和的元素，数量记为 \(d_2\)，每个选择一个这样的无序对。第二部分至多是一个没有二项 primitive 表达的元素 \(3a\)，其数量为 \(\varepsilon\in\{0,1\}\)。如果 \(3a\) 也有二项表达，则把它放在第一部分，不能重复计数。

左 Apéry 基点共有 \(p+1\) 个，所以

\[
D=p+1+d_2+\varepsilon.
\tag{29}
\]

再为左元素 \(z\) 固定一个 primitive 对 \(z=a_i+a_j\)，记其链权为 \(w_z=\ell_i+\ell_j\)。这个对不会出现在任何右和值的所选表示中。全部 primitive 无序对的总链权为 \(pN_P\)；重复使用定理 1 的右窗阈值和至多 \(\rho\) 个异常和值的论证，得到

\[
qd_2\le pN_P-w_z+\rho.
\tag{30}
\]

此外，取整函数的基本不等式给出

\[
w_z
\ge\left\lceil\frac{2c-z}{m}\right\rceil
\ge q+h-1.
\tag{31}
\]

记右 primitive 数为 \(R_P=m-D\ge0\)。将式 (29)、(30) 代入共同恒等式 (4)，得

\[
\boxed{
W\ge R_PN+ph+w_z-q(1+\varepsilon).
}
\tag{32}
\]

若 \(\varepsilon=0\)，式 (31) 直接给出

\[
W\ge R_PN+(p+1)h-1\ge0.
\tag{33}
\]

现在设 \(\varepsilon=1\)。由式 (28)，可为 \(z\) 选择对 \(\{a,a\}\)，所以 \(w_z=2\ell_a\)，且

\[
2a<c\le3a<c+m.
\]

写 \(a=Km+r_a\)，其中 \(K\ge1\)、\(0<r_a<m\)。primitive \(a\ne m\) 不可能是 \(m\) 的倍数，所以这里的余数严格为正。由 \(c>3a-m\) 得

\[
\frac{c-2a}{m}>\frac{a-m}{m}>K-1,
\qquad h\ge K.
\]

同时

\[
q-\ell_a
=\left\lceil\frac cm\right\rceil
-\left\lceil\frac{c-a}{m}\right\rceil
\le\left\lceil\frac am\right\rceil=K+1.
\]

因此式 (32) 给出

\[
\boxed{W\ge R_PN+(p-2)K-2.}
\tag{34}
\]

当 \(p\ge4\) 时，右边非负。若 \(p=3\) 且 \(R_P\ge1\)，则 \(N\ge h\ge1\)，仍有 \(R_PN+K-2\ge0\)。最后若 \(p=3,R_P=0\)，由 \(e=p+R_P=3\) 使用本地已证的 [嵌入维数至多三的 Wilf 推论](modular-proof.md#嵌入维数至多三的-wilf-推论)。该端点依赖是明确的，没有用一般 Wilf 猜想补缺口。

所有情形都已覆盖。证毕。

定理 3 的扩展由负责人在定理 1 的无序对预算上提出，随后由本路线和独立子路线逐项检查真子分解端点、二项与三次幂的互斥计数、取整差及各个 primitive 数分支。其适用边界仍是至多一个左 Apéry 分解元素；两个或更多时，右窗口真子分解不再被一个固定和值强制，本文没有给出相应一般预算。

## 与已有范围的关系

定理 1 给出独立的直接加法预算及式 (14) 的四项余量分解，并不扩大本地已经证明的全部二次 Apéry 范围。在其假设下，左 Apéry 都是 primitive，右 Apéry 分解又全有二项 primitive 表达，所以可以选取次数至多二的分解下闭截面，因而也由 [二次 Apéry 定理](quadratic-apery.md) 覆盖。

定理 2 的左分解只使用一个非 \(m\) primitive；右 Apéry 的其他 primitive 各自是孤立轴，故其截面是一条幂链与若干孤立单位轴的并，也在既有 [坐标轴并机制](modular-proof.md) 的范围内。这里的列配对给出了不同的直接计数证明与式 (23) 的窗口不等式。

定理 3 的无额外三次幂分支同样可选择二次截面。其需要另行处理的结构是一个左平方 \(2a\)、一个不可改选为 primitive 对的右立方 \(3a\)，与其他 primitive 及右二项和共存；本证明直接控制这些项共用的无序对预算。本文没有声称已经完整比较这种结构与所有既有充分条件，更不主张文献新颖性。

## 双缺口预算与尚未闭合的强项

对 \(S\ne\mathbb N\)，令 \(F=c-1\)、\(G=\mathbb N\setminus S\)，并定义

\[
B_F=\{x\in G:F-x\in G\}.
\]

反射集合 \(\{F-s:s\in L\}\) 由 \(n\) 个不同缺口构成，故

\[
|B_F|=g-n=c-2n,\qquad
(e-2)n-|B_F|=W.
\tag{35}
\]

所以这些定理各自在明确的结构区域内给出了非循环的支付证明：

\[
|B_F|\le(e-2)n.
\]

但是 [Frobenius 星树的预算](cover-average.md) 还要求支付

\[
|B_F|+\sum_{x\in B_F}\delta_x,
\qquad
\delta_x=|C(x)|-\ell_x^{\rm local}\ge0.
\]

本文中的链长度 \(\ell_i\) 与这个局部下界 \(\ell_x^{\rm local}\) 是不同对象。上述定理没有控制 \(\sum_{B_F}\delta_x\)，不推出相应星树证书普遍非负。若左 Apéry 至少具有两个分解元素，而且左 primitive 多于两个，本文的区域也都不能直接使用。

最后，\(S=\mathbb N\) 有 \(c=n=0\)，原 Wilf 不等式直接成立；不在此情形引入 Frobenius 数或双缺口集。

## 固定核验

[核验脚本](additive-cover-budget-check.py) 与 [机器记录](additive-cover-budget-verification.json) 只重建预先指定的有限个半群，用独立成员判断检查实际最小生成元、Apéry 集、conductor、全部左链、右分解窗口，以及两个区域的预算和唯一分解元素的分类。没有半群扫描、PF 树搜索或局部误差计算。

正式脚本只运行一次，核验主体耗时 \(0.000660\) CPU 秒，共 13 个预先声明的固定例，远低于本路线的 10 CPU 秒限额。成员判断分别由剩余类最短路和整数布尔闭包重建；所有实际最小生成元与 conductor 都与固定输入声明一致。

| 实际最小生成元 | \(c\) | \(p\) | 左 Apéry 分解元素数 | \(W\) | 核验分支 |
| --- | ---: | ---: | ---: | ---: | --- |
| \(1\) | 0 | — | — | 0 | \(\mathbb N\) |
| \(5,6,7,8,9\) | 5 | 0 | 0 | 0 | ordinary |
| \(5,16,17,18,19\) | 15 | 1 | 0 | 0 | 空左 Apéry 非零部分 |
| \(6,10,11,15\) | 20 | 4 | 0 | 16 | 非整层尾窗 |
| \(6,9,52,56\) | 60 | 4 | 0 | 28 | 深 conductor |
| \(10,21,22,27,33,45,46\) | 40 | 5 | 0 | 37 | 四层、任意上层 |
| \(5,7\) | 24 | 2 | 2 | 0 | 双生成元长列 |
| \(4,7\) | 18 | 2 | 1 | 0 | 两左 primitive |
| \(6,9,16,35\) | 30 | 3 | 1 | 22 | 混合左二项和 |
| \(8,11,18,25,28,31\) | 24 | 3 | 1 | 18 | 左平方、无立方 |
| \(8,11,13,28,31\) | 26 | 3 | 1 | 19 | 立方与右 primitive |
| \(10,16,27,29,44,51\) | 42 | 4 | 1 | 36 | 立方、四个左 primitive |
| \(5,7,13\) | 17 | 3 | 1 | 7 | \(e=3\) 端点 |

在 \(\langle6,10,11,15\rangle\) 中，右 Apéry 和 \(25=10+15\) 的链权为 \(2+1=q-1\)，实际触发短尾窗；式 (14) 的四项为 \(13,0,3,0\)。在 \(\langle6,9,52,56\rangle\) 中，四项为 \(27,1,0,0\)，说明所选对的超阈值项也会非零。

原始的一分解元素下界 (32) 不能在低维端点直接充当一般正性证明：\(\langle4,7\rangle\) 给出下界 \(-2\)，由双列定理处理；\(\langle5,7,13\rangle\) 给出下界 \(-1\)，本稿明确使用已有 \(e=3\) 定理。机器记录保留这些负中间值，没有用实际 \(W\ge0\) 来篡改中间预算。

重要无限结论由完整证明承担，固定核验仅用于查错。上述时间是一次正式核验主体的测量值，不将普通文件读取、静态检查或工具启动壁时冒充数学核验 CPU 时间。
