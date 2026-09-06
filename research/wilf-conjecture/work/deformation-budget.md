# 半群变形的精确预算

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，从半群扩张、平移及最小反例出发独立推导，没有采用父图或影子层作为前提。为避免重复已处理的方向，只回读了本路线的 [固定重数变形](deformation-route.md) 与 [锐常数](deformation-sharpness.md)。本批全部数学工作为纸笔推导，没有数学程序执行、参数扫描、研究联网或 Git 写操作。

本稿的主要结果是一个一般 PF 扩张的精确生成元公式：沿 PF gap 的平移，把旧 primitive 分成若干条有限链；扩张后的嵌入维数由链数直接决定。若扩张补入该 gap 的前 \(t-1\) 个正倍数，则新的嵌入维数至少为 \(\lceil e/t\rceil\)，并有真实无限族达到该界，同时保持 conductor 不变。它准确暴露了补洞归纳中的生成元损失。

另一个方向中，每个合法正平移都有非负的 Wilf 余量增量，但一类允许任意低生成元密度的真实半群已经不可逆移。这两个机制均未给出一般 Wilf 证明。下面同时保留最小反例必须满足的定量条件，以及只补 Frobenius gap 时两个方向都无界失败的单调性候选。

## 记号

对数值半群 \(S\ne\mathbb N\)，记

\[
S^*=S\setminus\{0\},\qquad P=P(S),\qquad
m=m(S),\quad e=|P|,\quad c=c(S),\quad F=c-1,
\]

\[
g=g(S),\qquad n=|S\cap[0,c)|=c-g,\qquad W=en-c.
\]

这里 \(P\) 包含最小元 \(m\)。正整数 \(x\notin S\) 称为 PF gap，当且仅当 \(x+S^*\subseteq S\)。其中满足 \(2x\in S\) 的称为 special gap。我们允许扩张后的半群等于 \(\mathbb N\)，并统一使用它的 \(e'=1,c'=g'=n'=W'=0\)。

## PF 扩张只补一个倍数链

固定 \(x\in\operatorname{PF}(S)\)，令

\[
t=\min\{j\ge2:jx\in S\},\qquad r=t-1,
\qquad T=\langle S,x\rangle.
\tag{1}
\]

\(t\) 有限。PF 性质反复给出：对每个 \(s\in S^*\) 和每个 \(j\ge1\)，都有 \(jx+s\in S\)；从 \(tx\in S^*\) 开始，也得到全部 \(jx\in S\)、\(j\ge t\)。因此

\[
\boxed{T=S\ \dot\cup\ \{x,2x,\ldots,(t-1)x\}.}
\tag{2}
\]

这不是只根据 genus 差猜测的集合等式。任何使用新生成元的表达，若还含一个旧正元素，就已经在 \(S\) 中；否则它是 \(x\) 的倍数，而刚才已列出全部缺失倍数。

这些点也可以按 \((t-1)x,(t-2)x,\ldots,x\) 的顺序逐个作为 special gap 加入。加入 \(jx\) 时，\(2jx\) 要么已经是旧元素，要么是此前加入的更大倍数。它与任意旧正元素的和在 \(S\) 中，与已加倍数的和则仍是已加倍数或旧元素。因而每一步确实都是数值半群。

令

\[
s=c-c(T)\ge0,
\qquad
D_x=\{p\in P:p-x\in P\}\ \dot\cup\ (\{tx\}\cap P),
\qquad \delta=|D_x|.
\tag{3}
\]

**命题 1。** 扩张后的唯一新 primitive 是 \(x\)，失效的旧 primitive 恰为 \(D_x\)。因此

\[
\boxed{
e'=e+1-\delta,\qquad
g'=g-r,\qquad n'=n+r-s,
}
\]

\[
\boxed{W(T)-W(S)=(1-\delta)n+e'r-(e'-1)s.}
\tag{4}
\]

