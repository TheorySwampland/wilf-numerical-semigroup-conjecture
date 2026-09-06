# 全部左父对预算与密度桥梁

已完整阅读 [探索入口](../ENTRY.md) 和 [一般左链误差恒等式](additive-two-composite.md)。本文不按左分解元素的个数逐项分类，而把它们的全部合法父对同时保留，得到任意 conductor 下的充分条件；另由左链长度的不可行性条件推出 \(e\ge m/2\) 的 Wilf 不等式。推导和独立子审均为纸面工作，没有运行数学程序、联网检索研究文献、修改旧文件或操作 Git，不声称文献新颖性。

## 记号与边界

\(S=\mathbb N\) 时 \(m=e=1,c=n=0,W=0\)。普通半群 \(c=m\) 时 \(e=m,n=1,W=0\)。以下均设 \(c>m\)，并记

\[
q=\left\lceil\frac cm\right\rceil,
\qquad \rho=qm-c,
\qquad L=S\cap[0,c),\quad n=|L|,
\qquad W=en-c.
\]

令 \(P_L^*\) 为不等于 \(m\) 的左 primitive 集，\(Z\) 为非零左 Apéry 分解元素集，写

\[
|P_L^*|=p-1,\qquad |Z|=h.
\]

这里 \(p\) 包含左 primitive \(m\)。对任意非零左 Apéry 元素 \(u\)，令

\[
\lambda_u=\left\lceil\frac{c-u}{m}\right\rceil\ge1,
\quad
N_P=\sum_{u\in P_L^*}\lambda_u,
\quad
N_D=\sum_{z\in Z}\lambda_z,
\quad N=N_P+N_D.
\]

于是 \(n=q+N\)。记右窗口 \([c,c+m)\) 的 decomposable 数为 \(D\)，右 primitive 数为 \(R=m-D\)。所有 primitive 小于 \(c+m\)，因此

\[
e=p+R,
\qquad W=RN+pn-qD+\rho.
\tag{1}
\]

这些式子不要求某个左 primitive 子集具有 gcd 一；只使用 \(S\) 本身是数值半群。

## 父对与精确余量

允许的对分成两类：

* 两个 \(P_L^*\) 元素的无序对，允许对角对，记作 PP。
* 一个 \(P_L^*\) 元素与一个 \(Z\) 元素的对，按两端角色计一次，记作 PD。

对 \(\{u,v\}\) 的链权为 \(\lambda_u+\lambda_v\)；对角 PP 对计一次，但权重为 \(2\lambda_u\)。父对按实际元素计数，不按同一元素的 primitive 分解词重复计数。

对每个 \(z\in Z\)，定义

\[
\operatorname{Par}(z)=\{\text{允许对 }\{u,v\}:u+v=z\},
\qquad r_z=|\operatorname{Par}(z)|,
\]

\[
Q_L=\sum_{z\in Z}\sum_{\{u,v\}\in\operatorname{Par}(z)}
(\lambda_u+\lambda_v).
\tag{2}
\]

每个 \(r_z\ge1\)：从 \(z\) 的 primitive 分解中抽出一个因子，余下部分是非零左 Apéry 元素。Apéry 因子闭性排除了 \(m\)，也保证这个剩余部分仍是 Apéry 元素。不同 \(z\) 的父对集合互不相交，因为一个固定对只有一个实际和值。

令 \(d\) 为右 Apéry decomposable 数。它们也都具有一个允许对表示：右值 \(w<c+m\) 的每个正真因子小于 \(c\)。为每个不同的右值选择一个允许对，这些选择彼此不同，并与式 (2) 的所有左父对不交。

全部允许对的总链权为

\[
T=pN_P+hN_P+(p-1)N_D=pN+hN_P-N_D.
\tag{3}
\]

若左元素之和落在右窗口，其链权至少为 \(q-1\)；恰为 \(q-1\) 的实际和值落在长度为 \(\rho\) 的尾窗 \([c+m-\rho,c+m)\)。所以右侧选对的异常数 \(b\) 至多为 \(\rho\)。令 \(U\) 为未被右侧选对使用的总链权，并令

