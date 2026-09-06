# 六生成元 primitive conductor 的严格 Wilf 界

记录日期：2026-09-07。本文完整重读 [探索入口](../ENTRY.md)，从第二十四、二十五批已冻结的右 primitive 结果继续。作者与唯一理论子任务全部采用纸面推导，数学程序执行次数为零，没有参数、同余或形状扫描，没有研究联网或 Git 操作。这项零程序记录只说明本路线，不代表负责人其他并行路线的计算用量。

设 \(T\) 为数值半群，\(m,c,e\) 分别为 multiplicity、conductor 和嵌入维数，\(P\) 为最小生成元集，记

\[
n=|T\cap[0,c)|,\qquad W=en-c,\qquad q=\lceil c/m\rceil,\qquad
R=|(P\setminus\{m\})\cap[c,c+m)|.
\]

**定理。** 若 \(e=6\)、\(c>m\)，且 conductor \(c\) 为 primitive，则

\[
\boxed{W=6n-c\ge1.}
\tag{1}
\]

这包括 strong 与非 strong conductor 删除的原半群。若另允许 \(c\le m\)，六生成元端点只能是普通半群 \(T=\{0\}\cup[6,\infty)\)，此时 \(m=c=6,n=1,W=0\)。因此，六生成元且 conductor 为 primitive 的半群中，普通半群是唯一零余量情形。

新证明使用四维下闭截面的边界质量及实际权重的整数单射性，将旧的 \(m\ge23,q\ge6\) 非正窗口整体排除。它不需要对 \(q=6,\ldots,10\) 逐层分类，不需要 strong 删除参数，也不依赖同批 [第六层实际左链](q-six-quartic-left.md) 的长证明。一般 Wilf 猜想、六生成元但 conductor 非 primitive 的全部情形仍未由本文解决。

## 已有输入与零值端点

本节明确列出旧输入，使新证明的依赖及 \(W=0\) 的适用性可逐项核对。

* [右轴余量](right-axis-surplus.md) 定理 1 给出：若 \(2R\ge e-2\)，则 \(W\ge |P\cap[c,qm)|\)。当 \(c>m\) 为 primitive 时，\(m\nmid c\)，故 \(c<qm\)，右侧至少为一。
* 同文定理 2 给出：对 \(e=6\)，若有右 primitive，且存在一份完整 canonical Apéry 截面，其所有次数至少四的点均为纯轴点，则 \(m>6\) 时 \(W\ge1\)。该定理允许任意三次层。
* [右 primitive 层数](right-primitive-layer.md) 定理 1、2 分别给出：\(e=6,m>6,R\ge1,q=4\) 时 \(W\ge1\)；\(e=6,m>6,R=1,q=5\) 时 \(W\ge1\)。其证明均是完整四轴影子与实际左链计数。

首先，\(m=e=6\) 时，\(0,m,\ldots,(q-1)m\) 均在 \([0,c)\) 内，故 \(n\ge q\)。primitive \(c>m\) 又使 \(c<qm\)，所以 \(W\ge qm-c\ge1\)。此后可以在反设 \(W\le0\) 下固定 \(m>6\)。

由第一项旧输入，反设迫使 \(R=1\)，唯一右 primitive 就是 \(c\)。第二项迫使每份完整 canonical 截面含一个混合四次点 \(\alpha\)：若先找到的是更高次混合点，取其混合四次除子即可。设其支持大小为 \(s\)、指数盒点数为 \(V=\prod_i(\alpha_i+1)\)，实际权为 \(x\)。有 \(4(m+1)\le x\le c+m-1\)，所以 \(q\ge4\)。

原模 \(m\) 的 Apéry 链长为 \(\ell(w)=\lceil(c-w)/m\rceil\)。盒内反射对 \(w,x-w\) 的链长和至少为 \(q-1\)，而端点 \(0,x\) 的链长和至少为 \(q\)。另有 \(4-s\) 个盒外左 primitive 单位点，每个贡献至少一条链，且原模标签全部不同。因此

