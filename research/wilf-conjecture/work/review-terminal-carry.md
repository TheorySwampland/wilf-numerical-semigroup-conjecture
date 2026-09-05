# 终点层数与缺口尾损的独立复核

日期：2026-09-06。复核对象是 Apéry 路线提交的完整桥接证明、尖锐常数族及加法偏移公式，正文见 [terminal-carry.md](terminal-carry.md)，此前定义见 [carry-bound.md](carry-bound.md)。本记录独立检查解析推导，并从截断成员关系重新构造六个实例；未检索研究文献。结论是桥接不等式与参数族成立，而且同一论证给出较强的最大单项尾损界。它们没有证明一般 Wilf 猜想。

## 结论与适用范围

设 \(S\ne\mathbb N\)、\(d=e-1\)，沿用 canonical Apéry 下闭集的纤维顶端重数 \(b(w)\)，令

\[
T=K-L_q^A,
\qquad
R_{\rm gap}=\sum_{f\in\operatorname{PF}(S)}(n-n_f),
\qquad
n=|S\cap[0,c)|,
\quad n_f=|S\cap[0,f]|.
\]

则原先提交的 \(T\le dR_{\rm gap}\) 成立。实际上，有

\[
\boxed{
0\le T
\le d\sum_{w\in A}\min(k_w,h_*)
\le d\max_{f\in\operatorname{PF}(S)}(n-n_f)
\le dR_{\rm gap},
}
\tag{1}
\]

其中 \(A=\operatorname{Ap}(S,m)\)、\(M=\max A=c+m-1\)、\(F=c-1\)，且

\[
k_w=\left\lfloor\frac{M-w}{m}\right\rfloor,
\qquad
h_*=\max_{z\text{ 为全 Apéry 图终点}}k_z
=\left\lfloor\frac{F-\min\operatorname{PF}(S)}m\right\rfloor.
\]

对每个固定 \(d\ge2\)，(1) 中单项尾损界及原总尾损界的常数 \(d\) 都不能替换为更小的普遍常数。下文参数族还证明：仅保留零偏移可达关系会漏掉的缺口重叠 \(E\)，不能由与 \(u\) 无关的常数倍 \(T\) 控制，即使固定嵌入维数也是如此。

\(S=\mathbb N\) 应按入口约定单独处理，Wilf 两侧均为零；此时不使用空 pseudo-Frobenius 集的最大值。若 \(R_{\rm gap}=0\)，(1) 直接给出 \(T=0\)，不需要除以尾损。

## 层数计数与纤维计数

写

\[
M-w=mk_w+r_w,
\qquad 0\le r_w<m.
\]

在 \(w\) 所在剩余类中，\(S\) 的元素恰为 \(w+jm\)，\(j\ge0\)。因为 \(c=M-m+1\)，其中小于 \(c\) 的元素数正好是 \(k_w\)，所以

\[
n=\sum_{w\in A}k_w.
\tag{2}
\]

取全图终点 \(z=f+m\)。直接计算

\[
f-w=m(k_w-k_z-1)+(r_w-r_z)
\]

得到

\[
n_f=\sum_{w\in A}
\bigl(k_w-k_z-\mathbf1_{\{r_w<r_z\}}\bigr)_+,
\tag{3}
\]

从而

\[
n-n_f=\sum_{w\in A}
\min\bigl(k_w,k_z+\mathbf1_{\{r_w<r_z\}}\bigr).
\tag{4}
\]

这里 \(n_f\) 计数至 \(f\) 的闭区间，而 \(n\) 计数至 \(c\) 的开右端区间；式 (3) 的指示量方向与取整差一项均正确。

全 Apéry 图沿生成元严格增大，每个节点均可达终点。精确边权望远镜相消给出

\[
\tau_w:=k_w-\ell_q^A(w)
=\min_{z:\,w\leadsto z,\ z\text{ 为终点}}k_z.
\tag{5}
\]

因此 \(0\le\tau_w\le\min(k_w,h_*)\)。第二个上界同时使用了可达终点不高于 \(M\)，以及 \(k_w\ge k_z\) 沿路径成立。

对 canonical 下闭集 \(B\) 中的点 \(x\) 和坐标 \(i\)，记 \(\theta_i(x)\) 为通过 \(x\) 的第 \(i\) 方向纤维顶端。纤维完整包含从该方向坐标零到顶端的所有点，故任何函数 \(a\) 都满足

\[
\sum_{y\in B}b(y)a(y)
=\sum_{i=1}^d\sum_{x\in B}a(\theta_i(x)).
\tag{6}
\]

由于 \(\theta_i(x)\ge x\) 逐坐标成立、全部生成元权重为正，必有 \(k_{\theta_i(x)}\le k_x\)。令 \(a=\tau\)，于是

\[
T
=\sum_{i=1}^d\sum_{x\in B}\tau_{\theta_i(x)}
\le\sum_{i=1}^d\sum_{x\in B}\min(k_x,h_*)
=d\sum_{w\in A}\min(k_w,h_*).
\]