\[
V=\sum_{\text{右侧所选对 }\{u,v\}}\max(\lambda_u+\lambda_v-q,0)
\]

为所选对超过 \(q\) 的总超额，则

\[
qd=T-U-V+b,
\qquad U\ge Q_L,
\qquad V\ge0,\quad b\le\rho.
\]

左 Apéry 基点共有 \(p+h\) 个，故 \(D=p+h+d\)。代入式 (1)，恢复一般恒等式并分离所有左父对：

\[
\boxed{
W=RN+N_D-h(N_P+q)+Q_L
 +(U-Q_L)+V+(\rho-b).
}
\tag{4}
\]

最后三项均非负。因此不需要逐个分类 \(h\)，就有

\[
\boxed{W\ge RN+N_D-h(N_P+q)+Q_L.}
\tag{5}
\]

右侧虽然由全部左父对决定，却不依赖给右值选择哪一份表示；右侧选择只改变式 (4) 中剩余的非负项。

## 多重父对与取整补偿

对 \(u+v=z<c\)，基本取整关系给出

\[
\lambda_u+\lambda_v\ge q+\lambda_z-1.
\]

更精确地定义

\[
\eta_{u,v}=\lambda_u+\lambda_v-q-\lambda_z+1.
\]

则

\[
\eta_{u,v}\in\{0,1,2\};
\qquad \rho=0\ \Longrightarrow\ \eta_{u,v}\in\{1,2\}.
\tag{6}
\]

证明可写成两个零一误差。令

\[
\epsilon=\lambda_u+\lambda_v-\left\lceil\frac{2c-z}{m}\right\rceil\in\{0,1\},
\]

\[
\delta=\lambda_z-\left\lceil\frac{c-z-\rho}{m}\right\rceil\in\{0,1\}.
\]

由 \(c=qm-\rho\)，有 \(\eta=1+\epsilon-\delta\)；\(\rho=0\) 时 \(\delta=0\)。

记额外父对的最低容量与实际取整补偿为

\[
E_{\rm par}=\sum_{z\in Z}(r_z-1)(q+\lambda_z-1),
\qquad
H_{\rm round}=\sum_{z\in Z}\sum_{\operatorname{Par}(z)}\eta_{u,v}.
\tag{7}
\]

两者非负，并且精确有

\[
Q_L=h(q-1)+N_D+E_{\rm par}+H_{\rm round}.
\]

于是式 (4) 成为

\[
\boxed{
\begin{aligned}
W={}&(R-h)N_P+(R+2)N_D-h
  +E_{\rm par}+H_{\rm round}\\
 &+(U-Q_L)+V+(\rho-b).
\end{aligned}}
\tag{8}
\]

这说明额外父对和取整补偿确实能支付 \(R<h\) 时的部分缺额，而不是重复使用已经留给右值的对。可直接检验的充分条件为

\[
\boxed{
(h-R)N_P+h
\le (R+2)N_D+E_{\rm par}+H_{\rm round}.
}
\tag{9}
\]

删去两个额外非负项，还得到较简单的条件

\[
RN+2N_D\ge h(N_P+1).
\tag{10}
\]

特别地，\(N_D\ge h\) 使下列不限制 \(h\) 和 conductor 的区域成立：

\[
\boxed{
R\ge h\quad\Longrightarrow\quad
W\ge(R+1)h\ge0.
}
\tag{11}
\]

由于非普通情形有 \(|\operatorname{Ap}(S,m)\cap L|=p+h\)，式 (11) 的前提也等价于

\[
e\ge|\operatorname{Ap}(S,m)\cap L|.
\]

普通半群须按开头单独处理，不能将其 \(p=0\) 代入 \(p-1\) 或上述基点计数。

## 左链的全局可行性与生成元密度