\[
\boxed{
n\ge q+\frac{(V-2)(q-1)}2+4-s\ge4q-1.
}
\tag{2}
\]

最后一个不等式逐个覆盖混合四次类型 \(3+1,2+2,2+1+1,1+1+1+1\)；四个下界依次为 \(4q-1,(9q-3)/2,6q-4,8q-7\)，均在 \(q\ge4\) 时成立。由非正反设直接有

\[
\boxed{
qm\ge c\ge6n\ge24q-6,
\qquad m\ge24-\frac6q\ge22.5,
\qquad m\ge23.
}
\tag{3}
\]

这一步使用 \(W\le0\)，没有把只针对负例的严格密度结论用于零值。最后由第三项旧输入排除 \(q=4,5\)，得到新证明所需的全部窗口：

\[
\boxed{
e=6,\ c>m\text{ 为 primitive},\ W\le0
\quad\Longrightarrow\quad
R=1,\ m\ge23,\ q\ge6.
}
\tag{4}
\]

这也是 [旧窗口](right-primitive-layer.md) 式 (3) 的一部分。本证明不使用其中的 \(q\le10\)、非 strong 预算或删顶高度界。

## 固定四维实际截面

在五个非 multiplicity primitive 上，对每个 Apéry 值取字典序最小分解，得到完整 canonical 集 \(B\subseteq\mathbb N^5\)。每个分解集合有限。若一个已选分解的除子不是其实际值的字典序最小分解，用更小分解替换该除子就会使原分解更小；因此 \(B\) 下闭。除子的值也属于 Apéry 集，否则减去 \(m\) 后仍在 \(T\)，从而原值减去 \(m\) 也在 \(T\)，矛盾。

由构造，实际权重和原模 \(m\) 的标签在 \(B\) 上均单射，且

\[
\operatorname{wt}(B)=\operatorname{Ap}(T,m),\qquad
|B|=m,\qquad
M=\max\operatorname{Ap}(T,m)=c+m-1.
\]

primitive \(c\) 只能以自身单位点出现：它再加任一非 multiplicity primitive 后至少为 \(c+m+1>M\)。剥离这一孤立单位及其坐标，得到

\[
\boxed{
C\subseteq\mathbb N^4,\qquad N=|C|=m-1,\qquad
\operatorname{wt}(y)=\sum_{i=1}^4 a_i y_i,\qquad a_i\ge m+1.
}
\tag{5}
\]

\(C\) 仍下闭，实际值是 \(\operatorname{Ap}(T,m)\setminus\{c\}\)。因 \(m>1\)，被剥离的 \(c\) 不是 \(M\)，所以剩余真实最大值仍准确等于 \(M\)。这里始终保留原来的 \(m\)；\(C\) 不被看成模 \(m-1\) 的 Apéry 集。

由于 \(M\le qm+m-1\)，而 \((q+1)(m+1)>qm+m-1\)，每点总次数满足

\[
\boxed{|y|\le q\qquad(y\in C).}
\tag{6}
\]

以下新计数仅使用式 (5)–(6) 及实际整数权重单射性。

## 边界质量及一阶矩

对每个 \(y\in C\)，定义所有缺失上升边的总权

\[
\boxed{
b(y)=\sum_{\substack{1\le i\le4\\y+e_i\notin C}}(y_i+1).
}
\tag{7}
\]

全部上升边 \(y\to y+e_i\) 赋权 \(y_i+1\)。每个点的总出权为 \(|y|+4\)，每个非零点的内部总入权为 \(|y|\)。下闭性保证所有内部前驱均在 \(C\)，故边界质量为

\[
\boxed{
E:=\sum_{y\in C}b(y)
=\sum_{y\in C}(|y|+4)-\sum_{y\in C}|y|
=4N.
}
\tag{8}
\]

