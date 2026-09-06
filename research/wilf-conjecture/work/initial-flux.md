# 初始通量的排序约束

初始量 \(\mu_H=A_H(c_H)+c_H-2g_H\) 在真实默认升序下的一般符号仍未判定。本批得到一个真实无限族，其初始量恒为六、conductor 无界；又证明同一组真实高维半群可以在合法辅助次序下具有负初始量，而在默认升序下具有正初始量。两者分别限制了可期待的余量和可放松的次序条件。

此外，最大 primitive 不低于 conductor 时，初始量与此前最大模数候选之间有精确比较式。一个只使用后缀子幺半群成员关系的充分条件，则明确保留了默认升序的作用。这些结果没有证明一般 \(\mu_H\ge0\)，也没有找到真实默认负例或解决一般 Wilf 猜想。

本批完整重读 `ENTRY.md`，未检索网络文献。无限族及其全部默认后继已由独立纸面任务和子审逐项复核；固定核验只使用文末预先选定的两个端点例。[独立审稿](review-initial-flux.md) 已全文核对正文、脚本及冻结记录，并另证互补缺口的 Apéry 分组、一个具体注入的碰撞及重数三的非负结论。

## 初始量与完整分解约束

设 \(H\ne\mathbb N\) 的全部 primitive 为

\[
m=h_1<h_2<\cdots<h_e=q,
\qquad c=c(H),\quad g=g(H),
\qquad L=H\cap[0,c),\quad N=|L|=c-g.
\]

\(H=\mathbb N\) 时只有 primitive 一，直接有 \(c=g=A_H(c)=\mu_H=0\)，以下讨论不需要用这一退化情形作任何除法或缺口反射。

对每个 \(w\in H\)，使用全部这些坐标，令 \(\sigma(w)\) 为升序 lex 最小分解。记其无限下闭截面为 \(B_\infty\)。沿用 [ascending-renewal.md](ascending-renewal.md) 的完整窗口通量，

\[
A_H(c)=\sum_{i=1}^e\sum_{v=0}^{h_i-1}\sigma_i(c+v),
\qquad \mu_H=A_H(c)+c-2g.
\tag{1}
\]

对 \(x\in B_\infty\)，定义被 canonical 规则排除的后继容量

\[
b_\infty(x)=\sum_{i:x+e_i\notin B_\infty}(x_i+1),
\qquad
K=\sum_{w\in L}b_\infty(\sigma(w)).
\tag{2}
\]

这里的缺失是完整等权分解规则造成的，不是因为权重超过了 conductor。即使 \(w+h_i\ge c\)，只要 \(\sigma(w)+e_i\) 仍是该权重的 canonical 分解，该后继就不计入 \(K\)。

对低点集的全部坐标方向作有限散度求和，每个点的全部潜在出边容量与入边容量之差为 \(e\)。删去的出边给出 \(K\)，而保留的跨 conductor 出边恰给出式 (1)。因此

\[
\boxed{
A_H(c)=eN-K,
\qquad
\mu_H=W(H)+2N-K,
\qquad W(H)=eN-c.
}
\tag{3}
\]

更具体地，低点的潜在出边容量总和为 \(eN+\sum_{w\in L}|\sigma(w)|\)。canonical 前驱性质保证所有入边均来自低点，其容量总和为 \(\sum_{w\in L}|\sigma(w)|\)；内部边相消后正好留下式 (3)。这个恒等式对任何固定相容单项式序都成立，尚未使用升序的特殊性。

所以当前需要的精确不等式是 \(K\le W(H)+2N\)。不能把它简化成 \(K\le2N\)，也不能预先把待证的 \(W(H)\ge0\) 当作已经拥有的预算。

## 初始量恒为六的真实族

对每个整数 \(m\ge5\)，令

\[
u=m+1,
\qquad \nu_r=2m+r\quad(3\le r\le m-1),
\qquad
H_m=\langle m,u,\nu_3,\ldots,\nu_{m-1}\rangle.
\tag{4}
\]

全部显示的生成元都是 primitive。\(m,u<2m\) 无法分解；每个 \(\nu_r<3m\) 若能分解，只能是两个 \(m,u\) 的和，但这些和只有 \(2m,2m+1,2m+2\)，都不等于 \(\nu_r\)。

同一个低权重分类给出真实最小模数 Apéry 集

\[
\operatorname{Ap}(H_m,m)
=\{0,u,2u,\nu_3,\ldots,\nu_{m-1}\}.
\tag{5}
\]

这些是全部 \(m\) 个剩余类的最小代表：在 \(3m\) 以下，除单个显示的生成元外，只能使用两个 \(m,u\)，或者仍含 \(m\) 的相应平移。因此

