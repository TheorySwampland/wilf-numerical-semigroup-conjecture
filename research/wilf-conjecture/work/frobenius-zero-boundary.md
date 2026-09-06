# Frobenius 零余量边界

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，独立研究 [变形预算](deformation-budget.md) 中仍未排除的零余量祖先：其 conductor 是 primitive，删除该点后嵌入维数不变，却使 Wilf 余量从零降到负一。本稿没有假设 Wilf 等号半群已经分类。

新的主要结论是：**最大 Apéry 元为 primitive 时，全部 \(e\le4\) 半群满足 Wilf。** 由此得到更宽的严格结论：**\(e\le4\) 且 conductor \(c>m\) 为 primitive 时，\(W\ge1\)。** 因而上述零余量祖先在 \(e\le4\) 中不存在。对任意 \(e=5\)、最大 Apéry 元为 primitive 的潜在反例，又得到 \(m\ge16\)、\(n<m\)、\(2m<c\le5m-3\)。相应的强零祖先只剩 \(2m<c(T)<5m\)，这些层数尚未全部排除。

证明先建立一个浅层严格界，再从完整 Apéry 下闭集中剥离最大 primitive 的孤立单位点，使用剩余集合的加权平均。截断后的集合只作组合计数，始终保留原模数 \(m\)，没有把 \(m-1\) 个点宣称为新半群的 Apéry 集。

本批数学程序执行次数为零，没有参数扫描、研究联网、Git 操作或旧稿修改。

## 记号与浅层严格界

对数值半群 \(S\ne\mathbb N\)，记

\[
m=m(S),\qquad e=e(S),\qquad c=c(S),\qquad
g=g(S),\qquad n=c-g,\qquad W=en-c.
\]

普通半群 \(c=m\) 与 \(\mathbb N\) 都有 \(W=0\)。下面先处理 \(m<c\le2m\)。

**引理 1。** 若 \(m<c\le2m\)，则

\[
\boxed{W\ge(n-1)(2m-c)\ge0.}
\tag{1}
\]

特别地，\(m<c<2m\) 时 \(W>0\)。

**证明。** 令

\[
h=c-m,\qquad \ell=n-1,\qquad
A=S\cap[m,c),\qquad |A|=\ell\ge1,
\]

\[
D=|(A+A)\cap[c,c+m)|,\qquad
B=\frac{\ell(\ell+1)}2.
\]

全部左正元素都小于 \(2m\)，所以都是 primitive。右窗口 \([c,c+m)\) 内的非 primitive 恰是 \(A+A\) 的和值：一份分解的任何端点若已经不小于 \(c\)，总和至少为 \(c+m\)，越过窗口。全部生成元又都小于 \(c+m\)，故

\[
e=\ell+m-D.
\]

允许无序对角对的总数为 \(B\)，而上述和值只能落在长度为 \(h\) 的区间 \([2m,2m+h)\)，所以

\[
D\le\min(h,B).
\tag{2}
\]

代入 \(n=\ell+1,c=m+h\)，准确得到

\[
W-\ell(m-h)
=\ell(\ell+1)+(\ell-1)h-(\ell+1)D.
\]

若 \(h\le B\)，右边至少为 \(2(B-h)\)；若 \(h\ge B\)，右边至少为 \((\ell-1)(h-B)\)。两者均非负，得到式 (1)。严格性来自 \(\ell\ge1\)。证毕。

## 最大 primitive 的孤立坐标

令

\[
\mathcal A=\operatorname{Ap}(S,m),\qquad
M=\max\mathcal A=c+m-1.
\]

假定 \(M\) 是 primitive。对各 Apéry 值，在非 \(m\) primitive 中选择同一单项式序下的最小表达，得到下闭集 \(\mathcal B\subseteq\mathbb N^{e-1}\)。下闭性来自替换前驱表达：若某个前驱有更小表达，把它代回原表达会违反最小性。

对应 \(M\) 的坐标只出现一次，即其单位向量。任何再含一个正因子的表达都大于 \(M\)，而 \(M\) 本身不能分解。因此去掉该单位点后，剩下

\[
C\subseteq\mathbb N^{e-2},\qquad |C|=m-1,
\qquad \max_{a\in C}\operatorname{wt}(a)\le M-1.
\tag{3}
\]

\(C\) 包含其全部单位向量，权重是其余非 \(m\) primitive 的实际整数值。原 Apéry 余数仍在 \(\mathbb Z/m\mathbb Z\) 中；此处不需要它们在另一个群中构成完整代表。

**引理 2。** 对任意有限下闭集 \(C\subseteq\mathbb N^d\)，任意正线性权重及其最大值 \(M_0\)，有