再按起点实际权重对同一组边求一阶矩。一个终点 \(x\) 的内部入边在起点处的加权总和为

\[
\sum_i x_i\bigl(\operatorname{wt}(x)-a_i\bigr)
=(|x|-1)\operatorname{wt}(x).
\]

因此，记 \(\Sigma_C=\sum_{y\in C}\operatorname{wt}(y)\)，有

\[
\boxed{
\sum_{y\in C}b(y)\operatorname{wt}(y)
=\sum_{y\in C}(|y|+4)\operatorname{wt}(y)
-\sum_{y\in C}(|y|-1)\operatorname{wt}(y)
=5\Sigma_C.
}
\tag{9}
\]

定义四维真实亏损

\[
\boxed{
D_C=4NM-5\Sigma_C
=\sum_{y\in C}b(y)\bigl(M-\operatorname{wt}(y)\bigr).
}
\tag{10}
\]

式 (10) 中每个权差均为非负整数，且不同点的权差互异。与此同时，由式 (6)–(7)，每个整数位置能够承载的边界质量至多为

\[
\boxed{0\le b(y)\le |y|+4\le q+4.}
\tag{11}
\]

互异的是位置 \(M-\operatorname{wt}(y)\)，同一点的边界质量可以大于一。下一节准确保留这个容量。

## 整数位置的容量界

设正整数容量为 \(B_0\)，非负整数位置 \(j=0,1,2,\ldots\) 各自承载非负整数质量 \(p_j\le B_0\)，有限总质量为 \(E\)。写

\[
E=B_0\ell+r,\qquad 0\le r<B_0.
\]

若较低位置未填满而较高位置仍有质量，将一单位下移会降低加权位置和。因此最小值先填满 \(0,\ldots,\ell-1\)，再把剩余 \(r\) 单位放在 \(\ell\)，从而

\[
\boxed{
\begin{aligned}
\sum_{j\ge0}j p_j
&\ge \frac{B_0\ell(\ell-1)}2+r\ell\\
&=\frac{E(E-B_0)}{2B_0}
 +\frac{r(B_0-r)}{2B_0}
\ge\frac{E(E-B_0)}{2B_0}.
\end{aligned}
}
\tag{12}
\]

对式 (10) 取 \(B_0=q+4,E=4(m-1)\)。实际缺失的整数位置只会使最小值更大，故

\[
\boxed{
D_C\ge
\frac{2(m-1)(4m-q-8)}{q+4}.
}
\tag{13}
\]

这是本证明的新下界。它不把权差压成实数均值，也没有假定每个整数位置都实际出现。

## 原 Apéry 和式给出的准确上界

为固定常数，直接从原模链长重建 Selmer 和式。以 \([z]_m\in\{0,\ldots,m-1\}\) 表示最小非负余数，对原 Apéry 值 \(w\) 有

\[
m\left\lceil\frac{c-w}{m}\right\rceil
=c-w+[w-c]_m.
\]

原 Apéry 链恰好分割全部左元素，所以 \(n=\sum_{w\in\operatorname{Ap}(T,m)}\lceil(c-w)/m\rceil\)。原 Apéry 值模 \(m\) 各异，所以全部余数和为 \(m(m-1)/2\)。求和后得到

\[
\boxed{
\sum_{w\in\operatorname{Ap}(T,m)}w
=m(c-n)+\frac{m(m-1)}2,
\qquad
\Sigma_C=(m-1)c-mn+\frac{m(m-1)}2.
}
\tag{14}
\]

式 (14) 中最后的余数和必须保留；这里只从原 Apéry 集删掉实际值 \(c\)。代入 \(N=m-1,M=c+m-1\) 及 \(W=6n-c\)，式 (10) 给准确恒等式

\[
\boxed{
6D_C=5mW-(m-6)c+9m^2-33m+24.
}
\tag{15}
\]

现在使用反设及式 (4)：\(W\le0,m\ge23,q\ge6\)。写