取 \(f_*=\min\operatorname{PF}(S)\)，则其终点满足 \(k_{f_*+m}=h_*\)。由 (4)，最后一项不超过 \(d(n-n_{f_*})\)；又因 \(n_f\) 随 \(f\) 单调不减，\(n-n_{f_*}=\max_f(n-n_f)\)。这完成 (1) 的直接证明。

原提交的逐层证明也有效。令

\[
N_h=|\{w:k_w\ge h\}|,
\qquad
t_h=|\{z\text{ 为终点}:k_z\ge h\}|,
\qquad
V_h=\{w:\tau_w\ge h\}.
\]

则由 (4) 有精确式

\[
R_{\rm gap}=\sum_{h\ge1}N_ht_h
+|\{(w,z):k_w>k_z,\ r_w<r_z\}|.
\tag{7}
\]

这里第二项中的 \(z\) 遍历终点。(6) 给出 \(b(V_h)\le dN_h\)；若 \(V_h\ne\varnothing\)，(5) 强迫 \(t_h\ge1\)，故逐层都有 \(b(V_h)\le dN_ht_h\)。求和得到原桥接界。更强的 (1) 只需保留 \(t_h\) 是否为零的信息。

## 尖锐常数族的解析复核

固定整数 \(u\ge1\)、\(d\ge2\)，令

\[
\kappa=d-1,
\qquad m=u+d=u+\kappa+1,
\qquad a=2m+1,
\qquad c=(2u+1)m,
\qquad S=\langle m,a\rangle\cup[c,\infty).
\tag{8}
\]

该并集是加法子幺半群且余有限。小于 \(c\) 的元素来自 \(\langle m,a\rangle\)。由于 \(a\equiv1\pmod m\)，剩余类 \(r\) 的最小双生成元表示至少使用 \(r\) 个 \(a\)。又有

\[
ua<c,
\qquad (u+1)a>c+m-1.
\]

因此 Apéry 集恰为

\[
A=\{ia:0\le i\le u\}
\cup\{c+r:u+1\le r\le m-1\}.
\tag{9}
\]

尤其 \(c-1\notin S\)，所以 (8) 中 \(c\) 确为 conductor。高点 \(c+r<c+m\) 不能使用另一高点作真分解，因为其余正项至少为 \(m\)；仅使用 \(m,a\) 也不可能，因为 \(r>u\)。它们都是最小生成元，且除它们与 \(m,a\) 外没有其他最小生成元。因此 \(e=\kappa+2=d+1\)。

所有 Apéry 分解在本族均唯一：低点为主轴 \(ia\)，高点为各自单位向量。全图是从原点出发的主轴链和 \(\kappa\) 条高点单边；从任何非零主轴点只能到达终点 \(ua\)，从高点只能到达自身。因此终点数为 \(d\)，且

\[
k_{ia}=2u+1-2i,
\qquad r_{ia}=m-i-1,
\quad 0\le i\le u;
\qquad k_{c+r}=0.
\tag{10}
\]

主轴终点的层数为一，其余终点层数为零；原点可达所有终点，故 \(\tau_0=0\)。其余主轴点的 \(\tau\) 都为一，高点的 \(\tau\) 为零。相应纤维重数为

\[
b(0)=0,
\quad b(ia)=\kappa\ (1\le i<u),
\quad b(ua)=m,
\quad b(c+r)=\kappa+2.
\]

所以

\[
\boxed{T=\kappa(u-1)+m=du+1.}
\tag{11}
\]

式 (2) 给出 \(n=(u+1)^2\)。唯一有非零尾损的 pseudo-Frobenius 元素是 \(f_0=ua-m\)：由 (10)，全部低点的剩余亏损都不小于 \(r_{ua}=\kappa\)，故 (4) 没有额外指示量，每个低点贡献一，合计 \(u+1\)。所有高终点对应的 \(f\) 都大于 \(\max L=ua\)，尾损为零。因此

\[
\boxed{
R_{\rm gap}=\max_f(n-n_f)=u+1,
\qquad
\frac{T}{R_{\rm gap}}
=d-\frac{d-1}{u+1}\longrightarrow d.
}
\tag{12}
\]

固定 \(d\ge2\) 并让 \(u\to\infty\)，可对任意小于 \(d\) 的拟议常数产生违反该加强界的实际半群。本族每个有限成员都严格低于 \(d\)；尖锐性指最优普遍常数，不宣称有限成员取等。

本族还可精确算得

\[
g=u(u+1)+\kappa(2u+1),
\qquad W=\kappa u^2+u+1>0,
\]

\[
K=\kappa\sum_{i=1}^{u-1}(2u+1-2i)+m
=\kappa u^2+u+1,
\qquad L_q^A=\kappa u(u-1).
\]

残数加权和为

\[
\begin{aligned}
R_{\rm res}
&=\kappa\sum_{i=1}^{u-1}(m-i-1)
+m\kappa
+(\kappa+2)\frac{\kappa(\kappa-1)}2\\
&=\frac{\kappa m(m-1)}2=Q.
\end{aligned}
\]