还有一条只用实际加法与左链长度的限制：

\[
\boxed{h\ge2\quad\Longrightarrow\quad N\ge q+1,
\qquad n\ge2q+1.}
\tag{12}
\]

**证明。** 假设 \(N\le q\)。若一个左 Apéry 分解值有 \(z=u+v\)、\(u\ne v\)，则 \(u,v,z\) 是三个不同的非零左 Apéry 基点。所以

\[
N\ge\lambda_u+\lambda_v+\lambda_z
\ge q+2\lambda_z-1\ge q+1,
\]

矛盾。因此每个左分解值只能为 \(2a\)。此处 \(a\) 还必须 primitive：若 \(a=s+t\) 是正分解，则 \(2a=s+(s+2t)\) 又给出不相等的正端点，两者均由 Apéry 因子闭性处于左侧。

若存在两个不同的左平方 \(z_1=2a,z_2=2b\)，其根是两个不同 primitive，并且与两个 composite 基点互不相同。令 \(H=\lambda_{z_1}+\lambda_{z_2}\ge2\)，则

\[
2N\ge2(\lambda_a+\lambda_b)+2H
\ge2q+3H-2\ge2q+4,
\]

再度矛盾。因此 \(N\le q\) 强制 \(h\le1\)，其逆否命题即为式 (12)。证毕。

结合 [已独立证明的至多一个左分解元素定理](additive-cover-budget.md)，得到

\[
\boxed{e\ge\frac m2\quad\Longrightarrow\quad en\ge c.}
\tag{13}
\]

事实上，\(h\le1\) 使用所引用的全 conductor 结论；\(h\ge2\) 则直接由式 (12) 得

\[
W\ge e(2q+1)-qm+\rho
=(2e-m)q+e+\rho>0.
\tag{14}
\]

这条桥梁没有枚举 \(h=2,3,\ldots\) 的形状，也没有要求选出的 primitive 子集互素。它明确依赖已有 \(h\le1\) 定理，不将该依赖隐藏为一般 Wilf 的假设。

## 全部父对仍不保证非负

式 (5) 自身不是一般证明。利用 [上一批已经保存](additive-two-composite.md#固定核验与独立审查)、并可直接纸面核对的例子

\[
S=\langle7,8,13,19\rangle,
\qquad \operatorname{Ap}(S,7)=(0,8,16,24,32,19,13),
\]

有

\[
c=26,\quad q=4,\quad\rho=2,\quad p=e=4,\quad R=0,
\quad N_P=6,\quad N_D=3,\quad h=2.
\]

全部左父对恰为

\[
16=8+8\quad\text{权重 }6,
\qquad
24=8+16\quad\text{权重 }5.
\]

所以 \(Q_L=11\)，式 (5) 仅给

\[
RN+N_D-h(N_P+q)+Q_L=3-20+11=-6,
\]

而实际 \(W=26\)。如果右值 \(32\) 选择对 \(13+19\)，则 \(T=45,U=42,V=0,b=1\)。式 (4) 准确补回

\[
-6+(42-11)+(2-1)=26.
\]

因此，全部左父对仍可能遗漏大量其余未用对的容量；\(R<h\) 时不能仅凭式 (5) 宣称普遍非负。这个例子同时满足密度条件 (13)，说明两条桥梁可以互补，不能把一条的粗界失败当作另一条定理的失败。

## 证据与接续范围

本文的全部推导经过独立纸面子审，特别核对了 PP 对角、PD 角色、父对不重用、取整误差、普通半群及左 primitive 子集不互素的边界。上例沿用已有明确输入，只作纸面代入；本批数学程序执行次数为零。

接下来尚需控制的是 \(R<h\)、\(e<m/2\) 时，未用父对以外的容量如何被真实半群的加法关系强制保留。式 (8) 只是将这个缺口准确分离，尚未统一支付它。普通双缺口预算之外的附加 PF 树误差也没有在本文处理，一般 Wilf 猜想仍未解决。