\[
c=(q-1)m+\delta.
\]

primitive \(c>m\) 排除 \(\delta=m\)；\(\delta=1\) 则使 Frobenius 数 \(c-1=(q-1)m\in T\)，也不可能。因此

\[
\boxed{2\le\delta\le m-1.}
\tag{16}
\]

由于 \(m-6>0\)，把 \(W\le0\) 及 \(c\ge(q-1)m+2\) 代入式 (15)，得到

\[
\boxed{
6D_C\le (10-q)m^2+(6q-41)m+36.
}
\tag{17}
\]

这一步仍包括 \(W=0\)。

## 两界冲突

式 (13) 与式 (17) 要求

\[
\frac{12(m-1)(4m-q-8)}{q+4}
\le (10-q)m^2+(6q-41)m+36.
\]

左侧减右侧并乘正数 \(q+4\)，得到

\[
\boxed{
F(m,q)=(q-2)(q-4)m^2-(6q^2-5q-20)m-24(q+2)\le0.
}
\tag{18}
\]

然而，对 \(m=23+u,q=6+v\)，其中 \(u,v\ge0\)，直接展开为

\[
\boxed{
\begin{aligned}
F(23+u,6+v)
={}&222+202u+8u^2\\
&+v(1609+209u+6u^2)\\
&+v^2(391+40u+u^2)>0.
\end{aligned}
}
\tag{19}
\]

所有系数均非负，常数项严格为正。式 (18) 与式 (19) 矛盾，故非正反设不存在。\(W\) 为整数，定理 (1) 得证。

## 普通端点与删除费用

对六生成元数值半群，\(c=0\) 不可能，因为此时 \(T=\mathbb N\)、\(e=1\)。若 \(0<c\le m\)，定义要求 \(c\in T\)，multiplicity 的最小性给 \(c\ge m\)，所以 \(c=m\)。此时 \(T=\{0\}\cup[m,\infty)\)，最小生成元恰为 \(m,m+1,\ldots,2m-1\)，故 \(e=m=6\)、\(n=1\)、\(W=0\)。这证明开头关于唯一零端点的陈述。

为准确区分结论，若 \(c>m\) 为 primitive，令

\[
S=T\setminus\{c\},\qquad H=\langle P(T)\setminus\{c\}\rangle.
\]

\(S\) 是仅删去一个元素的子半群，\(H\) 是删去一个生成元后的核心半群，strong 情形下二者不同。由 [已有准确删除公式](right-primitive-layer.md)，

\[
\boxed{
\begin{array}{c|c|c}
\text{删除类型}&W(S)&\text{由式 (1) 推得}\\ \hline
\text{strong}&W(T)-1&W(S)\ge0\\
\text{非 strong}&W(T)-n-1&W(S)\ge-n
\end{array}
}
\tag{20}
\]

原半群的严格正余量只在 strong 分支直接支付这一步删除。本文没有据此证明非 strong 子半群的 Wilf 界，没有使用 \(W(H)\ge0\)，也没有把一般五生成元 Wilf 作为输入。

## 证据与适用范围

整数位置容量机制由本路线唯一理论子任务提出；作者与负责人分别独立重建边界质量、加权一阶矩、原 Apéry 余数和及最终多项式。完整新证明只依赖本稿式 (4) 列明的旧严格定理与盒计数，没有使用新增数学计算证书。

作者完整自读与唯一子任务的全文构造复核均已通过；该子任务参与推导。其后，未参与推导、写作及构造复核的审查者已完成 [独立全文终审](review-six-generator-primitive-conductor.md)，全部二十式通过（PASS），无必要数学修订。主文件转录由负责人安排。

结论是全部六生成元 primitive conductor 的严格不等式及其普通零端点。此前针对该条件的 \(q=6,\ldots,10\)、strong 与非 strong 剩余窗口全部被式 (13)–(19) 排除；这不构成一般 Wilf 猜想的完整证明。
