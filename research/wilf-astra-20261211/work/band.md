# 非正余量时的线性导子界

## 命题与来源

设 $S$ 为数值半群，$m$ 是重数，$e$ 是嵌入维数，$c$ 是导子，$L=S\cap[0,c)$，$W=e|L|-c$。本文证明如下纸面命题，尚待独立复核。

**命题。** 若 $4\le e<m$ 且 $W\le0$，则

$$
\mu:=\frac{|L|}m+\frac{m-1}{2m}<1000,
\qquad c+m-1<1000em.
\tag{1}
$$

使用 [Svoray v1](https://arxiv.org/pdf/2612.15621v1#page=28) 引理 5.3 及本单元[阈值引理](amplification.md)。不需要该文的全局有限性或 [前稿](ratio.md) 的大维数截断。沿用前稿对不同方向线顶的余数比较，改用一个低余量方向确定共同尺度 $T$。低于 $T/2$ 的质量与第一条宽度为 $T$ 的带内质量可以同时控制。比较时只选线顶均值较小的方向，未选方向必须在总预算内扣除。

这里的 $1000$ 只为简化不等式。结论不限制 $e$、$m$ 同时增大，不能替代全称 Wilf 不等式。下文的有限小数均为精确有理数。

## 记号

设 $d=e-1\ge3$，其余最小生成元为 $p_1,\ldots,p_d$，$t_i=p_i/m>1$，$Q=(c+m-1)/m$。对模 $m$ 各剩余类的最小半群元取字典序最小分解，得下闭集 $I\subset\mathbb N^d$，其元素的权重模 $m$ 互异且穷尽。对均匀随机点 $X\in I$ 令

$$
Y_i=t_i X_i,\quad V=Q-\sum_i Y_i,\quad D=\lfloor V\rfloor,\quad u=V-D,\quad q(r)=\Pr(V\ge r).
$$

在第 $i$ 方向每条坐标线内，$V$ 在顶点取最小值 $g_i$，对线内各点沿用此值。令 $\delta_i=\mathbb E g_i$，$\delta=d^{-1}\sum_i\delta_i$。线内反射给出 $Y_i$ 与 $V-g_i$ 同分布。[轴线恒等式](amplification.md) 给出

$$
\mathbb E V=\mu,\quad \mathbb E Y_i=\mu-\delta_i,\quad
Q=(d+1)\mu-d\delta,\quad
W=dm\delta-(d-1)(m-1)/2.
\tag{2}
$$

因此 $\delta\le(1-1/d)\mathbb E u<1/2$。以下反设 $\mu\ge1000$，于是 $0.9995(d+1)\mu<Q\le(d+1)\mu$。

取

$$
a=\min(4,d/2),\quad G=\{i:\delta_i\le a\},\quad
g=|G|,\quad b=d-g,\quad T=\max_{i\in G}t_i,\quad t=\min_{i\in G}t_i,\quad R=Q/T.
$$

当 $3\le d\le8$ 时 $g=d$，当 $d\ge9$ 时 $g>7d/8$。固定 $j\in G$ 使 $t_j=T$。

## 受阻方向的预算

对 $x\in I$，若 $x+\mathbf e_i\notin I$ 则称 $i$ 在 $x$ 处受阻。置

$$
b_G(x)=\sum_{i\in G:\, x+\mathbf e_i\notin I}(1+x_i),
\qquad \sigma_G=\sum_{i\in G}\Pr(X_i>0).
$$

有

$$
\mathbb E[b_G(X)D]\le\sigma_G\le\min(g,Q/t).
\tag{3}
$$

事实上每条线顶的重数是线长，所以 $\mathbb E[b_G V]=\sum_{i\in G}\delta_i$。受阻重数至少为 $g$ 减去合法方向数，合法方向数的均值等于 $\sigma_G$，这是把每条边记在上端所得。故

$$
\mathbb E[b_G D]\le\sum_{i\in G}\delta_i-g\mathbb E u+\sigma_G
\le\sigma_G-\mathbb E u+\sum_{i\notin G}(\mathbb E u-\delta_i)\le\sigma_G.
$$

最后用 $\sum_{i\in G}\mathbf1_{X_i>0}\le\sum_{i\in G}Y_i/t\le Q/t$。这一估计使后续碰撞成本只依赖实际使用的方向。

## 步长下界

沿用[阈值引理及线段估计 (5)、(8)](amplification.md)，设 $H(s)=\mathbb E(1-V/s)_+$。对 $1\le h\le d$、正整数 $n$，

$$
H(s)\ge\left(\frac h{h+1}\right)^n\left(1-\frac{\mu}{2^n s}\right)
-\frac{h}{2(1/2+1/h)s}.
\tag{4}
$$

若 $T\le s$，则各 $i\in G$ 均有 $\mathbb E[Y_i(1-V/s)_+]\le s$，其余方向用 $\mathbb E Y_i\le\mu$，因此

$$
(Q-s)H(s)\le gs+b\mu.
\tag{5}
$$

取下表的参数。左界来自 (4)，右界来自 (5) 和 $Q>(d+1)\mu-d/2$。

| $d$ | $s/\mu$ | $h$ | $n$ | $H(s)$ 严格下界 | 若 $T\le s$ 则 $H(s)$ 严格上界 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | $1/4$ | 3 | 4 | $0.230$ | $0.201$ |
| 4 | $1/3$ | 4 | 3 | $0.311$ | $0.287$ |
| 5 至 8 | $1/3$ | 5 | 4 | $0.380$ | $0.334$ |
| 至少 9 | $2/5$ | 9 | 4 | $0.534$ | $0.476$ |

故每行都有 $T>s$。例如最后一行的下界为 $(9/10)^4(1-5/32)-9/[800(1/2+1/9)]>0.534$，上界用 $b<d/8$。

## 低区质量与步长比较

令 $\pi=q(T/2)$。因 $g_j\ge V\bmod T$，有 $\mathbb E[V\mathbf1_{V<T}]\le a$。每个 $i\in G$ 满足

$$
\mathbb E[Y_i\mathbf1_{V<T/2}]
\le \mathbb E[V\mathbf1_{V<T/2}]+T\pi.
\tag{6}
$$

在一条 $i$ 线上从顶点起编号 $0\le k\le l$，有 $Y_i=(l-k)t_i$，$V=g_i+kt_i$。若低区非空，记低区最后一项的编号为 $h$。低区的 $Y_i-V$ 之和最多 $(h+1)(l-h)t_i$。若 $h=0$ 则 $t_i\le T$，若 $h\ge1$ 则 $(h+1)t_i\le2ht_i<T$。于是该和不超过 $T$ 乘该线高区点数，证明 (6)。

将 $Q=V+\sum Y_i$ 在低区求和，未选方向给至多 $b\mu$，得到

$$
\pi\ge\frac{Q-b\mu-(g+1)a}{Q+gT}.
\tag{7}
$$

写 $A=q(t)$，$U=R/(R+g)$。无论 $t$ 在 $T/2$ 上下，$A\ge\pi-2a/T$。据 (7) 和步长下界，有下表。为便于核查，先把 (7) 写成 $\pi\ge k_0 U$，其中 $k_0=1-[b\mu+(g+1)a]/Q$，再分别用 $T\pi\ge k_0 Q/(R+g)$ 和 $A/U\ge k_0-2a(R+g)/Q$。

| $d$ | $R$ 上界 | $k_0$ 下界 | $T\pi/\mu$ 下界 | $TA/\mu$ 下界 | $A/U$ 下界 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 16 | $0.998$ | $0.199$ | $0.195$ | $0.98$ |
| 4 至 8 | $3(d+1)$ | $0.995$ | $0.248$ | $0.240$ | $0.96$ |
| 至少 9 | $5(d+1)/2$ | $0.870$ | $0.248$ | $0.240$ | $0.84$ |

先证 $t_i>T/2$ 对所有 $i\in G$ 成立。反设 $t_i\le T/2$，令 $k=\lfloor T/t_i\rfloor\ge2$。在任意一条有 $l$ 个点的 $i$ 线上，$V$ 模 $T$ 的余数逐项增加 $t_i$ 再取模（从顶点开始）。若 $l\le k$，这些余数两两圆周距离至少 $t_i$，均值至少 $(l-1)t_i/2$，等于该线上 $Y_i$ 的均值。若 $l>k$，每连续 $k$ 个点为一整块，尾块舍去。整块占比至少一半，故平均余数至少 $(k-1)t_i/4\ge T/12$。用 $g_j\ge V\bmod T$ 并取平均，得

$$
a\ge\delta_j\ge\tfrac1{12}\mathbb E\min(Y_i,T)
\ge\tfrac1{12}(T\pi/2-a)>a.
$$

最后一步使用 $Y_i$ 与 $V-g_i$ 同分布及上表。矛盾。

对 $T/2<t_i\le T$，相邻两点模 $T$ 的余数之和至少 $T-t_i$。对所有 $i$ 线的相邻对相加，每点至多计算两次。又 $\Pr(X_i>0)=\Pr(V-g_i>0)\ge\pi-2a/T$。故

$$
2a\ge(T-t_i)(\pi-2a/T),\qquad
t\ge0.96T.
\tag{8}
$$

这里用上表第一行的 $2a=3$，后两行的 $2a\le8$。因 $g>d/2$，按 Svoray 引理 5.3 至少一个所选方向满足 $t_i\le(Q+1)/2$。由 (8) 得 $R\ge1.92-1/T>1.9$。

## 第一条带内的质量

令 $A'=q(t+T)$，$F=A-A'$。从 $V\ge t+T$ 的点 $y$ 沿 $i\in G$ 发出权重 $t_i(y_i+1)$，保留合法的边。每条边上端 $x$ 都满足 $V(x)\ge t$，且边权为 $t_i x_i$。从所有拟发出权重中扣除受阻项并与入边比较，$V\ge t+T$ 的原坐标项抵消，从而

$$
A'\sum_{i\in G}t_i
\le\mathbb E\left[\mathbf1_{t\le V<t+T}\sum_{i\in G}Y_i\right]
 + T\mathbb E[b_G\mathbf1_{V\ge t+T}]
\le (Q-t)F+\frac{TgA}{t+T-1}.
$$

用到了 (3) 以及 $\sigma_G\le gA$，后者因为 $X_i>0$ 的概率等于相应合法延伸的概率。代入 $A'=A-F$，利用 $T>250$、(8) 与 $\sum_{i\in G}t_i\le gT$，得

$$
F\ge A\frac{g(0.96-1/(t+T-1))}{R+g-1}.
\tag{9}
$$

式 (9) 中分母使用 $Q-t+\sum_{i\in G} t_i\le Q+(g-1)T$，因为最小步长 $t$ 在和式中出现。

## 模碰撞

取 $P=\{y\in I:V(y)\ge t\}$，与所有 $y-\mathbf e_i$ 一起计数，其中 $y\in P,i\in G,y_i=0$。外点有唯一负坐标，作为向量互异且不在 $P$ 内。令总点数为 $mN$。每个方向排除的 $y_i>0$ 者退一步即注入 $V\ge2t$，所以

$$
N\ge A+g(A-q(2t))\ge A+g\left(F-\frac a{0.92T}\right).
\tag{10}
$$

这是因为 $[2t,t+T)$ 位于 $[1.92T,2T)$，其上 $g_j\ge V\bmod T\ge0.92T$。

对下表中的 $k,\nu$，有

$$
N\ge f_g(R):=k\frac R{R+g}\left(1+\frac{\nu g^2}{R+g-1}\right).
\tag{11}
$$

| $d$ | $g$ | $k$ | $\nu$ | $R$ 的上界 $R_*$ |
| --- | --- | ---: | ---: | ---: |
| 3 | 3 | $0.98$ | $0.90$ | 16 |
| 4 至 8 | $d$ | $0.96$ | $0.87$ | $3.75g$ |
| 至少 9 | $>7d/8$ | $0.84$ | $0.87$ | $3.2g$ |

具体地，(9)、(10) 所给的系数为

$$
0.96-\frac1{t+T-1}-\frac{a(R+g-1)}{0.92TA g}.
$$

第一行用 $(R+g-1)/g\le6$、$a=1.5$、$TA\ge195$，第二、三行用 $(R+g-1)/g\le4.5$、$a\le4$、$TA\ge240$。三行均有 $t+T-1\ge489$。第三行的 $g\ge8$ 且 $2.5(d+1)/g\le3.2$。

另一方面，对向量的权重取模 $m$，按各类占用数的平方和，碰撞对数至少为 $m N(N-1)/2$。同 [阈值引理的碰撞证明](amplification.md)，任一碰撞都要求 $P$ 内某方向受阻。原点集 $P$ 内部无碰撞，$z\in P$ 与 $y-\mathbf e_i$ 相撞迫使 $z+\mathbf e_i$ 不合法。外点 $z-\mathbf e_i$ 和 $y-\mathbf e_l$ 相撞时 $i\ne l$，且 $z+\mathbf e_l,y+\mathbf e_i$ 同余而不同，至少一个不合法。每个受阻对按另一方向或原点集至多负担 $g$ 次碰撞。因此由 (3) 得

$$
N(N-1)\le 2g\mathbb E[b_G\mathbf1_{V\ge t}]
\le\frac{2g}{t-1}\min(g,Q/t)
\le0.0022\min(gR,R^2).
\tag{12}
$$

最后使用 $t-1\ge0.956T$，$t\ge0.96T$ 与 $Q>999.5g$。

## 端点比较

在 $R>0$ 时，$f_g$ 的导数与

$$
g(R+g-1)^2+\nu g^2\big(g(g-1)-R^2\big)
$$

同号。此二次式首项系数负而常数项正，所以 $f_g$ 在每个闭区间上的最小值在端点达到。在 $0<R\le g$ 时 $f_g$ 还为凹函数。第一项 $R/(R+g)$ 凹，另一项 $R/((R+g)(R+g-1))$ 的二阶导数与 $R^3-3g(g-1)R-(2g-1)g(g-1)$ 同号，此处为负。

第一行用 $R=1.9$ 和 $R=16$ 代入 (11)，两端均大于 $1.16$，与 (12) 的 $N(N-1)\le0.0022\cdot48$ 矛盾。

后两行在 $1.9\le R\le g$ 时有 $f_g(R)\ge1+0.05R$。由凹性只需核对两端。在 $R=g$，下界分别为 $0.48+0.2088g$ 和 $0.42+0.1827g$。在 $R=1.9$，只需验证

$$
1.9 k(g+0.9+0.87g^2)\ge1.095(g+1.9)(g+0.9).
$$

分别在 $g=4$、$g=8$ 代入对应 $k$，差值及其关于 $g$ 的一阶导数均为正，且二次项系数正。于是 $N(N-1)\ge0.0025 R^2$，与 (12) 矛盾。

最后考虑 $g\le R\le R_*$。在第二行，$f_g(R_*)\ge0.96\cdot(3.75/4.75)(1+0.87g/4.75)$，与 $R=g$ 的下界一并给出 $f_g(R)\ge1+0.07g$。由于 $4\le g\le8$，

$$
N(N-1)\ge0.07g+0.0049g^2>0.0022\cdot3.75g^2.
$$

在第三行，$f_g(R_*)\ge0.84\cdot(3.2/4.2)(1+0.87g/4.2)$，与 $R=g$ 的下界一并给出 $f_g(R)\ge1+0.085g$，使用了 $g\ge8$。于是

$$
N(N-1)\ge0.085^2g^2>0.0022\cdot3.2g^2.
$$

这两种情形都与 (12) 矛盾。故 $\mu<1000$，再用 (2) 的 $Q\le(d+1)\mu$ 即得 (1)。

## 缺口

这一比较排除了均值很大但轴线顶端均值很小的情形。对 $\mu$ 接近一乃至更小时，$V$ 的整数部分经常为零，(8) 中的绝对误差与步长同阶，(12) 也不再提供有效的碰撞上界。需要保留深度为零和一时的具体相位分布或使用其他结构，才能覆盖全部负例候选。
