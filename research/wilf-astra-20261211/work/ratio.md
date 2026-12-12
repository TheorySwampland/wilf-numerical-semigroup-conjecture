# 非正余量时的导子比值上界

以下沿用[放大障碍](amplification.md)的轴线记号，证明一个显式上界。本文唯一直接引用的非初等半群判断是 [Svoray，arXiv:2612.15621v1](https://arxiv.org/abs/2612.15621v1) 的 Lemma 5.3。阈值模碰撞、线顶积分以及对其余数的估计均在两稿内给出。涉及该文的原始对应方法包括 Lemmas 2.6、2.7、4.1、4.3。本文为纸面推导，尚未独立复核，不主张全称解答。

**结论。** 设 $4\le e<m$ 且 $W\le0$，记 $d=e-1$、$Q=(c+m-1)/m$、$\lambda=Q/d$。则
\[
\boxed{\lambda<10^{12}.}
\]
更具体地，$\mu=\mathbb E V$ 满足
\[
\mu<1000d^2,\qquad
d\ge20000\ \Longrightarrow\ \mu<10000.
\tag{1}
\]
原文第 31 页 Proposition 5.5 的统一上界为 $10^{10^{30}}$。原 PDF 末行有两级上标，第二级为 $30$，第 32 页证明中的 $\log_{10}\lambda<10^{30}$ 也与此吻合。本文只对这个统一上界作比较。固定 $d$ 时仍可同时使用其他更强的局部结论。式 (1) 允许 $d$ 无界，故单凭此式不能给出全局有限性。

## 线顶的整数部分

仍以 $X$ 表示均匀的 Apéry 分解向量，$V=Q-\sum t_i X_i$，$g_i=V(T_i(X))$，$\delta_i=\mathbb E g_i$，$\delta=d^{-1}\sum_i\delta_i$。由[轴线公式 (2) 与 (3)](amplification.md)，
\[
\delta\le\frac{(d-1)(m-1)}{2dm}<\frac12,\quad
\mathbb E[t_i X_i]=\mu-\delta_i,\quad Q=(d+1)\mu-d\delta.
\tag{2}
\]
记 $p=\Pr(V\ge1)$、$r_i=\Pr(X_i>0)$、$\sigma=\sum_i r_i$。对 $x\in I$ 记 $a(x)$ 为合法单位延伸数，
\[
b(x)=\sum_{i:x+\mathbf e_i\notin I}(1+x_i).
\]
故 $b(x)$ 是 $x$ 作为线顶的总重数，$b(x)\ge d-a(x)$，$\mathbb E a(X)=\sigma$。小数部分 $u=\{V\}$ 均匀遍历模 $m$ 网格。由 (2)，
\[
B:=\sum_i\mathbb E\lfloor g_i\rfloor
=d\delta-\mathbb E[b(X)u]\le d\delta-d\mathbb E u+\sigma\le\sigma.
\]
合法单位延伸要求 $V\ge1$，并且在 $V\ge1$ 处每个受阻方向的线顶整数部分至少一。因此
\[
dp-\sigma\le B\le\sigma\le dp,\qquad
\sum_i\mathbb E[g_i\mathbf1_{V\ge1}]\le B+dp\le2dp.
\tag{3}
\]

## 保留碰撞的二次项

设 $q(r)=\Pr(V\ge r)$，$f(r)=q(r)-q(2r)$。令 $w_i=\lceil r/t_i\rceil\mathbf e_i$，$P=\{y\in I:V(y)\ge r\}$。使用[阈值引理](amplification.md)的外点 $y-w_i$，其中 $y\in P$ 且 $y_i<(w_i)_i$，本次取全部 $d$ 个方向。外点数 $J$ 满足 $J\ge dm f(r)$。设 $B(r)$ 是 $z\in P$、$z+w_i\notin I$ 的对数。外点之间模 $m$ 相撞的无序对至多 $d B(r)$，而柯西不等式给出下界 $J(J/m-1)/2$。若 $df(r)\le1$，下式左侧非正，否则在 $J/m\ge df(r)$ 处可用单调性，故
\[
d f(r)^2-f(r)\le 2 B(r)/m.
\]
受阻区间为 $V(z)-g_i(z)<r\le V(z)$。在 $[1,\infty)$ 上只涉及 $V(z)\ge1$ 的点，故 (3) 给出 $\int_1^\infty B(r)\,dr/m\le2dp$。另一方面 $\int_0^\infty f(r)\,dr=\mu/2$，所以
\[
\boxed{d\int_1^\infty f(r)^2\,dr\le4dp+\mu/2.}
\tag{4}
\]

## 大均值迫使正深度稀少

设 $\mu\ge10000$。由 (3)，$G=\{i:r_i\ge p/4\}$ 至少有 $d/3$ 个方向，而且 $t_i\le\mu/r_i\le4\mu/p$。此处 $p>0$ 由 $\mu\ge10000$ 得到。令 $R=20\mu/p$。线反射给出 $V-g_i$ 与 $t_i X_i$ 同分布，故
\[
\mathbb E(V-R)_+\le\delta_i+\mathbb E(t_i X_i-R)_+.
\]
取 $j=\lfloor R/t_i\rfloor$。将 $X_i>j$ 的点减去 $j\mathbf e_i$，所得点互异且 $V\ge jt_i\ge R-t_i$，因此
\[
\mathbb E(t_i X_i-R)_+\le\mathbb E[t_i X_i\mathbf1_{V\ge R-t_i}].
\]
在 $G$ 上平均，利用 $\sum_i t_i X_i\le Q\le (d+1)\mu$ 和 Markov 不等式，
\[
\mathbb E(V-R)_+\le \tfrac32+\frac{3Q}{d}q(16\mu/p)
\le\tfrac32+\mu p/4.
\]
于是 $\int_1^R f(r)\,dr\ge\mu/2-1-\mathbb E(V-R)_+>0.249\mu$。由柯西不等式，
\[
\int_1^\infty f(r)^2\,dr\ge\frac{(0.249\mu)^2}{R}>\frac{\mu p}{330}.
\]
若 $dp\ge200$，(4) 将给出 $1/330<4/\mu+1/(2dp)\le0.0029$，矛盾。因此
\[
\mu\ge10000\quad\Longrightarrow\quad dp<200.
\tag{5}
\]

## 正深度比例过小时的单步比较

仍设 $\mu\ge10000$。假设 $p\le1/100$，记
\[
\epsilon_i=\delta_i+t_i\mathbb E(X_i-1)_+=\mu-t_i r_i.
\]
把 $X_i>0$ 的点沿该方向退一步，所得点 $V\ge1$，故
\[
\sum_i t_i\mathbb E(X_i-1)_+
\le\sum_i\mathbb E[t_i X_i\mathbf1_{V\ge1}]\le Qp.
\]
由 (2)，$\sum_i\epsilon_i/d\le1/2+(4/3)\mu p<0.0135\mu$。Svoray Lemma 5.3 断言，若至少一半的非重数生成元大于 $(M+m-1)/2$，则 $W>0$。因此至少一半方向有 $t_i\le(Q+1)/2$，其中存在一个满足 $\epsilon_i<0.027\mu$。固定该方向，记 $t=t_i$。有 $t\ge tr_i=\mu-\epsilon_i>2$。

利用 $V-g_i$ 与 $t X_i$ 同分布，在同一概率空间取 $Y=t\mathbf1_{V-g_i>0}$，则 $0\le Y\le V$ 且 $\mathbb E(V-Y)=\epsilon_i$。设 $q_Y(r)=\Pr(Y\ge r)$，则 $\int_0^\infty|q-q_Y|=\epsilon_i$。因此 $f(r)$ 与 $q_Y(r)-q_Y(2r)$ 的积分绝对误差至多 $3\epsilon_i/2$。后者在 $(t/2,t]$ 上恒为 $r_i$，故
\[
\int_{t/2}^t f(r)\,dr\ge (tr_i-3\epsilon_i)/2=(\mu-4\epsilon_i)/2.
\]
再用柯西不等式并代入 $t\le(Q+1)/2$，
\[
d\int_1^\infty f(r)^2\,dr\ge\frac{d(\mu-4\epsilon_i)^2}{2t}
>\frac{0.892^2}{4/3+1/10000}\mu>0.59\mu.
\]
结合 (4) 与 (5) 则 $0.09\mu<800$，矛盾。故 $\mu\ge10000$ 时 $p>1/100$，进而 $d<20000$。这证明 (1) 的第二式。

## 有界维数下的多项式界

本节单独证明 (1) 的第一式。反设 $\mu\ge1000d^2$，记 $H_*=\max_i t_i$，$a_*=\min_i t_i$。

**至少一个方向的步长大于 $\mu/10$。** 对 $s=\mu/10$，取 [放大障碍 (5)](amplification.md) 中的 $h=3$、$n=5$，得
\[
H(s)=\mathbb E(1-V/s)_+
\ge (3/4)^5(1-10/32)-18/\mu>0.15.
\]
若 $H_*\le s$，则该稿 (8) 给出 $(Q-s)H(s)\le ds$，与 (2) 矛盾。

**所有步长彼此接近。** 设 $i,j$ 分别取最小和最大步长。若两者相等，下述差界自动成立。否则记 $v=\min(a_*,H_*-a_*)$，$k=\lfloor H_*/v\rfloor\ge2$。沿任一有 $\ell$ 个点的 $i$ 方向线，$V$ 模 $H_*$ 的余数以步长 $\pm v$ 递进。每段长度不超过 $k$ 时，余数两两圆周距离至少 $v$。因而 $\ell\le k$ 时平均余数至少为 $v(\ell-1)/2$。若 $\ell>k$，分成整块和尾块，整块覆盖至少一半的点，故平均余数至少 $(k-1)v/4\ge H_*/12$。因 $g_j$ 非负且与 $V$ 模 $H_*$ 同余，又 $a_*(\ell-1)\le Q$，两种情形均给出
\[
\mathbb E[g_j\mid i\text{ 方向线}]
\ge \min\left(\frac v{a_*},\frac{H_*}{6Q}\right)\frac{a_*(\ell-1)}2.
\]
取平均并用 (2)，
\[
\min\left(\frac v{a_*},\frac{H_*}{6Q}\right)
\le\frac{\delta_j}{\mu-\delta_i}\le\frac d{2\mu-d}.
\]
但 $H_*/(6Q)>1/[60(d+1)]>d/(2\mu-d)$，所以
\[
H_*-a_*\le a_*\,d/(2\mu-d).
\tag{6}
\]

**秩层之间有足够的间距。** 设 $N(x)=\sum_i x_i$、$r=\max_I N$。有 $r\ge2$，因为 $m>d+1$。由 (6)，$a_*>H_*/2>\mu/20$，故 $r\le Q/a_*<27d$，而且
\[
r(H_*-a_*)\le Qd/(2\mu-d)\le d^2.
\]
当 $N(x)<r$ 时，$V(x)\ge r a_*-(r-1)H_*>\mu/20$。每个受阻方向的线顶贡献 $1+x_i$ 份 $V(x)$，故
\[
\beta:=\mathbb E[b(X)\mathbf1_{N(X)<r}]
\le20d\delta/\mu\le10d/\mu.
\tag{7}
\]

**秩层计数排除近乎完整的单纯形。** 设 $P=\{x:N(x)<r\}$，此处仅在 $I$ 内取点，$\pi=|P|/m$，$\pi'=\Pr(N(X)<r-1)$。对 $u\ge1$，
\[
\mathbb E[b(X)\mathbf1_{N(X)<u}]
=d\Pr(N(X)<u)-u\Pr(N(X)=u).
\]
确实，线顶总权由 $d+N(x)$ 减去所有合法延伸的 $1+x_i$ 得到，按子点重排后只留下切口的秩权。分别取 $u=r,r-1$ 可得
\[
\pi\ge\frac r{d+r},\qquad
\pi'\le\frac{(r-1)\pi+\beta}{d+r-1}.
\]

再将 $P$ 与全部 $y-\mathbf e_i$（$y\in P,y_i=0$）一同映到模 $m$。每个方向的外点至少有 $m(\pi-\pi')$，因为 $y_i>0$ 者减去该单位后进入秩低于 $r-1$ 的集合。与[阈值引理](amplification.md)的碰撞计数完全相同，任一碰撞都需要 $P$ 内的一对受阻点和方向，每对至多承担 $d$ 次碰撞。这一论证只用外点有唯一负坐标，不要求 $P$ 以权重截取。由 (7) 受阻对总数至多 $m\beta$，因而
\[
1+d\beta\ge\pi+d(\pi-\pi')
\ge1+\frac{d(d-1)(r-1)}{(d+r)(d+r-1)}-\beta.
\]
由 $2\le r<27d$，其中的正分数大于等于 $(d-1)/(28(d+2))\ge1/70$，但 $(d+1)\beta\le10d(d+1)/\mu\le1/75$，矛盾。这证明 $\mu<1000d^2$。

最后，由 $\lambda=Q/d\le(1+1/d)\mu\le4\mu/3$ 与 (1) 得 $\lambda<10^{12}$。这一界仍远大于可直接覆盖全部参数的尺度。进一步可在 (4) 中保留 $J$ 的实际大小、在分秩估计中保留 $r$，并尝试对中小 $\mu$ 同时使用这两项信息。