\[
(d+1)\sum_{a\in C}\operatorname{wt}(a)
\le d|C|M_0.
\tag{4}
\]

**证明。** 令 \(t_i(a)\) 为包含 \(a\) 的第 \(i\) 个坐标纤维的顶端。对一条从零到高度 \(h\) 的纤维，顶端与各点的距离总和等于各点的第 \(i\) 坐标总和。逐纤维相加后，

\[
\sum_{i=1}^d\sum_{a\in C}\operatorname{wt}(t_i(a))
=(d+1)\sum_{a\in C}\operatorname{wt}(a).
\]

左边每一项都不超过 \(M_0\)，即得式 (4)。证毕。

**定理 3。** 若 \(M=c+m-1\) 是 primitive 且 \(e\ge3\)，则

\[
\boxed{
W\ge
\frac{(m-e)c-\frac12e(e-3)(m-1)(m-2)}
{(e-1)m}.
}
\tag{5}
\]

**证明。** 对式 (3) 使用引理 2，得到

\[
\sum_{w\in\mathcal A}w
\le M+\frac{e-2}{e-1}(m-1)(M-1).
\]

各剩余类的缺口链直接给出

\[
g=\frac1m\sum_{w\in\mathcal A}w-\frac{m-1}{2},
\qquad
W=(e-1)c+\frac{e(m-1)}2-\frac em\sum_{w\in\mathcal A}w.
\]

代入前一不等式与 \(M=c+m-1\)，整理即为式 (5)。这一步始终使用原半群的 \(m\) 个 Apéry 值。证毕。

一个方便的等价形式是：若此类半群有 \(W=-k<0\)，则整数 \(k\ge1\) 必须满足

\[
\boxed{
(m-e)c+(e-1)mk
\le\frac{e(e-3)}2(m-1)(m-2).
}
\tag{6}
\]

## 全部四维以下的排除

**定理 4。** 若最大 Apéry 元为 primitive 且 \(e\le4\)，则 \(W\ge0\)。

**证明。** 先处理 \(e=m\)。左侧至少包含全部小于 \(c\) 的 \(m\) 倍数，故

\[
n\ge\left\lceil\frac cm\right\rceil,
\qquad mn-c\ge0.
\]

若 \(e=2\)，式 (3) 的剩余下闭集在零维中，只有原点，所以 \(m-1=1\)，已经落入 \(m=e=2\)。若 \(e=3,m>3\)，式 (5) 直接给出 \(W\ge(m-3)c/(2m)>0\)。

最后设 \(e=4,m>4\)。反设 \(W=-k<0\)。式 (6) 给出

\[
(m-4)c+3mk\le2(m-1)(m-2),
\]

也就是

\[
\boxed{
c\le2m-1-\frac{3m(k-1)}{m-4}<2m.
}
\tag{7}
\]

普通半群没有负余量，因此此时必有 \(m<c<2m\)，与引理 1 矛盾。证毕。

这项结论只要求最大 Apéry 元是一个 primitive，不限制其余 Apéry 表达的次数、conductor 或 genus。证明也未把一般 \(e=4\) 的 Wilf 不等式作为前提。

## conductor 为 primitive 时的严格余量

现在改用 \(T\) 表示原半群，令

\[
x=c(T)>m,\qquad x\in P(T),\qquad S=T\setminus\{x\}.
\]

删除 primitive 保持加法闭包。显然 \(m(S)=m(T)\)、\(c(S)=x+1\)、\(n(S)=n(T)\)。唯一可能新生的 primitive 是 \(x+m\)：任何新 primitive 都必须在旧半群中通过 \(x\) 分解，因而至少为 \(x+m\)；更大的值仍可减去 \(m\)，得到删除后保留的正元素。

若 \(x+m\) 新生，称本次删除为 strong；此时 \(e(S)=e(T)\)，且

\[
\max\operatorname{Ap}(S,m)=x+m\in P(S).
\]

否则 \(e(S)=e(T)-1\)。两种情况的准确余量差为

\[
\boxed{
W(T)=
\begin{cases}
W(S)+1,&\text{strong},\\
W(S)+n(T)+1,&\text{没有新生 primitive}.
\end{cases}
}
\tag{8}
\]

**推论 5。** 若 \(e(T)\le4\) 且 \(c(T)>m\) 是 primitive，则

\[
\boxed{W(T)\ge1.}
\tag{9}
\]

strong 情形由定理 4 与式 (8) 直接得到。另一个情形的子半群有 \(e(S)\le3\)，使用本单元此前的 [独立低维证明](modular-proof.md)，实际上得到 \(W(T)\ge n(T)+1\)。这个依赖只是已证明的 \(e\le3\) Wilf 定理，不涉及 \(W=0\) 的分类。