\[
\begin{gathered}
e=m-1,\qquad q=3m-1,\qquad c=2m,\\
L=\{0,m,u\},\qquad N=3,\qquad g=2m-3,
\qquad W(H_m)=m-3.
\end{gathered}
\tag{6}
\]

现在逐项确定式 (2)，始终使用完整生成元升序 \((m,u,\nu_3,\ldots,\nu_{m-1})\)。

在 \(0\) 处，所有单位向量都是 primitive 的唯一分解，所以没有被排除的后继。在 \(m\) 处，\(2m\)、\(m+u\) 的显示分解均唯一；但对每个 \(\nu_r\)，

\[
m+\nu_3=3u,
\qquad
m+\nu_r=u+\nu_{r-1}\quad(r\ge4).
\tag{7}
\]

右侧的 \(m\) 指数为零，严格优于左侧的指数一。因此每个 \(\nu_r\) 方向都被排除，容量均为一，共有 \(m-3\) 项。

在 \(u\) 处，\(u+m\)、\(2u\) 的显示分解仍唯一。对 \(u+\nu_r\)，显示分解已经有零 \(m\) 指数，而且是唯一的零 \(m\) 分解：其权重满足

\[
3u<u+\nu_r\le4m<4u,
\]

所以不可能是纯 \(u\) 倍数；两个 \(\nu\) 至少为 \(4m+6\)，一个 \(\nu\) 加两个 \(u\) 至少为 \(4m+5\)，也都过大。仅剩一个 \(u\) 加一个 \(\nu\)，权重又唯一确定其下标。因此这些后继全部 canonical。

这穷尽了 \(L\) 的所有后继，得到

\[
\boxed{
K=m-3=W(H_m),
\qquad A_{H_m}(c)=3(m-1)-(m-3)=2m=c,
\qquad \mu_{H_m}=6.
}
\tag{8}
\]

于是

\[
\frac{\mu_{H_m}}{c(H_m)}=\frac3m\longrightarrow0.
\tag{9}
\]

初始量自身保持为六，并不趋于零。这个族排除了对全部半群成立的正比例下界 \(\mu_H\ge\varepsilon c_H\)、\(\varepsilon>0\)。同时 \(N=3\) 固定，而 \(K=W=m-3\) 无界；当 \(m\ge10\) 时 \(K>2N\)。因此式 (3) 中的 Wilf 项不能直接省略。

## 最大 primitive 不低于 conductor 的精确比较

现在对任意非平凡 \(H\) 假设 \(q\ge c\)。令 \(U_q^{\rm asc}\) 表示 [generator-modulus.md](generator-modulus.md) 在模数 \(q\)、实际最大目标 \(c+q-1\) 上的默认收费。其有限 Apéry 正规形删除了 \(q\) 坐标，其他坐标仍升序排列。

记

\[
\varphi_c(w)=\sum_{i=1}^e\sigma_i(w)
\mathbf1_{\{w<c+h_i\}}.
\]

由于 \([c,c+q)\subseteq H\)，有精确分割

\[
[c,c+q)
=\bigl(\operatorname{Ap}(H,q)\cap[c,c+q)\bigr)
\;\dot\cup\;(q+L).
\tag{10}
\]

确实，在这个区间内，\(w\) 不属于 Apéry 集当且仅当 \(w-q\in H\)，而条件 \(q\ge c\) 保证相应权重全部落在 \(q+L\)。

Apéry 元素的分解不能含 \(q\)，所以完整默认分解正好等于删去 \(q\) 坐标后的默认分解。在 \(c\le w<c+q\) 上，模收费条件

\[
[w-c]_q<h_i
\]

恰是 \(w<c+h_i\)。至于 Apéry 元素 \(w<c\)，若第 \(i\) 个坐标出现，则 \(h_i\le w\)，而

\[
[w-c]_q=q+w-c\ge w\ge h_i,
\]

所以全部低点收费为零。因此

\[
\boxed{
A_H(c)=U_q^{\rm asc}+E_H,
\qquad
E_H=\sum_{t\in L}\varphi_c(q+t)
=\sum_{t\in L}\sum_i\sigma_i(q+t)
\mathbf1_{\{h_i>q+t-c\}}.
}
\tag{11}
\]

\(t=0\) 的分解就是单个 primitive \(q\)，其收费为一，因为 \(c>0\)。其余贡献非负，所以

\[
\boxed{
E_H\ge1,
\qquad
\mu_H=(U_q^{\rm asc}-g)+N+E_H
\ge(U_q^{\rm asc}-g)+N+1.
}
\tag{12}
\]