于是 \(H=0\)、\(W=K\)。该族不产生实际 \(H>0\)，也不是 Wilf 反例。

## 加法偏移与未计入重叠

对 \(w\in A\) 及终点 \(z\)，令 \(a_s\) 是剩余类 \(s\) 的 Apéry 最小元，并定义

\[
\eta(w,z)=\frac{a_{[z-w]_m}-(z-w)}m.
\]

因为 \(w+a_{[z-w]_m}\in S\) 且与 \(z\) 同余，Apéry 最小性给出 \(w+a_{[z-w]_m}\ge z\)，所以 \(\eta\) 是非负整数。\(\eta=0\) 等价于 \(z-w\in S\)：其中反向蕴含还使用了 \(z-m\notin S\)，从而 \(z-w\in S\) 必已是相应剩余类的 Apéry 元素。这又等价于全图可达。

\(w\) 所在类的全部缺口是 \(x=w-jm\)，\(1\le j\le q_w:=\lfloor w/m\rfloor\)。对 \(f=z-m\)，有

\[
f-x=a_{[z-w]_m}+(j-1-\eta(w,z))m.
\]

故缺口被 \(f\) 的反射覆盖当且仅当 \(j>\eta(w,z)\)。于是

\[
O=\sum_{w\in A}
\left(\sum_z(q_w-\eta(w,z))_+-q_w\right).
\tag{13}
\]

令 \(t_0(w)=|\{z:\eta(w,z)=0\}|\)，则每个节点可达终点保证 \(t_0(w)\ge1\)，从而

\[
O_0=\sum_w(t_0(w)-1)q_w\ge0,
\qquad
E=\sum_{w,z:\,\eta(w,z)>0}(q_w-\eta(w,z))_+\ge0,
\qquad O=O_0+E.
\tag{14}
\]

本族每个非零 Apéry 点恰可达一个终点，原点的 \(q_0=0\)，所以 \(O_0=0\)。由已复核的缺口覆盖恒等式

\[
W=(d-\operatorname{type}(S))n+R_{\rm gap}+O
\]

及本族 \(\operatorname{type}(S)=d\)，得到

\[
\boxed{E=O=\kappa u^2,
\qquad \frac ET=\frac{\kappa u^2}{du+1}\longrightarrow\infty.}
\tag{15}
\]

这否定的是用固定倍数 \(T\) 控制遗漏重叠 \(E\) 的设想。它没有否定 (1)，也没有否定其他使用完整 \(\eta\) 数据的补偿方式。

## 独立计算边界与剩余问题

一次标准库整数计算从 (8) 的成员判定独立构造最小生成元、每个剩余类的最小值、canonical 分解、全图终点与残余层数，并直接枚举缺口覆盖。计算没有调用作者的检查函数。六个参数点同时通过 (3)、(11)–(15) 与 \(H=0\) 的交叉检查：

| \(u\) | \(d\) | \(m\) | \(T\) | \(R_{\rm gap}\) | \(E\) | \(W\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2 | 3 | 3 | 2 | 1 | 3 |
| 2 | 2 | 4 | 5 | 3 | 4 | 7 |
| 3 | 2 | 5 | 7 | 4 | 9 | 13 |
| 5 | 3 | 8 | 16 | 6 | 50 | 56 |
| 8 | 5 | 13 | 41 | 9 | 256 | 265 |
| 20 | 2 | 22 | 41 | 21 | 400 | 421 |

这些计算只作独立实现核验；无限参数与普遍桥接界由上面的解析证明覆盖。

另外直接从生成元重构 \(S=\langle14,22,23,57,61,62,63\rangle\)，得到 \(\operatorname{PF}(S)=\{43,47,48,49,52,53,54,55\}\)、\(R_{\rm gap}=11\)、\(\max_f(n-n_f)=5\)，而所有终点层数均为零，因此 \(T=0\)。这独立确认正文关于不存在普遍正比例下界 \(T\ge\alpha R_{\rm gap}\)（\(\alpha>0\)）的反例。

完成正文逐式检查后，也阅读了 [terminal-carry-check.py](terminal-carry-check.py)。其成员闭包、最小生成元判定、逐类 \(\eta\) 覆盖判定与精确层数计数均与定义一致；[保存数据](terminal-carry-verification.json) 的缺口—终点比较数合计确为 42,996。作者的四个固定样本加六个族成员之完整批次没有在本次复核中第二次运行；独立重新构造的是上表六例和上述 \(m=14\) 例。

最后，Wilf 精确式仍是

\[
W=(L_q^A-H)+T.
\]

当 \(L_q^A-H<0\) 时，要恢复非负性需要的是 \(T\ge H-L_q^A\)；(1) 提供的是 \(T\) 的上界。它还可改写成 \(L_q^A\ge K-d\max_f(n-n_f)\)，但未知的 \(K\) 仍在右侧。因此不能据此把递推充分条件升级为一般定理，也不能把 \(T/R_{\rm gap}\) 的尖锐性误读为 Wilf 猜想已闭合。