常数一不能提高。对 \(m\ge3,Q\ge2\)，取

\[
T_{m,Q}
=\{0,m,2m,\ldots,(Q-1)m\}\cup[Qm-1,\infty).
\tag{10}
\]

其 conductor 确为 \(Qm-1\)，因为前一整数 \(Qm-2\) 不是 \(m\) 倍数。全部非零 Apéry 值都位于右窗口，且不能由两个正元素分解，所以 \(e=m,n=Q,W=1\)。conductor 是 primitive，删去它后得到 \(\{0,m,\ldots,(Q-1)m\}\cup[Qm,\infty)\)，其新最大 Apéry 值仍是 primitive，余量为零。取 \(m=3\) 或 \(m=4\)，即在推论 5 的范围内达到等号，conductor 无界。

## 一般零祖先的剩余窗口

假定仍有目标中的 strong 零祖先 \(T\)，写

\[
e=e(T),\qquad n=n(T),\qquad x=c(T)=en,
\qquad W(T)=0.
\]

则 \(S=T\setminus\{x\}\) 有 \(e(S)=e\)、\(n(S)=n\)、\(c(S)=x+1\)、\(W(S)=-1\)，最大 Apéry 元 \(x+m\) 是 primitive。由定理 4，必须 \(e\ge5\)，而 \(e=m\) 已经排除，所以 \(m>e\)。

引理 1 排除 \(m<x<2m\)，而 \(x=2m\) 不是 primitive。因此 \(x>2m\)。对 \(S\) 使用式 (6)，得到

\[
(m-e)(x+1)+(e-1)m
\le\frac{e(e-3)}2(m-1)(m-2).
\]

代入 \(x=en\)，等价于

\[
\boxed{
2(m-e)n
\le(m-1)\bigl[(e-3)m-2(e-2)\bigr].
}
\tag{11}
\]

这个必要窗口已不含未知的最大总次数。它仍随 \(e,m\) 改变，不能据此宣布一般反例已排除。

### 五维的八单位门槛

本小节进一步使用两项本单元已有结果：[全部 \(e\ge m/3\) 的 Wilf 定理](low-density-structure.md)，以及 [非单纯形的锐纤维亏损界](deformation-sharpness.md)。前面的定理 4 不依赖这两项。

此处可处理更一般的对象：设任意半群 \(S\) 有 \(e=5\)、最大 Apéry 元 \(M\) 为 primitive，且 \(W=-k<0\)、\(k\ge1\)。密度定理迫使 \(m\ge16\)。剥离后的三维下闭集 \(C\) 有 \(m-1\) 个点，其真实最大权重记为 \(M_0\le M-1\)，不能假定这里一定取等。

由 \(c=5n+k\) 与 Selmer 公式，

\[
\sum_{a\in C}\operatorname{wt}(a)
=(4m-5)n+(m-1)k+\frac{(m-1)(m-2)}2.
\]

定义使用上界 \(M-1\) 的亏损量

\[
\boxed{
D^*:=3(m-1)(M-1)-4\sum_{a\in C}\operatorname{wt}(a)
=(m-1)(m-2)-(m-5)n-(m-1)k.
}
\tag{12}
\]

若真实纤维亏损为 \(D_C=3(m-1)M_0-4\sum_C\operatorname{wt}\)，则

\[
D^*=D_C+3(m-1)(M-1-M_0)\ge D_C.
\]

若 \(C\) 不是完整总次数单纯形，已有锐界的全部假设成立：\(C\) 是含三个单位向量的有限下闭集，权重严格为正。因此 \(D_C\ge\Lambda/2\ge(m+1)/2>8\)，其中 \(\Lambda\) 为三个非 \(m\) primitive 权重的最大值。若 \(C=\Delta_h^3\)，其真实最大值为 \(h\Lambda\)，直接求和则有

\[
D_C=h(m-1)\sum_{i=1}^3(\Lambda-\lambda_i)
\ge3(m-1)>8,
\]

因为 \(h\ge1\)，三个 primitive 权重是互异整数。两种形状都得到

\[
\boxed{D^*>8.}
\tag{13}
\]

现在若 \(n\ge m,k\ge2\)，式 (12) 给出 \(D^*\le4\)；若 \(n\ge m+1,k=1\)，则 \(D^*\le8\)。仅余 \(n=m,k=1\)，但这时 \(F=c-1=5m\) 是 \(S\) 的元素，也不可能。因此一切此类负例都满足 \(n\le m-1\)。

再将式 (12) 改写为

\[
0<D^*=4mn+(m-1)(m-2-c)
\le(m-1)(5m-2-c).
\]