因此在 \(q\ge c\) 区域，负初始量已经强迫 \(H\) 本身违反默认最大模数候选。不能将此前辅助次序的负通量直接转交给真实默认初始量。

式 (12) 只使用总额 \(E_H\ge1\)。并不是每个 \(q+t\) 都必须收费：在已冻结的四进制族中，\(q+\mu_1=4\mu_d\) 的完整默认分解是 \(4\mu_d\)，其所有坐标均落在 conductor 窗口之外，贡献为零。

对式 (4) 的新族，三个额外点的真实默认分解则分别是

\[
q,\qquad q+m=4m-1=u+\nu_{m-2},
\qquad q+u=4m=u+q.
\tag{13}
\]

后两者的零 \(m\) 分解唯一，理由与式 (7) 后的分类相同；\(m\ge5\) 保证 \(\nu_{m-2}\) 已在生成元表中。三点都恰好只有一个 \(\nu\) 或 \(q\) 坐标收费，因此 \(E_{H_m}=3\)。由式 (8)、(11)，还得到

\[
\boxed{U_q^{\rm asc}(H_m)=2m-3=g(H_m).}
\tag{14}
\]

这是一族真实默认最大模数等号例，其初始通量仍有恒定正余量。

## 同一真实半群上的次序符号差异

这里仅调用已冻结的族和已证明的公式，不重新枚举该族。取 [conductor-flux.md](conductor-flux.md) 的三进制半群：对 \(d\ge11\)，令

\[
\begin{gathered}
B=\frac{3^{d-1}-1}{2},\qquad m=9B+10,
\qquad \lambda_i=14B+16+\frac{3^{i-1}-1}{2},\\
R=\{[\lambda\cdot x]_m:x\in\mathbb N^d,\ |x|\le3\},\\
H_d=\langle m,\lambda_1,\ldots,\lambda_d,
\ 4m+r\ (r\notin R)\rangle.
\end{gathered}
\tag{15}
\]

原构造已证明全部 primitive、真实且唯一的 \(\operatorname{Ap}(H_d,m)\) 分解，以及

\[
c=4m,\qquad q=5m-1\ge c,\qquad
N=4+3d+T_2,\qquad g=4m-N,
\qquad T_2=\binom{d+1}{2},\quad T_3=\binom{d+2}{3}.
\tag{16}
\]

给 \(m\) 坐标正辅助权重一，给其他坐标它们的实际生成元值，平局再用固定 lex。这是合法正权单项式序。对固定实际权重 \(w\)，其辅助成本是 \(w-(m-1)j\)，所以先最大化 \(m\) 指数；唯一的最小模数 Apéry 分解因此延伸为完整无限正规形。

原通量公式在这套辅助次序下给出

\[
A_{\rm aux}(c)=4m-\binom{d+1}{3}.
\]

故对应初始量为

\[
\boxed{
\mu_{\rm aux}
=2N-\binom{d+1}{3}
=\frac{-d^3+6d^2+43d+48}{6}.
}
\tag{17}
\]

\(d=11\) 时该值为 \(-14\)，之后严格下降，因为相邻差为 \((-d^2+3d+16)/2<0\)。因此全部 \(d\ge11\) 的辅助初始量都为负。

但在同一实际半群上，[ascending-modulus.md](ascending-modulus.md) 已证明真实默认升序满足

\[
U_q^{\rm asc}-g=4d+4T_2+2T_3-7>0.
\]

由式 (12)，其真实默认初始量满足

\[
\boxed{
\mu_{\rm asc}\ge7d+5T_2+2T_3-2>0.
}
\tag{18}
\]

所以符号确实依赖次序。真实 primitive、真实 conductor、全部等权关系与单项式序相容性，并不足以在任意次序下推出初始量非负；还必须使用默认升序的具体限制。这里的负值属于明确的辅助次序，不是本批所求的真实默认反例，也没有证明这种辅助次序可由任意坐标排列实现。

## 后缀成员关系强迫的收费

一个直接使用升序的有限充分条件如下。令 \(h_0=0\)，并记

\[
T_i=\langle h_i,h_{i+1},\ldots,h_e\rangle,
\qquad
\mathcal F(H)=
\sum_{i=1}^e
\sum_{\substack{c+h_{i-1}\le w<c+h_i\\w\in T_i}}
\left\lceil\frac wq\right\rceil.
\tag{19}
\]

不要求 \(T_i\) 余有限或 gcd 为一。在第 \(i\) 个半开窗口中，收费坐标恰为 \(i,\ldots,e\)。若 \(w\in T_i\)，已有一个前 \(i-1\) 个坐标全零的分解；升序 lex 最小性强迫真实默认分解也具有这个零前缀。它的全部坐标因此都收费，而每个生成元不超过 \(q\)，其长度至少为 \(\lceil w/q\rceil\)。各窗口互不相交，所以