**证明。** 新补入的 \(jx\)、\(j\ge2\) 都可由 \(x\) 分解，而 \(x\) 不可能由旧元素分解。

若旧 primitive \(p\) 在 \(T\) 中失效，一份新分解至少使用一个新倍数。若该分解还使用旧正元素，反复使用 PF 性质可知 \(p-x\in S^*\)。若完全由新倍数组成，则 \(p=kx\)、\(k\ge t\)；\(k=t\) 给出式 (3) 的额外元素，\(k>t\) 仍有 \(p-x\in S^*\)。

一旦 \(p-x\in S^*\)，它必须是旧 primitive。否则写成 \(p-x=u+v\)、\(u,v\in S^*\)，PF 性质使 \(x+u\in S^*\)，于是 \(p=(x+u)+v\) 已在旧半群中分解，矛盾。反过来，式 (3) 的每个元素显然在 \(T\) 中分解。\(tx\) 不会出现在前一集合中，因为 \((t-1)x\notin S\)，所以并确实不交。

式 (2) 给出 genus 差，\(n'=c'-g'\) 给出左元素数，最后直接展开 \(e'n'-c'\)。即使 \(T=\mathbb N\)，这些代数等式仍成立。证毕。

注意：一般 PF gap 的 \(x\ne F\) 并不保证 \(s=0\)，因为新加入的某个更大倍数仍可能是 \(F\)。当且仅当式 (2) 没有补入 \(F\) 时，conductor 保持不变。special gap 的情形 \(t=2\) 才能直接由 \(x\ne F\) 推出 \(s=0\)。

## primitive 链给出的锐塌缩界

在旧集合 \(P\) 上，若 \(p,p+x\in P\)，就画一条从 \(p\) 到 \(p+x\) 的有向边。每个顶点的前驱和后继各至多一个，且数值严格增加，所以分量都是链。记分量数为 \(C_x\)，并令

\[
\varepsilon_x=\mathbf1_{\{tx\in P\}}.
\]

每条链至多有 \(t\) 个顶点：若其中同时出现 \(p\) 与 \(p+tx\)，则后者等于两个旧正元素 \(p\) 与 \(tx\) 之和，不可能是 primitive。因此

\[
C_x\ge\left\lceil\frac et\right\rceil.
\tag{5}
\]

式 (3) 的第一集合恰为全部链中非首点，共 \(e-C_x\) 个；额外的 \(tx\) 是其所在链的首点。命题 1 因而给出精确公式

\[
\boxed{
\delta=e-C_x+\varepsilon_x,
\qquad e(T)=C_x+1-\varepsilon_x
\ge\left\lceil\frac et\right\rceil.
}
\tag{6}
\]

对 special gap，\(t=2\)，这些链只是单点或两点匹配，特别得到

\[
\boxed{\delta\le\left\lfloor\frac e2\right\rfloor+1,
\qquad e(T)\ge\left\lceil\frac e2\right\rceil.}
\tag{7}
\]

式 (6) 在 \(e\le t\) 时可能只给出平凡的 \(e(T)\ge1\)，不能据此推断扩张后只有一个生成元。事实上，\(e(T)=1\) 当且仅当 \(T=\mathbb N\)。在当前 PF 扩张中，这进一步迫使 \(x=1\)、\(S=\{0\}\cup[t,\infty)\) 及 \(e=t\)：式 (2) 必须补入旧缺口 \(1\)，所以 \(x=1\)，随后旧缺口恰为 \(1,\ldots,t-1\)。该退化情形满足 \(c=t,n=1,c'=n'=0\)，式 (4) 的变化量为零。其他情形均还可使用 \(e(T)\ge2\)。

### 达到因子 \(t\) 的实际族

任取整数 \(t\ge2,k\ge1\)，设

\[
m=2t,\qquad a=2tk+1,
\qquad H=\langle m,a\rangle,
\]

\[
S=H\setminus\{a,2a,\ldots,(t-1)a\}.
\tag{8}
\]

