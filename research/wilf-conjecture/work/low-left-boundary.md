# 低左元素数的无密度定理

记录日期：2026-09-06。本批完整阅读 [探索入口](../ENTRY.md)。本文补齐 [实际左父图证明](low-density-structure.md) 的一个边界，得到不要求嵌入维数密度的结论：若 \(q=\lceil c/m\rceil\)、\(|L|\le3q\)，则 Wilf 不等式成立。原稿的全部低密度结构与支付在这个区域仍适用，只有完整二次核的 \(N=2q\) 端点需要补证。以下先说明依赖，再完整处理该端点；一般 \(|L|>3q,e<m/3\) 区域尚未解决。

## 记号与原证明依赖

沿用原稿记号，令

\[
n=|S\cap[0,c)|,\qquad W=en-c,\qquad
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,
\]

\[
A=\operatorname{Ap}(S,m)\cap[1,c),\qquad
\lambda_x=\left\lceil\frac{c-x}{m}\right\rceil,\qquad
N=\sum_{x\in A}\lambda_x=n-q.
\tag{1}
\]

\(S=\mathbb N\)、普通半群和 \(A=\varnothing\) 已有直接证明。以下 \(c>m\)、\(A\ne\varnothing\)。令 \(P\) 为 primitive 集，\(p=|P\cap[0,c)|\) 包含 \(m\)，\(R=e-p\)，\(Z=A\setminus P\)、\(h=|Z|\)，并记 \(N_D=\sum_{z\in Z}\lambda_z\)。

**定理 1。** 任意数值半群若满足

\[
\boxed{n\le3\left\lceil\frac cm\right\rceil,}
\tag{2}
\]

则 \(W\ge0\)。

原稿的结构假设是 \(N\le2q\)，等价于式 (2)。在这个假设下，全部实际父图的分数匹配数小于二，非环部分只能为星或三角形；每份左 primitive 表达不含混合三次子表达，纯幂至多四次。这些结论只使用 \(N\le2q\)。逐一支付的依赖如下。