\[
\boxed{
A_H(c)\ge\mathcal F(H),
\qquad
\mu_H\ge\mathcal F(H)+c-2g.
}
\tag{20}
\]

于是 \(\mathcal F(H)\ge2g-c\) 足以证明 \(\mu_H\ge0\)。这一条件只需要有限区间内的后缀成员证据，但尚未证明它总成立；不满足它也不意味着初始量为负。

式 (4) 的真实族已经给出该条件不必要的完整例子。第一窗口 \([2m,3m)\) 中的长度下界全部为一，贡献 \(m\)。第二窗口只有 \(3m\)，它不能由 \(u,\nu_r\) 表示；第三窗口 \([3m+1,4m+3)\) 高于全部单个 \(\nu\)，又低于两个 \(\nu\) 的最小值。余下第 \(\nu_r\) 个窗口只有 \(4m+r-1\)，仍高于单个 \(\nu\)、低于两个不小于 \(\nu_r\) 的生成元之和。因此

\[
\mathcal F(H_m)=m,
\qquad m\ge7\ \Longrightarrow\
\mathcal F(H_m)<2g-c=2m-6,
\quad\text{但}\quad \mu_{H_m}=6.
\]

第一窗口是 \([c,c+m)\)，其中全部整数都在 \(T_1=H\)。因此还有较粗的纯不变量条件

\[
A_H(c)\ge
\sum_{v=0}^{m-1}\left\lceil\frac{c+v}{q}\right\rceil
\ge m\left\lceil\frac cq\right\rceil.
\tag{21}
\]

例如，当 \(q<c\) 且 \(2m\ge2g-c\) 时，初始量必非负。后续窗口的成员证据可以继续加强这个条件，不能因为某个后缀存在未填满的剩余类而忽略整段窗口。

## 互补缺口与未闭合的条件

令 \(F=c-1\)、\(G=[0,c)\setminus H\)。反射 \(F-L\) 全部落在 \(G\)，否则会把 \(F\) 写成两个半群元素之和。因此

\[
\mathcal D_H
=\{x\in G:F-x\in G\}
=G\setminus(F-L),
\qquad
|\mathcal D_H|=g-N=2g-c.
\tag{22}
\]

这将初始量精确写成 \(\mu_H=A_H(c)-|\mathcal D_H|\)。但计数恒等式还没有给出从全部互补缺口到默认窗口容量的注入：某个单独的 \(q+t\) 可以完全不收费，完整等权重置又可能产生负局部贡献。仍需证明总体比较，或找到同时保留真实升序的失败。

即使将来证明一般 \(\mu_H\ge0\)，式 (3) 直接给出的也只是 \(W(H)\ge K-2N\)。它本身不等于一般 Wilf 不等式；[ascending-renewal.md](ascending-renewal.md) 中的缩放推论也应继续保留其明确的半群族范围。

## 固定核验

只预先选定式 (4) 的 \(m=5\) 与 \(m=10\)：前者覆盖生成元 \(\nu_{m-2}\) 首次出现的端点，后者覆盖 \(K>2N\) 的第一个参数。[固定程序](initial-flux-check.py) 独立枚举所需有限权重内的完整分解，再选择真实升序 lex；核验真实 primitive、Apéry 与 conductor、全部低点的 canonical 后继、三个额外窗口点和后缀成员证书。没有参数扫描、坐标次序搜索或旧程序重跑。

| \(m\) | \(e\) | \(c\) | \(g\) | \(K=W\) | \(A_H(c)\) | \(\mu_H\) | \(U_q^{\rm asc}\) | \(E_H\) | \(\mathcal F(H)\) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| \(5\) | \(4\) | \(10\) | \(7\) | \(2\) | \(10\) | \(6\) | \(7\) | \(3\) | \(5\) |
| \(10\) | \(9\) | \(20\) | \(17\) | \(7\) | \(20\) | \(6\) | \(17\) | \(3\) | \(10\) |

唯一一次数学运行耗时 \(0.000533\) CPU 秒，设有两秒 CPU 硬限，全部断言通过。程序在禁用断言时于数学主体前退出。[固定记录](initial-flux-verification.json) 保存全部低点后继、真实最大模数 Apéry 正规形、额外窗口点、后缀成员表、源码摘要与计时。独立纸面任务没有运行数学程序。

从仓库根目录可用以下命令重现；本批实际运行另将 `UV_CACHE_DIR` 指向 `/private/tmp/wilf-uv-cache`，并添加 `--offline`。

```bash
uv run --no-project python research/wilf-conjecture/work/initial-flux-check.py
```