因为 \(\gcd(m,a)=1\)，\(H\) 是数值半群。下列生成元恰生成 \(S\)：

\[
\boxed{
P(S)=\{m\}
\ \dot\cup\ \{m+ja:1\le j\le t-1\}
\ \dot\cup\ \{ja:t\le j\le2t-1\}.
}
\tag{9}
\]

为验证这同时证明了 \(S\) 的闭包，考察任意表达 \(im+ja\)。若 \(j<t\)，除被删值外都可由 \(m\) 与 \(m+ja\) 生成。若 \(j\ge t\)，整数区间 \([t,2t-1]\) 生成所有整数 \(j\ge t\)，所以由第三组生成元及 \(m\) 生成。反过来，任何被删的 \(ja\)、\(j<t<m\) 都只有纯 \(a\) 表达，不能由所列生成元生成。

完整 primitive 性也可直接检查。式 (9) 的所有值均严格小于 \(ma\)。两个不同的非负 \(m,a\) 表达若等值，其系数之差必须是 \((a,-m)\) 的非零整数倍，因而共同值至少为 \(ma\)。所以所列值的表达唯一。第一组是最小正元素；第二组仅含一个 \(m\)，其 \(a\) 系数小于 \(t\)，不能拆出一个保留的纯 \(a\) 元素；第三组的系数小于 \(2t\)，不能拆成两份系数都至少为 \(t\) 的保留元素。于是恰有 \(2t\) 个 primitive。

对每个 \(u\in S^*\)，\(a+u\) 不可能落回删除集：若它等于 \(ja\)、\(j<t\)，则 \(u=(j-1)a\) 不是旧正元素。因此 \(a\in\operatorname{PF}(S)\)，且 \(ta\) 是其首次进入 \(S\) 的正倍数。扩张 \(\langle S,a\rangle=H\)。式 (9) 的 primitive 恰为两条长度 \(t\) 的链，且 \(ta\in P(S)\)，所以

\[
\boxed{e(S)=2t,\qquad e(H)=2
=\left\lceil\frac{e(S)}t\right\rceil.}
\tag{10}
\]

两生成元 \(H\) 的 Apéry 集是 \(\{0,a,\ldots,(m-1)a\}\)，因此 \(c(H)=(m-1)(a-1)\)，且 \(n(H)=c(H)/2\)。最大删除值仍严格小于旧 Frobenius，因为

\[
F(H)-(t-1)a=t(a-2)>0.
\]

故删除和补回都保持 conductor 不变，准确有

\[
\boxed{
c=(2t-1)2tk,
\qquad n(S)=\frac c2-(t-1),
\qquad W(S)=(t-1)(c-2t),
\qquad W(H)=0.
}
\tag{11}
\]

固定 \(t\) 后令 \(k\) 增大，一次 PF 扩张的 \(W\) 降幅无界。这是生成元塌缩界的真实取等族，不是 Wilf 反例。\(t=2\) 已经只补一个 special gap：令 \(a=4k+1\)，便是 \(\langle4,a+4,2a,3a\rangle\) 扩张回 \(\langle4,a\rangle\)，其 \(e:4\to2\)、\(W:12k-4\to0\)。

## 最小反例的必要条件

假设存在 Wilf 反例，选择 genus 最小者 \(S\)；也可改为按 \((c,g)\) 字典序最小。任何式 (2) 的真扩张都应满足 \(W(T)\ge0\)，而整数 \(W(S)\le-1\)。由式 (4)，每个 PF gap 必须满足

\[
\boxed{
(\delta-1)n+(e-\delta)s
\le(e+1-\delta)(t-1)-1.
}
\tag{12}
\]

这只是必要条件，不意味着满足它们的抽象参数由半群实现，更不意味着每个满足它们的半群是反例。若只取 conductor 最小而未作 genus 次级极小，则不能对保持 conductor 的扩张使用这个论证。

special gap 的 \(t=2\) 给出较简洁的