* \(e\le3\) 使用 [已有独立证明](modular-proof.md#嵌入维数至多三的-wilf-推论)，\(h\le2\) 使用 [两个左分解值定理](additive-two-composite.md)。二者不要求 \(e\ge m/3\)。
* 没有混合左二项和时使用 [任意多纯幂链定理](additive-capacity.md)，同样不限制 \(e/m\) 或 \(N\)。
* 至少两叶的星、三角形、唯一左纯三次根的全部分支及单边星的外部平方，分别由原稿定理 3、4 和式 (14)–(18) 支付；其中低嵌入维数处理后只使用 \(e\ge4\)。
* 无外部平方的单边星剩下完整二次核。其 \(\varepsilon\le2\) 分支由原稿式 (12)、(20) 支付。\(\varepsilon\ge3\) 时，原稿式 (21) 给出 \(N\ge2q-1\)，而 \(N=2q-1\) 的式 (22) 也没有使用嵌入维数密度。

因此，只须在不假定 \(e\ge m/3\) 的情况下处理该二次核的 \(N=2q\)。下面独立列出所需数据，不将原稿最后的三分之一密度定理用作这个端点的证明前提。

## 完整二次核的额外 primitive

设 \(a<b\) 是不同的左 primitive，实际左分解值恰为

\[
Z=\{2a,a+b,2b\},\qquad h=3.
\tag{3}
\]

记

\[
X=\lambda_a,\quad Y=\lambda_b,\quad
U=\lambda_{2a},\quad V=\lambda_{a+b},\quad T=\lambda_{2b},
\]

\[
H=N-(X+Y+U+V+T).
\tag{4}
\]

所有核心外的左基点均为 primitive，故 \(H\ge p-3\ge0\)。令 \(d_2\) 为有 primitive 二项表示的不同右 Apéry 分解值数，\(\varepsilon\) 为没有这种表示的不同右 Apéry 分解值数。后者只可能是

\[
3a,\quad2a+b,\quad a+2b,\quad3b,
\qquad \varepsilon\le4.
\tag{5}
\]

这四个数严格递增。若 \(\varepsilon\ge3\)，第三个数满足数值上界 \(a+2b<c+m\)，不需要它自己是 Apéry 元素。直接取整给

\[
X+T\ge q-1,\qquad Y+V\ge q-1,
\qquad U\ge V\ge T\ge1.
\tag{6}
\]

现在设 \(N=2q\)。将式 (6) 加入式 (4)，得到

\[
\boxed{U+H\le2,\qquad p\le4.}
\tag{7}
\]

原有的 \(e\le3\) 情形已经处理，以下 \(e\ge4\)。所有 Apéry 基点按 primitive 与左右分解值计数，有

\[
m=e+3+d_2+\varepsilon.
\tag{8}
\]

若 \(p=3\)，全部非 multiplicity 左 primitive 对只有 \((a,a),(a,b),(b,b)\)，其和值全部在左。右 primitive 大于等于 \(c\)，也不能参与小于 \(c+m\) 的分解。因此 \(d_2=0\)，从而

\[
m\le e+7\le3e.
\tag{9}
\]

由于此时 \(n=3q\)，直接有 \(W=3eq-qm+\rho\ge\rho\ge0\)。

若 \(p=4\)，式 (7) 强制恰有一个核心外左 primitive \(d\)，并且

\[
\lambda_d=H=U=V=T=1,\qquad X=Y=q-2.
\tag{10}
\]

由于 \(\lambda_a-\lambda_{a+b}\ge\lfloor b/m\rfloor\ge1\)，有 \(q\ge4\)，于是 \(c>3m\)。\(\lambda_d=1\) 给 \(d\ge c-m\)，故

\[
2d\ge2c-2m>c+m.
\tag{11}
\]

全部可能的右 PP 对因此只有 \((a,d),(b,d)\)，即 \(d_2\le2\)。式 (8) 变成

\[
m\le e+9.
\tag{12}
\]

若 \(e\ge5\)，仍有 \(m\le3e\)，直接支付 \(n=3q\)。若 \(e=4\) 且 \(m\le12\)，同理。唯一尚待检查的极端是

\[
e=p=4,\quad R=0,\quad m=13,\quad d_2=2,\quad\varepsilon=4.
\tag{13}
\]

## 极端的独立两种排除方式

式 (13) 意味着式 (5) 的四个三次值以及 \(a+d,b+d\) 全部为不同的实际右 Apéry 元素。以下给出两份独立证书：第一份已足以支付 Wilf；第二份进一步证明该极端本身不可能存在。

### 取整与 conductor 余数

由 \(d\ge c-m\)、\(b+d<c+m\)，得 \(b<2m\)。因为 \(a<b\) 都是整数，\(a\le2m-2\)。再由 \(U=1\) 得 \(2a\ge c-m\)，所以 \(c\le5m-4\)。结合 \(q\ge4\)，只剩 \(q=4\) 或 \(q=5\)。

若 \(q=4\)，式 (10) 的 \(X=2\) 给 \(a\ge c-2m=2m-\rho\)。又 \(3a<c+m=5m-\rho\)，因此

\[
6m-3\rho\le3a<5m-\rho
\quad\Longrightarrow\quad
\rho>m/2=13/2>q.
\tag{14}
\]

若 \(q=5\)，由 \(2a\ge4m-\rho\) 与 \(a\le2m-2\) 得 \(\rho\ge4\)。倘若 \(\rho=4\)，必有 \(a=2m-2,b=2m-1\)。此时

\[
d\ge4m-4,\qquad b+d<6m-4
\]

迫使 \(d=4m-4=2a\)，与 \(d\) 是 primitive 矛盾。因此 \(\rho\ge5=q\)。两种情形都得到

\[
\boxed{W=4(3q)-(13q-\rho)=\rho-q\ge0.}
\tag{15}
\]

这已经补齐定理 1。全部推导使用有限个结构分支，不依赖参数枚举。

### 模十三的两个矩

独立审查另给出更强证书。式 (13) 下，整个 Apéry 集必须恰为

\[
\mathcal B=
\{ia+jb:i,j\ge0,\ i+j\le3\}
\mathbin{\dot\cup}\{d,d+a,d+b\}.
\tag{16}
\]

前一集合有十个不同实际值：零、两个 primitive、三个左二次值和四个右三次值；后一集合三个值又与之互异。因此这十三个值模十三必须各代表一个剩余类。

全部剩余类的一次、二次幂和均为零模十三。展开式 (16) 的一次矩，得到

\[
11(a+b)+3d\equiv0\pmod{13},
\qquad d\equiv5(a+b)\pmod{13}.
\tag{17}
\]

二次矩给

\[
21(a^2+b^2)+10ab+2d(a+b)+3d^2\equiv0\pmod{13}.
\tag{18}
\]

代入式 (17)，并约去非零系数二，得

\[
a^2-ab+b^2
\equiv(b-4a)(b-10a)\equiv0\pmod{13}.
\tag{19}
\]

由于十三为素数，\(b\equiv4a\) 或 \(b\equiv10a\)。前者使 \(d\equiv5(a+b)\equiv3b\)，后者使 \(d\equiv3a\)。但 \(d\) 在左且为 primitive，\(3a,3b\) 在右，均是不同的 Apéry 实际值；这两种同余都违反 Apéry 剩余类的唯一性。故式 (13) 不可行。

这个模矩证明独立于 \(q=4,5\) 的分类，并说明上述余下 \(e\ge4\) 的完整二次核在 \(N=2q,\varepsilon\ge3\) 时实际上自动满足 \(m\le3e\)。它没有说明所有 \(n\le3q\) 半群都满足该密度条件。

## 范围与复核

定理 1 覆盖全部 \(n\le3q\)，没有对 conductor、genus 或嵌入维数另设上界。结合先前的全部 \(e\ge m/3\) 定理，一个可能的 Wilf 反例必须同时满足

\[
e<m/3,\qquad n>3q.
\tag{20}
\]

这不是一般猜想的证明。原有 \(R\ge h\)、纯幂链及分数匹配充分条件也继续有效，不能把式 (20) 单独视为反例的充分条件。

本稿只做纸面推导，没有运行数学程序或搜索研究文献；推导及引用依赖均限于本单元已有证明和本批独立审查。原稿依赖、核心外链权计数、取整端点和模矩替代证书均见 [独立审查](review-low-left-boundary.md)。