右侧括号是正整数，故 \(c\le5m-3\)。引理 1 排除另一端，最终得到

\[
\boxed{
e=5,\ M\in P,\ W<0
\quad\Longrightarrow\quad
m\ge16,\ n\le m-1,\ 2m<c\le5m-3.
}
\tag{14}
\]

这并不限于从零祖先删除 conductor 得到的半群。回到目标 \(T\) 时，其负子半群 \(S\) 满足式 (14)，且 \(c(S)=c(T)+1\)、\(n(S)=n(T)\)。结合 \(c(T)\) 为 primitive，仍有 \(2m<c(T)<5m\)。\(c(T)\) 不是 \(m\) 的倍数，因此 \(T,S\) 的 \(\lceil c/m\rceil\) 相同，均只可能为 \(3,4,5\)。本稿没有排除这些层数中的全部实际半群。

## 单一 Apéry 列的多步结构

这里保留一个不同机制的精确描述。继续设 \(x=c(T)>m\) 为 strong primitive，并令

\[
H=\langle P(T)\setminus\{x\}\rangle,\qquad e=e(T)\ge3.
\]

除 \(x\) 的剩余类外，原 \(T\) 的每个 Apéry 代表都属于 \(H\)：这些值不超过 \(x+m-1\)，任何含 \(x\) 的非单项表达却至少为 \(x+m\)。因此 \(H\) 的剩余类包含至少 \(m-1\) 个元素。若 \(\gcd(P(T)\setminus\{x\})>1\)，它们只能位于 \(\mathbb Z/m\mathbb Z\) 的一个至多有 \(m/2\) 个元素的真子群中，矛盾。这里 \(m\ge3\)，故 \(H\) 确实仍为数值半群。

它只有一个 Apéry 代表发生变化，记为

\[
b=x+\tau m,\qquad \tau\ge2.
\tag{15}
\]

\(\tau\ge2\) 正是 \(x+m\) 不由其余旧生成元生成的 strong 条件。其余 \(m-1\) 个代表保持原值，所以

\[
\boxed{
e(H)=e-1,\quad
c(H)=x+(\tau-1)m+1,\quad
g(H)=g(T)+\tau,\quad
n(H)=n(T)+(\tau-1)(m-1).
}
\tag{16}
\]

对 \(1\le j<\tau\)，令 \(S_j=\langle H,x+jm\rangle\)。新生成元大于所有其他 Apéry 代表，因此它只降低上述一个剩余类的基点，不能降低其他类，也不会使任何旧 primitive 失效。准确有

\[
e(S_j)=e,\qquad
c(S_j)=x+(j-1)m+1,\qquad
n(S_j)=n(T)+(j-1)(m-1).
\]

在假定的 \(W(T)=0\) 边界上，

\[
\boxed{
W(S_j)=-1+(j-1)\bigl[(e-1)m-e\bigr],
\qquad 1\le j<\tau.
}
\tag{17}
\]

第一个中间点正是负子半群 \(S_1=T\setminus\{x\}\)；若后续同维数中间点存在，则 \(e,m\ge3\) 使它们的余量严格为正。最后删去该列的整个新生成元，进入嵌入维数更低的 \(H\)，又有

\[
\boxed{
W(H)=(\tau-1)\bigl[(e-2)m-e+1\bigr]-n(T)-1.
}
\tag{18}
\]

这是单列多步变化的精确不变量，没有给出式 (18) 的一般符号。特别地，\(H\) 的 genus 比 \(T\) 更大，不能仅凭 genus 最小性断言 \(H\) 已满足 Wilf。式 (17) 也说明：更高的同维数中间点有正余量，并不能排除第一个中间点为负；不能把这条多步路径视为单调归纳。

## 证据与未决点

浅层严格界、孤立最大 primitive 的弱平均、一般式 (5) 以及四维排除先由本路线独立推导，再交独立理论子路线逐式对抗复核。五维的八单位门槛由两条路线分别重建 Selmer 和亏损量，明确区分真实最大值与上界，并检查引用锐界的全部前提；完整单纯形另作显式求和。单列结构先由子路线提出，本路线重建其 gcd、唯一变化列、全部中间半群及两个端点。参与推导的交叉核验与后续未参与推导者的全文审查区分记录。

本稿没有数学程序、扫描或计算输出；全部无限族和参数公式都由正文证明。新结论解决的是最大 Apéry primitive 的 \(e\le4\) 区域及相应 conductor 零边界。一般 \(e\ge5\) 的强零祖先仍未全部排除；\(e=5\) 虽只剩三个层数，也仍需要额外的真实加法约束。单列末端与多步正余量尚未提供所需支付。一般 Wilf 猜想保持未解决。