\[
\boxed{(\delta-1)n+(e-\delta)s\le e-\delta.}
\tag{13}
\]

对非 Frobenius 的 special gap，\(s=0\)。若 \(n\ge e-1\)，式 (13) 迫使 \(\delta\le1\)：否则左边至少为 \(n\)，右边至多为 \(e-2\)。因此，在此范围内，一个最小反例的非末端 special gap 不能同时使两个旧 primitive 失效。

更一般地，如果某次 PF 扩张保持 conductor，并满足 \(n\ge(e-1)(t-1)\)，那么最小反例必须满足 \(e(T)\ge e\)。否则令 \(r=t-1\)，有

\[
W(T)-W(S)=(e'-e)n+e'r
\le-n+(e-1)r\le0,
\]

这会给出 genus 更小的反例。

### Frobenius 分支

对非普通半群 \(c>m\)，有 \(F>m\)。旧 primitive 全部不超过 \(F+m\)，而 \(2F>F+m\)，故加入 \(F\) 时式 (3) 只可能包含 \(F+m\)：

\[
\delta\in\{0,1\},\qquad t=2,\qquad s\ge1.
\]

若 \(\delta=1\)，式 (13) 迫使 \(s=1\)，再由式 (4) 和整数性得到

\[
\boxed{s=1,\qquad W(S)=-1,\qquad W(S\cup\{F\})=0.}
\tag{14}
\]

若 \(\delta=0\)，必要条件是

\[
\boxed{n\ge e(s-1).}
\tag{15}
\]

因此 Frobenius 归纳仍留下两种可能：嵌入维数增加的扩张，或者式 (14) 的严格零余量端点。这里没有证明这些分支不可能。

### 两个单调方向都失败

即使只加入 Frobenius gap，也没有普遍的 \(W\) 单调方向。

首先，对 \(m\ge3\)，取

\[
S_m=(\{0\}\cup[m,\infty))\setminus\{m+1\}.
\]

它的 primitive 恰为 \(\{m\}\cup[m+2,2m-1]\cup\{2m+1\}\)。故加入 \(F=m+1\) 回到普通半群时，

\[
\boxed{(e,n,c,W):(m,2,m+2,m-2)\longmapsto(m,1,m,0).}
\tag{16}
\]

下降量随 \(m\) 无界。另一方面，对 \(k\ge2\)，取 \(T_k=\langle3,3k+1\rangle\)。其 Apéry 集为 \(\{0,3k+1,6k+2\}\)；加入 \(F=6k-1\) 只把最后一个基点下降三，得到

\[
\boxed{(e,n,c,W):(2,3k,6k,0)
\longmapsto(3,3k-2,6k-3,3k-3).}
\tag{17}
\]

上升量也无界。

更强地，两个方向的失败都可以保持 conductor 不变。式 (11) 的 \(t=2\) 已给出下降族。对于上升，取 \(k\ge1\)，令

\[
U_k=\langle5,u,v\rangle,\qquad u=5k+1,\qquad v=5k+2,
\qquad x=10k-2.
\]

关系 \(2u=v+5k\)、\(u+2v=5(3k+1)\)、\(3v=u+5(2k+1)\)，把所有剩余类约化为 \(\{0,u,v,u+v,2v\}\)；它们的余数互异，每次约化都减去正的五倍数。因此这正是 Apéry 集，得到 \(c=10k,g=6k,n=4k,e=3,W=2k\)。\(x\) 比余数三的旧基点 \(u+v\) 小五，故是缺口，并且

\[
x+5=u+v,\qquad
x+u=2v+5(k-1),\qquad x+v=15k.
\]

这三个生成元检查保证 \(x\) 是 PF gap；\(2x\ge c\) 又保证它为 special gap。由于 \(x<F=10k-1\)，conductor 保持不变；由于 \(x>u,v,5\)，全部旧 primitive 保留。因此

\[
\boxed{(e,n,c,W):(3,4k,10k,2k)
\longmapsto(4,4k+1,10k,6k+4),\qquad
\Delta W=4k+4.}
\]

固定 conductor 的两个方向都由真实族给出无界变化。这里的“固定”是每次扩张前后 conductor 相同，未声称无限族共用一个数值 conductor。这些例子否定的是相应的无条件单调机制，不否定式 (4) 的精确记账。

## 正平移的严格归约

给定 \(U\ne\mathbb N\) 和整数 \(a\ge1\)，定义

\[
U_a=\{0\}\cup(a+U^*).
\]

它为数值半群当且仅当 \(a+2U^*\subseteq U^*\)，其中 \(2U^*=U^*+U^*\)。这里不要求 \(a\in U\)。在闭合前提下，有

\[
\boxed{
m(U_a)=m(U)+a,\quad c(U_a)=c(U)+a,\quad
g(U_a)=g(U)+a,\quad n(U_a)=n(U),
}
\]

\[
\boxed{e(U_a)=e(U)+a,
\qquad W(U_a)=W(U)+a(n(U)-1).}
\tag{18}
\]

conductor 与 genus 的公式来自全部正元素平移，以及旧最大缺口的相应平移。嵌入维数需要另证：把 \(U_a\) 的 primitive 平移回 \(U^*\)，得到有限差集

\[
e(U_a)=|U^*\setminus(a+2U^*)|.
\]

对任意足够大的整数截断，平移使 \(2U^*\) 的计数减少恰好 \(a\)，而 \(|U^*\setminus2U^*|=e(U)\)。闭合已保证 \(a+2U^*\subseteq U^*\)，故上式恰为 \(e(U)+a\)。不能仅凭生成元逐个平移猜测这项结论。

\(U=\mathbb N\) 是单独端点：此时 \(U_a=\{0\}\cup[a+1,\infty)\)，有 \(m=c=e=a+1,n=1,W=0\)。嵌入维数公式仍成立，但 \(c(U_a)=c(U)+a\) 和左元素数不变的公式不成立。

### 反向平移的有限判据

对给定 \(S\)，取 \(1\le a<m\) 并令 \(U=\{0\}\cup(S^*-a)\)。闭合等价于

\[
\boxed{p+q-a\in S\quad\text{对全部 }p,q\in P(S).}
\tag{19}
\]

必要性直接来自两个平移后元素相加；充分性则把任意两个旧正元素分别写成一个 primitive 加一个旧元素，再用 \(S\) 的闭包。所有待检值都为正数，所以这里不会把零误计为 primitive 或正元素。

若 \(S\) 是最小 genus 的 Wilf 反例，它不可能允许任何这样的反向平移：\(U=\mathbb N\) 只会产生普通半群；其他情形由式 (18) 得

\[
W(U)=W(S)-a(n(S)-1)\le W(S)<0,
\qquad g(U)=g(S)-a,
\tag{20}
\]

与极小性矛盾。\((c,g)\) 字典序最小也适用，因为 conductor 同时下降。

### 不可约的低密度实际族

上述严格归约不会自动覆盖一般半群。任取

\[
e\ge3,\qquad m\ge2e-2,\qquad
S=\langle m,m+1,\ldots,m+e-1\rangle.
\tag{21}
\]

所列 \(e\) 个生成元都小于 \(2m\)，因而确为 primitive；相邻两数保证 gcd 为一。若存在反向平移 \(a\)，且所得 \(U\ne\mathbb N\)，式 (18) 给出 \(e(U)=e-a\ge2\)，故 \(1\le a\le e-2\)。然而

\[
m+e-1<2m-a<2m,
\]

因此 \(2m-a\) 既不是所列生成元，也不能由两个正元素组成，是 \(S\) 的缺口。式 (19) 对 \(p=q=m\) 已经失败。若所得 \(U=\mathbb N\)，则 \(S\) 必为普通半群，要求 \(e=m\)，也与式 (21) 矛盾。于是整个族都不可逆移。

为独立确认它不是 Wilf 反例，记 \(b=e-1\)，并写

\[
q=\left\lceil\frac{m-1}{b}\right\rceil,\qquad
m-1=(q-1)b+r,\qquad 1\le r\le b.
\]

恰用 \(j\) 个生成元的和值填满区间 \([jm,j(m+b)]\)。\(j<q\) 时相邻层之间仍有缺口，\(j\ge q\) 后全部区间接续，所以

\[
\boxed{c=qm,\qquad n=q+\frac{bq(q-1)}2,}
\tag{22}
\]

\[
\boxed{W=q\left[b-r+\frac{b(b-1)(q-1)}2\right]>0.}
\tag{23}
\]

最后的严格性来自 \(b\ge2,q\ge2\)。固定 \(e\) 后，\(m\) 与 conductor 均可任意增大，\(e/m\to0\)。因此仅以“每个剩余半群都能反向平移下降”为缺失环节的证明，已经被真实无限族阻断；该族的正余量不修复这一归纳机制。

## 固定重数生成树的短接口

最后保留一个未完成全局支付的精确记账。设 \(x=c+d>m\) 是右 primitive，\(d\ge0\)，删除它得到 \(S'=S\setminus\{x\}\)。唯一可能新生的 primitive 是 \(x+m\)：任何新 primitive 都必须在旧半群中通过 \(x\) 分解，所以至少为 \(x+m\)；若更大，减去 \(m\) 后严格大于 \(x\)，仍是删除后的正元素，因而仍可分解。

令 \(\eta=0\) 表示 \(x+m\) 新生，\(\eta=1\) 表示没有新生，则

\[
\boxed{e'=e-\eta,\qquad c'=c+d+1,\qquad n'=n+d,}
\]

\[
\boxed{W(S')-W(S)=-\eta n+(e-\eta-1)d-1.}
\tag{24}
\]

从普通半群 \(\{0\}\cup[m,\infty)\) 出发，按数值递增删除目标半群 \(S\) 的所有缺口，每次都合法：待删值若能由两个更小的保留元素分解，这两个元素已经属于目标 \(S\)，与其为目标缺口矛盾。每次都保持 multiplicity，所以沿此路径准确有

\[
\boxed{\sum\eta=m-e(S).}
\tag{25}
\]

其余删除都保持嵌入维数，但仍可能使 \(W\) 下降，例如式 (24) 的 \(\eta=d=0\)。有限次降维删除各带有依赖当时 \(n\) 的费用；本稿没有建立支付这些费用的全局注入或势函数。式 (25) 不能单独推出 Wilf。

## 证据与剩余问题

PF 的倍数闭包、primitive 失效集合及最小反例条件先由独立子路线提出；本路线完整重建，并把 special 匹配推广到一般 \(t\) 点链及式 (8) 的锐族。子路线随后对一般链数、锐族的完整生成元、唯一表达前提、conductor 端点，以及正平移和生成树接口作了纸笔对抗复核。参与推导的交叉检查不冒称为未参与推导者的全文审稿。保持 conductor 的正向补洞族由全文审查路线独立提出，作者与负责人分别作了纸笔重建。

本批数学执行次数为零；没有新增研究脚本或计算 JSON。所有无限族均由正文的符号论证得到，文档读取或格式检查不充作数值实验。

目前可用于继续研究的是式 (6) 的精确 primitive 链数，以及式 (12) 对每个 PF 扩张同时施加的最小反例约束。它们尚未排除 Frobenius 扩张增加嵌入维数的分支，也没有排除式 (14) 的零余量祖先。正平移只排除了可以逆移的实例，而式 (21) 已显示不可约实例可同时具有无界 conductor 与任意低生成元密度。一般 Wilf 猜想仍未解决；后续需要新的全局支付，不能继续假设任一补洞方向的普遍单调性，或假设反向平移总能进行。
