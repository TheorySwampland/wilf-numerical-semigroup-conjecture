# 二支撑平移核的共享预算与有限约化

记录日期：2026-09-07。本批完整阅读 [探索入口](../ENTRY.md)，在已审 [二支撑平移核预算](two-support-core-budget.md) 上保留三个环境平面与三条原纯轴的共享成本。本文证明：对任意非空二支撑平移核，共享总额 \(\mathcal B_E\le123\)；若原几何预算严格负，则核最高次数至多十九、环境平移次数至多三十七、原纯轴长至多四十九，联合点数界为原 \(m\le2212\)。这将旧稿的 \(6953\) 必要界收紧，但没有完成新有限域的算术证书。

另有两个不要求任何大小上界的几何充分条件：某条原轴的两个混合投影截距之差至少十六，或某个环境平面的最高次数比相应核截面至少高十九时，均有 \(C-J_{\rm ax}\ge12\)。这些条件不使用 \(221\) 值的唯一表达性，也不假定三个此类值均唯一表达。

**审查状态：作者全文自读与唯一构造参与者全文交审均通过；未参与构造者的[独立全文终审](review-two-support-core-joint-budget.md)已完成，结论为 PASS。** 全文审查覆盖四十二个编号公式、未编号行长恒等式、全部证明及有限重建，不把先前局部纸面反审替代为成稿后的全文审查。

## 原域与核

设 \(S\) 为四生成元数值半群，全部最小生成元为 \(m,\lambda_1,\lambda_2,\lambda_3\)，其中 \(m\) 为实际 multiplicity，\(\lambda_i>m\)。在全部三个非 multiplicity primitive 坐标上取一份完整下闭 canonical Apéry 截面 \(B\subseteq\mathbb N^3\)。它含原点和全部单位点，\(|B|=m\)，实际权重 \(\lambda\cdot y\) 遍历完整 \(\operatorname{Ap}(S,m)\)。记

\[
\begin{aligned}
b_B(y)&=\sum_{i:y+e_i\notin B}(y_i+1),\\
h_B(y)&=\max_{z\in B,\ z\ge y}(|z|-|y|),\\
C&=\sum_Bb_Bh_B,\qquad
J_{\rm ax}=\sum_B(|\operatorname{supp}(y)|-1)_+,\\
W&=4|S\cap[0,c(S))|-c(S)\ge C-J_{\rm ax}.
\end{aligned}
\tag{1}
\]

最后一个原半群接口来自 [整数层预算](carry-bound.md) 与 [轴进位消去](axis-carry-bound.md)：对同一原 Apéry 集，\(W=K-H\)、\(K\ge C\)、\(H\le J_{\rm ax}\)。以下几何不等式只要求 \(B\) 有限下闭并含全部单位点；回到 Wilf 时才使用实际半群条件。

定义平移核

\[
E=\{u\in\mathbb N^3:u+(1,1,1)\in B\}.
\qquad
(2,2,2)\notin B
\Longleftrightarrow
|\operatorname{supp}(u)|\le2\quad(u\in E).
\tag{2}
\]

等价关系来自下闭性：核若含任意三支撑点，便含 \((1,1,1)\)。本文从现在起假设 \((2,2,2)\notin B\) 且 \(E\ne\varnothing\)，所以 \(0\in E\)，每个核点的支撑至多为二。**共享量 \(\mathcal B_E\)、核次数及本文的两个几何充分条件只在这个非空核范围内定义。** 若 \(E=\varnothing\)，原 \(B\) 没有三支撑点，实际半群已由 [原二支撑定理](two-support-budget.md) 支付；这不等于声称该空核分支的每个抽象形状都满足 \(C\ge J_{\rm ax}\)。

记核轴长、核最高次数及零轴数为

\[
a_i=\max\{a:ae_i\in E\},\qquad
T=\max_E|u|,\qquad
z=\#\{i:a_i=0\}.
\tag{3}
\]

对 \(i<j\)，分别定义正核面、含核轴的截面和原环境正面：

\[
\begin{aligned}
K_{ij}&=\{(x,y):(x+1)e_i+(y+1)e_j\in E\},\\
D_{ij}&=\{(x,y):xe_i+ye_j\in E\},\\
P_{ij}&=\{(x,y):(x+1)e_i+(y+1)e_j\in B\},
\qquad D_{ij}\subseteq P_{ij}.
\end{aligned}
\tag{4}
\]

所有二维坐标均在 \(\mathbb N^2\) 中。\(K_{ij}\) 可为空，而 \(D_{ij}\) 与 \(P_{ij}\) 总含原点。环境包含关系由核点还原到三支撑点后，把剩余原坐标降到零得到。

对非空二维下闭集 \(K\)，记 \(L_K=\max_K(x+y)\)。对全部 \(i\ne j\) 定义有向核投影截距，并设

\[
\begin{aligned}
b_{ij}&=\max\bigl(\{a\ge1:ae_i+e_j\in E\}\cup\{0\}\bigr),\\
q_i&=\max_{j\ne i}b_{ij},\qquad
\delta_i=a_i-q_i\ge0,\qquad d=\max_i\delta_i,\\
D&=\max\bigl(\{0\}\cup\{L_{K_{ij}}:K_{ij}\ne\varnothing\}\bigr),\\
t_{ij}&=L(D_{ij})
=\max\bigl(\{a_i,a_j\}\cup
\{L_{K_{ij}}+2:K_{ij}\ne\varnothing\}\bigr),\\
T&\le\max(D+d+1,D+2).
\end{aligned}
\tag{5}
\]

非空 \(K_{ij}\) 的两条轴初段点数恰为 \(b_{ij},b_{ji}\)，所以 \(q_i\le D+1\)；核轴点次数至多 \(D+d+1\)，正核面还原到核后的点次数至多 \(D+2\)，证明最后一行。若全部正核面为空，则 \(D=0,q_i=0\)，直接有 \(T=d\)，所写上界仍成立。

全部正核面为空且三条核轴都正时，原半群已由 [正三臂核定理](positive-branched-core.md) 支付；有零核轴时，整个核包含于一个坐标平面，已由 [平面核定理](planar-core.md) 支付。本文仍在几何论证中保留这些非空退化核，以保证界的范围完整；不能把已有算术支付误写为其抽象核自动非负。

## 正核面的已分配预算

对非空二维有限下闭集 \(K\)，高度均按坐标偏序定义。记

\[
\begin{aligned}
h_K(x,y)&=\max_{\substack{(u,v)\in K\\u\ge x,\ v\ge y}}(u+v-x-y),\\
N_K&=|K|,\qquad H_K=\sum_Kh_K,\qquad
v_K=\#\max K,\qquad n_{1,K}=\#\{u\in K:h_K(u)=1\},\\
M_K&=\#\{(x,0)\in K\}+\#\{(0,y)\in K\},\\
A_K^{(3)}&=\sum_Kh_K\bigl[(x+3)\mathbf1_{(x+1,y)\notin K}
+(y+3)\mathbf1_{(x,y+1)\notin K}\bigr],\\
\Phi_K&=\sum_K(2h_K-3)_+,\\
U_K&=2H_K+A_K^{(3)}-3N_K-2M_K
=\Phi_K+A_K^{(3)}-3v_K-n_{1,K}-2M_K.
\end{aligned}
\tag{6}
\]

最后一个恒等式逐点区分高度零、一、至少二：它们对 \(2H-3N\) 的贡献分别为 \(-3,-1,2h-3\)。空面规定 \(N,H,M,A^{(3)},U\) 为零，不为其定义极大点数或最高次数。

下面重述并解释所需二维界。令 \(\mathcal D(v)=\sum_{r=1}^{\max(v-3,0)}r^2\)。则

\[
\begin{aligned}
A_K^{(3)}&\ge3(M_K-2v_K),\\
K&\supseteq\Delta_{v_K-1},\qquad
v_K\le L_K+1,\qquad M_K\ge L_K+v_K+1,\\
\Phi_K&\ge(L_K-1)^2+\mathcal D(v_K),\qquad
n_{1,K}\le L_K\quad(L_K\ge1),
\qquad \Delta_s=\{(x,y):x+y\le s\}.
\end{aligned}
\tag{7}
\]

第一行可从正行长 \(\ell_0\ge\cdots\ge\ell_\rho\ge1\)、\(\ell_{\rho+1}=0\) 直接得到。对每个等长行块，设行长为 \(\ell\)、行数为 \(\tau\)，边界和准确为

\[
A_K^{(3)}
=\sum_{\text{等长行块 }(\ell,\tau)}(\ell+2)\binom{\tau}{2}
+\sum_{j=0}^{\rho}(j+3)\binom{\ell_j-\ell_{j+1}}{2}.
\]

行末点只能在等长块内向上延伸，北缺边点只能在本行向右延伸，分别给出这两个等差和。全部权重至少三，且 \(\binom r2\ge r-1\) 对正整数 \(r\) 成立；行块数与正落差数均为 \(v_K\)，所以得到 \(3(M_K-2v_K)\)。

把极大点按横坐标递增排列，第 \(j\) 个极大点至少为 \((j-1,v_K-j)\)，强制包含 \(\Delta_{v_K-1}\)。若第 \(j\) 个极大点次数为 \(L_K\)，它右方和上方的其余极大点分别使最大横、纵坐标至少再增加 \(v_K-j\)、\(j-1\)，故两个轴初段点数之和至少为 \(L_K+v_K+1\)。

对高度增补，取原点到一个最高次数点的单调路径。\(L_K\ge1\) 时，路径的 \(\Phi\) 和至少为 \((L_K-1)^2\)，其中 \(L_K=1\) 时为空贡献。当 \(v_K\ge2\) 时，强制三角形 \(\Delta_{v_K-1}\) 的全部 \(\Phi\) 和为 \(\sum_{r=1}^{v_K-2}r^2\)，路径与它的交集按三角形自身高度计算贡献 \((v_K-2)^2\)。扣除这一次重计，得到 \(\mathcal D(v_K)\)；\(v_K=1\) 时增补为空。高度一层是 \(\Delta_{L_K-1}\) 中的反链，所以至多有 \(L_K\) 个点。

代入 (6)，对于 \(L=L_K\ge1,v=v_K\)，\(U_K\ge L^2-2L+2+\mathcal D(v)-8v\)。整数函数 \(\mathcal D(v)-8v\) 的前五项为 \(-8,-16,-24,-31,-35\)，随后前向差为 \((v-2)^2-8>0\)，故最小值为 \(-35\)。保留 \(v\le L+1\) 时，\(L=1,2,3,4\) 分别给出 \(-15,-22,-26,-25\)；\(L\ge5\) 的二次界从 \(-18\) 递增。\(L=0\) 的单点形状直接给 \(U=-7\)，不使用路径平方。于是

\[
\begin{aligned}
U_K&\ge-26,\qquad U_K\ge L_K^2-2L_K-33
\quad(K\ne\varnothing),\\
\sum_{i<j}U_{K_{ij}}
&\ge G(D):=\max(-78,D^2-2D-85).
\end{aligned}
\tag{8}
\]

这里常数 \(-26\) 由 \(K=\Delta_3\) 实现。求和时若有 \(r\in\{1,2,3\}\) 个非空面，一个最高次数面使用二次界，其余 \(r-1\) 个面各使用 \(-26\)，得到至少 \(D^2-2D-33-26(r-1)\ge D^2-2D-85\)；全部非空面共同至少为 \(-26r\ge-78\)。若 \(r=0\)，则 \(D=0\)、总和为零，两条下界仍成立，无须选择不存在的最大面。证明没有假定三个面都非空，也没有假定它们都是完整三角形。

## 核轴与共享总额

对第 \(i\) 条核轴，记 \(h_i(a)=h_E(ae_i)\)，其中 \(h_E(u)=\max_{v\in E,\ v\ge u}(|v|-|u|)\)。其在原三支撑部分的容量准确为

\[
C_i^E=\sum_{a=1}^{a_i}
\left[(a+2)\mathbf1_{a=a_i}
+2\sum_{j\ne i}\mathbf1_{a>b_{ij}}\right]h_i(a).
\tag{9}
\]

核轴点对应原三支撑点 \(ae_i+(1,1,1)\)，因此本轴缺边权为 \(a+2\)，外向缺边权为二。轴端的核高度可能正，不能省掉本轴端项。零轴的和为空，容量为零。

记原三支撑部分的净容量为 \(\kappa_E\)。每个核点还原后需求为二，而正核面在剩余方向的边权为二，故按核原点、核纯轴和正核面准确分拆：

\[
\begin{aligned}
\kappa_E
&=\sum_{u\in E}\left[\sum_{i:u+e_i\notin E}(u_i+2)\right]h_E(u)-2|E|\\
&=2zT-2+\sum_i(C_i^E-2a_i)
+\sum_{i<j}(2H_{K_{ij}}+A_{K_{ij}}^{(3)}-2N_{K_{ij}}).
\end{aligned}
\tag{10}
\]

三个 \(D_{ij}\) 各计核原点一次、每条核轴两次、每个正面一次。因此

\[
\begin{aligned}
\sum_{i<j}|D_{ij}|&=3+2\sum_i a_i+\sum_{i<j}N_{K_{ij}},\\
\kappa_E-\sum_{i<j}|D_{ij}|
&=2zT-5+\sum_i(C_i^E-4a_i)
+\sum_{i<j}(U_{K_{ij}}+2M_{K_{ij}}).
\end{aligned}
\tag{11}
\]

令 \(\{j,k\}=\{1,2,3\}\setminus\{i\}\)。所需核轴补偿为

\[
C_i^E-4a_i\ge-2(b_{ij}+b_{ik})+f(\delta_i),
\qquad
f(\delta)=2\delta^2-6\delta\ge-4
\quad(\delta\in\mathbb N).
\tag{12}
\]

为完整核对端点，固定该轴，令两投影长 \(p\ge c\)、轴长 \(n=p+\delta\)、差 \(r=p-c\)。若 \(\delta\ge1\)，仅计两个外方向的缺边，利用 \(h_i(a)\ge n-a\)，得到

\[
C_i^E\ge\delta(\delta-1)+(\delta+r)(\delta+r-1).
\qquad
C_i^E-\bigl[4n-2(p+c)+f(\delta)\bigr]
\ge r(r+2\delta-3)\ge0.
\tag{13}
\]

在 \(\delta=1\) 时最后一项是 \(r(r-1)\)，因整数性仍非负；该分支包括 \(p=c=0,n\ge1\)。若 \(\delta=0,p>0\)，投影端正核点强制 \(h_i(a)\ge p+1-a\)，所以

\[
C_i^E\ge r(r+1)+p+2.
\qquad
C_i^E-\bigl[4p-2(p+c)\bigr]
\ge r(r-1)+p+2>0.
\tag{14}
\]

第一项来自低投影侧缺边，第二项来自本轴端的权重 \(p+2\) 与至少一的高度。若 \(p=n=0\)，轴为空，(12) 是 \(0\ge0\)。以上覆盖全部零轴、零投影和轴端。

定义核决定的共享总额

\[
\boxed{
\mathcal B_E
=\sum_{i<j}|D_{ij}|+\sum_{i<j}t_{ij}+8-\kappa_E
\le13+\sum_{i<j}t_{ij}-2zT
-\sum_{i<j}U_{K_{ij}}-\sum_i f(\delta_i).
}
\tag{15}
\]

证明是把 (12) 代入 (11)：六个有向投影长之和恰为 \(\sum M_{K_{ij}}\)，故其费用与 (11) 中的 \(2\sum M_K\) 准确抵消。核原点常数留下 \(8+5=13\)。这里保留每个核实际的截面大小、次数与净容量；\(\mathcal B_E\) 不依赖随后选择的原环境面或原纯轴延伸。

**引理 1（共享总额的统一界）。** 对本文全部非空二支撑核，无须假设 \(C<J_{\rm ax}\)，都有 \(\mathcal B_E\le123\)。

先设 \(d=0\)。此时每条 \(\delta_i=0\)，所以 **\(\sum_i f(\delta_i)=0\)**。用 (5)、(8)、\(\sum t_{ij}\le3T\) 和 \(2zT\ge0\)，

\[
\mathcal B_E\le19+3D-G(D)
\le
\begin{cases}
97+3D\le106,&0\le D\le3,\\
104+5D-D^2\le108,&D\ge4.
\end{cases}
\tag{16}
\]

分界准确：\(D\le3\) 时 \(G(D)=-78\)，\(D\ge4\) 时 \(G(D)=D^2-2D-85\)。后一二次式从整数 \(D=4\) 起递减，最大值为 \(108\)。这里没有把零尾长的准确总和误降为 \(-8\)。

再设 \(d\ge1\)。选一条达到 \(d\) 的核轴，其余两轴用 \(f\ge-4\)，于是 \(\sum f\ge2d^2-6d-8\)；同时 \(T\le D+d+1\)。整数函数 \(-2d^2+9d\) 在 \(d=2\) 达到最大值十，故

\[
\begin{aligned}
\mathcal B_E
&\le24+3D-G(D)-2d^2+9d\\
&\le
\begin{cases}
112+3D\le121,&0\le D\le3,\\
119+5D-D^2\le123,&D\ge4.
\end{cases}\\
&\boxed{\mathcal B_E\le123.}
\end{aligned}
\tag{17}
\]

第二分支同样从 \(D=4\) 起递减。全空正面时 \(D=0\) 已在两种 \(d\) 分支中覆盖；单点核 \(E=\{0\}\) 则直接有 \(\mathcal B_E=13\)。本文只证明 \(123\) 是有效统一上界，不声称它锐利。证毕。

## 环境平面的路径费用

对非空二维下闭环境面 \(P\)，定义

\[
\begin{aligned}
\beta_P(x,y)&=1+(x+2)\mathbf1_{(x+1,y)\notin P}
+(y+2)\mathbf1_{(x,y+1)\notin P},\\
A_P^{(2)}&=\sum_P(\beta_P-1)h_P,\qquad
Q_P=\sum_P(h_P-1)_+,\qquad v_P=\#\max P,\\
F(P)&=\sum_P\beta_Ph_P-|P|=Q_P+A_P^{(2)}-v_P.
\end{aligned}
\tag{18}
\]

最后一个恒等式来自高度零点恰为极大点。将 \(u=(x,y)\in D_{ij}\) 嵌入核，写作 \(\iota_{ij}u=xe_i+ye_j\)。原环境点到三支撑部分的最大距离为 \(h_E(\iota_{ij}u)+1\)，而新增外方向后继使边界重数由 \(\beta_P\) 降为 \(\beta_P-1\)。所以其净容量和完整原域分解为

\[
\begin{aligned}
g_{ij}(P)
&=F(P)-\sum_{u\in D_{ij}}h_P(u)\\
&\quad+\sum_{u\in D_{ij}}(\beta_P(u)-1)
\bigl(h_E(\iota_{ij}u)+1-h_P(u)\bigr)_+,\\
C-J_{\rm ax}&=C_{\rm pure}^B+\kappa_E+\sum_{i<j}g_{ij}(P_{ij}).
\end{aligned}
\tag{19}
\]

\(C_{\rm pure}^B\) 是原完整 \(B\) 的全部非零纯轴容量。\(D_{ij}\) 外的环境点不能到达核，否则核下闭性会强制其属于 \(D_{ij}\)。核轴与核原点处可能由另一核平面提高高度，因此此处始终使用整个 \(h_E\)，不以二维 \(h_{D_{ij}}\) 替代。原点容量为零，原纯轴需求为零，原二支撑点需求为一，原三支撑点需求为二，证明第二行。

对任意非空 \(D\subseteq P\)，令 \(t=L(D)\)、\(L=L(P)\)、\(k=L-t\ge0\)。逐点在 \(D\) 内扣除高度，得到

\[
\begin{aligned}
F(P)-\sum_Dh_P
&=-|D|+Q_{P\setminus D}+A_P^{(2)}
-\#(\max P\setminus D),\\
Q_{P\setminus D}
&\ge\binom{k-1}{2}\quad(k\ge1),\qquad
\#(\max P\setminus D)\le L+1.
\end{aligned}
\tag{20}
\]

这里 \(Q_{P\setminus D}\) 只是把 \((h_P-1)_+\) 在该点集上求和，不更换高度。最高次数路径中次数大于 \(t\) 的点都在 \(D\) 外，其高度至少依次为 \(k-1,\ldots,0\)，给出路径组合数；\(k=1,2\) 时该数均为零。\(k=0\) 则直接使用 \(Q_{P\setminus D},A_P^{(2)}\ge0\)。

定义非负路径费用

\[
\Psi(k)=
\begin{cases}
2,&k=0,\\
(k-2)(k-3)/2,&k\ge1.
\end{cases}
\qquad
g_{ij}(P_{ij})\ge-|D_{ij}|-t_{ij}-3+\Psi(k_{ij}),
\quad k_{ij}=L(P_{ij})-t_{ij}.
\tag{21}
\]

当 \(k\ge1\)，(20) 的额外项准确为 \(-t+k(k-5)/2=-t-3+\Psi(k)\)；当 \(k=0\)，直接下界为 \(-|D|-t-1\)，所以需取 \(\Psi(0)=2\)。小端点 \(\Psi(0),\Psi(1),\Psi(2),\Psi(3)\) 依次为 \(2,1,0,0\)。还原 (19) 的非负增高项不会降低该界。

将三面相加，得到

\[
\begin{aligned}
C-J_{\rm ax}
&\ge C_{\rm pure}^B+\sum_{i<j}\Psi(k_{ij})-\mathcal B_E-1,\\
C<J_{\rm ax}
&\Longrightarrow
C_{\rm pure}^B+\sum_{i<j}\Psi(k_{ij})\le\mathcal B_E.
\end{aligned}
\tag{22}
\]

第二行使用所有量的整数性。这是一份共享总额，不能让三个面各自独立使用完整 \(\mathcal B_E\) 后再相加。

## 原纯轴的投影差费用

定义原有向混合截距、原全部混合投影及原轴长：

\[
\begin{aligned}
p_{ij}^B&=\max\{a\ge1:ae_i+e_j\in B\},\\
p_i&=\max(p_{ij}^B,p_{ik}^B)
=\pi_i^B:=\max\{v_i:v\in B,\ |\operatorname{supp}(v)|\ge2\},\\
r_i&=|p_{ij}^B-p_{ik}^B|,\qquad
n_i^B=\max\{a:ae_i\in B\},\qquad
\varepsilon_i=n_i^B-p_i\ge0.
\end{aligned}
\tag{23}
\]

这里 \(\{j,k\}=\{1,2,3\}\setminus\{i\}\)。非空核保证 \((1,1,1)\in B\)，故所有 \(p_{ij}^B\ge1\)。对任意含第 \(i\) 坐标的混合点，保留第 \(i\) 坐标、把另一个正坐标降到一、其余坐标降到零，便得到某个 \(ae_i+e_j\in B\)。这证明 \(p_i=\pi_i^B\)，包括来自三支撑点的投影。

为明确原高度，记全部混合点在该纯轴上方的最高次数为

\[
\begin{aligned}
d_i^B(a)&=\max\bigl(\{0\}\cup
\{|v|:v\in B,\ |\operatorname{supp}(v)|\ge2,\ v_i\ge a\}\bigr),\\
c_i^B(n)&=\sum_{a=1}^{n}
\left[(a+1)\mathbf1_{a=n}+
\sum_{j\ne i}\mathbf1_{a>p_{ij}^B}\right]
\bigl(\max(n,d_i^B(a))-a\bigr),\\
C_{\rm pure}^B&=\sum_i c_i^B(n_i^B).
\end{aligned}
\tag{24}
\]

这从原 \(b_B,h_B\) 逐点恢复容量，保留本轴端以及全部三支撑点可能提高的混合高度。下面只取其中有保证的下界。

固定该轴，设两个截距为 \(p\ge c\ge1\)、差为 \(r=p-c\)、轴长 \(n=p+\varepsilon\)。若 \(\varepsilon\ge1\)，计两个外方向的缺边并使用 \(h_B(ae_i)\ge n-a\)，得到

\[
c_i^B(n)\ge
\binom{\varepsilon}{2}+\binom{\varepsilon+r}{2}
=\varepsilon(\varepsilon-1)+\binom{r+1}{2}+(\varepsilon-1)r.
\tag{25}
\]

外缺边在 \(a>p\)、\(a>c\) 分别出现，原边权各为一；同一点的两个缺边可同时计入边界重数。若 \(\varepsilon=0\)，高投影端混合点 \(pe_i+e_j\in B\) 强制 \(h_B(ae_i)\ge p+1-a\)。低投影侧缺边给出一个等差和，本轴端另有权重 \(p+1\) 和至少一的高度：

\[
c_i^B(p)\ge\binom{r+1}{2}+p+1.
\tag{26}
\]

即使 \(r=0\)，本轴端项仍存在，不能把零尾长视为下一条尾长分支的简单代入。

**引理 2（原轴投影差补偿）。** 令

\[
\boxed{
\Gamma_i=
\varepsilon_i(\varepsilon_i-1)+\binom{r_i+1}{2}
+(\varepsilon_i-1)_+r_i
+\mathbf1_{\varepsilon_i=0}(p_i+1).
\qquad C_{\rm pure}^B\ge\sum_i\Gamma_i.
}
\tag{27}
\]

证明即 (25)、(26)。全部 \(\Gamma_i\ge0\)，且 \(\Gamma_i\ge\varepsilon_i(\varepsilon_i-1)\)、\(\Gamma_i\ge\binom{r_i+1}{2}\)。三条原轴互不相交，所以它们的费用可以相加；它们没有与正核面或环境面容量共用同一原点。

**定理 3（共享必要界）。** 对本文全部非空二支撑核，

\[
\boxed{
\begin{aligned}
C-J_{\rm ax}
&\ge\sum_i\Gamma_i+\sum_{i<j}\Psi(k_{ij})-\mathcal B_E-1,\\
C<J_{\rm ax}
&\Longrightarrow
\sum_i\Gamma_i+\sum_{i<j}\Psi(k_{ij})
\le\mathcal B_E\le123.
\end{aligned}
}
\tag{28}
\]

证明由 (17)、(22)、(27) 直接相接。该式保留各核实际截面与净量、各环境面增长、各原轴投影差和零尾长端点；原纯轴与三个面共同使用一个上界。

## 两个无限子类

**推论 4（投影差或环境增长）。** 对本文的任意非空二支撑核，若某个 \(i\) 有 \(r_i\ge16\)，或某个坐标对有 \(k_{ij}\ge19\)，则

\[
\boxed{
r_i\ge16\ \text{或}\ k_{ij}\ge19
\quad\Longrightarrow\quad C-J_{\rm ax}\ge12.
}
\tag{29}
\]

因为 \(\binom{17}{2}=136\)、\(\Psi(19)=136\)，且 \(\Psi\) 从整数三起递增，相应单项费用至少 \(136\)，其他费用非负。由 (28)、\(\mathcal B_E\le123\)，原预算至少为 \(136-123-1=12\)。这不要求预先有 \(C<J_{\rm ax}\)，也没有假设核或其他环境面的大小受限。用于实际 canonical 截面，再由 (1) 得 \(W\ge12\)。两个几何子类均无界，例如固定核并让一个环境方向的投影或环境最高次数继续增长，均会满足相应条件；这里不为每个抽象延伸声称实际半群实现。

## 负预算核的十九次截止

为了给出点数界，以下假设 \(C<J_{\rm ax}\)。先恢复旧稿的无界核支付，而保留 (5) 的精确次数上界供端点加强。

由 (15)、(22)、\(\Psi\ge0\)，并使用 (8) 的二次下界、\(\sum_i f(\delta_i)\ge2d^2-6d-8\) 以及较弱的 \(T\le D+d+2\)，得到

\[
\begin{aligned}
C-J_{\rm ax}
&\ge D^2-5D+2d^2-9d-113\\
&=3\left(D-\frac{2(u-1)}3\right)^2
+\frac{2u^2-19u-343}{3},
\qquad u=D+d.
\end{aligned}
\tag{30}
\]

这里的 \(-113\) 为核与环境常数 \(-14\)、两面及二次界的 \(-85\)、两轴的 \(-8\)、次数替换的 \(-6\) 之和。即使 \(d=0\)，上面故意使用较弱的 \(\sum f\ge-8\) 仍有效；这与证明 (16) 时保留准确零值不同。若所有正面为空，(8) 已单独保证所用二次总界。

完成平方后的第二项在 \(u=19\) 为六，其前向差为 \((4u-17)/3>0\)，所以

\[
D+d\ge19\Longrightarrow C-J_{\rm ax}\ge6,
\qquad
C<J_{\rm ax}\Longrightarrow D+d\le18.
\tag{31}
\]

现在回到精确 (5)。若 \(d\ge1\)，则 \(T\le D+d+1\le19\)。若 \(d=0\) 且 \(T\ge20\)，由 \(T\le D+2\) 与 \(D\le18\) 必有 \(D=18\)，而 (30) 此时给出 \(18^2-5\cdot18-113=121>0\)，矛盾。因此

\[
\boxed{C<J_{\rm ax}\Longrightarrow T\le19.}
\tag{32}
\]

按核原点、三条核轴与三个双正面计数，继而有

\[
\boxed{
|E|\le1+3\cdot19+3\binom{19}{2}=571,
\qquad
|D_{ij}|\le\binom{21}{2}=210,
\qquad t_{ij}\le19.
}
\tag{33}
\]

三个正核面即使有缺面，计数只会减少。这里没有把核点数当作原 multiplicity。

## 联合点数界

由 (28)，每个非负费用均至多 \(123\)。因为 \(\Psi(19)=136>123\)、\(12\cdot11=132>123\)、\(\binom{17}{2}=136>123\)，有

\[
\boxed{k_{ij}\le18,\qquad \varepsilon_i\le11,\qquad r_i\le15.}
\tag{34}
\]

\(\Psi\) 在小端点并不单调，但超过十八的整个尾段都递增，所以第一项没有遗漏 \(k=0,1,2,3\)。由 \(t_{ij}\le19\)、\(L(P_{ij})=t_{ij}+k_{ij}\)，以及原混合投影的定义，

\[
\boxed{
L(P_{ij})\le37,\qquad
\pi_i^B=p_i\le38,\qquad n_i^B\le49.
}
\tag{35}
\]

原三支撑点的投影已经包含在两个相邻环境面中，故无需另为核坐标增加截距费用。

下面不让各面、各轴分别用满这些标量上界。令

\[
x_{ij}=(L(P_{ij})-22)_+.
\qquad
\sum_i\varepsilon_i(\varepsilon_i-1)
+\frac12\sum_{i<j}x_{ij}(x_{ij}+1)\le123.
\tag{36}
\]

证明：若 \(x_{ij}>0\)，则 \(k_{ij}=L(P_{ij})-t_{ij}\ge x_{ij}+3\)，由 (21) 得 \(\Psi(k_{ij})\ge x_{ij}(x_{ij}+1)/2\)；若 \(x_{ij}=0\)，使用 \(\Psi\ge0\)。再从 (28) 舍去 \(\Gamma_i\) 中的其他非负项，得到 (36)。

将三个数 \(x_{12},x_{13},x_{23}\) 排序为 \(x_1\ge x_2\ge x_3\)。这里只为估计三个实数的对称和排序，不独立转置任何环境面。原第 \(i\) 轴投影至多为 \(23+\max(x_{ij},x_{ik})\)。三个坐标对组成三角形的三条边：最高边的两个端点各领取一次 \(x_1\)，剩下的顶点领取另外两边的较大者 \(x_2\)。因此

\[
\boxed{\sum_i\pi_i^B\le69+2x_1+x_2.}
\tag{37}
\]

每面有 \(L(P_{ij})\le22+x_{ij}\)，故

\[
\begin{aligned}
|P_{ij}|&\le\binom{24+x_{ij}}2
=276+\frac{47}{2}x_{ij}+\frac12x_{ij}^2,\\
\sum_{i<j}|P_{ij}|
&\le828+\frac{47}{2}s+\frac12Q,
\qquad s=x_1+x_2+x_3,\quad Q=x_1^2+x_2^2+x_3^2.
\end{aligned}
\tag{38}
\]

按完整原支撑分拆，原 \(m=|B|\) 准确为原点、三条原纯轴、三个正环境面及完整三支撑核的点数之和。结合 (33)、(37)、(38)，

\[
\begin{aligned}
m&=1+\sum_i n_i^B+\sum_{i<j}|P_{ij}|+|E|\\
&\le1469+\frac12Q+\frac{47}{2}s+2x_1+x_2
+\sum_i\varepsilon_i,
\qquad1469=1+571+69+828.
\end{aligned}
\tag{39}
\]

由 (36)，\((Q+s)/2\le123-\sum_i\varepsilon_i(\varepsilon_i-1)\)。代回 (39)，并逐轴使用 \(2\varepsilon_i-\varepsilon_i^2\le1\)，得到

\[
\begin{aligned}
m
&\le1592+25x_1+24x_2+23x_3
+\sum_i(2\varepsilon_i-\varepsilon_i^2)\\
&\le1595+w,\qquad w=25x_1+24x_2+23x_3.
\end{aligned}
\tag{40}
\]

这些整数权重分别来自三个平面共同的一次项二十三，以及共享轴投影的两次、一次、零次附加项。再次由 (36)，\(Q+s\le246\)。令 \(y_j=2x_j+1\)，则 \(\sum y_j^2=4(Q+s)+3\le987\)，而 \(25y_1+24y_2+23y_3=2w+72\)。加权 Cauchy 不等式给出

\[
\begin{aligned}
(2w+72)^2
&\le(25^2+24^2+23^2)\sum_jy_j^2\\
&\le1730\cdot987=1707510
<1308^2=1710864.
\end{aligned}
\tag{41}
\]

若整数 \(w\ge618\)，则 \(2w+72\ge1308\)，矛盾。因此 \(w\le617\)，与 (40) 合并为

\[
\boxed{C<J_{\rm ax}\Longrightarrow m\le1595+617=2212.}
\tag{42}
\]

**定理 5（共享预算的有限约化）。** 若四生成元数值半群存在一份不含 \((2,2,2)\) 的完整 canonical Apéry 截面 \(B\)，且 \(W<0\)，则它的核非空，并满足 \(D+d\le18\)、\(T\le19\)、\(|E|\le571\)；环境面与原轴满足 (34)–(37) 及共享必要界 (28)、(36)，原 \(m\le2212\)。因此，具有此形状条件且原 \(m\ge2213\) 的全部半群满足 Wilf 不等式。

证明：空核由原二支撑定理排除；非空核由 (1) 强制 \(C<J_{\rm ax}\)，以上全部必要界适用。核只含轴点的分支还可直接接入已完成的三臂或平面核定理，但本证明的几何必要界没有提前删去它们。证毕。

## 有限域与证据边界

较强的必要有限域可以在旧稿的完整重建规则上直接收紧：

* 取非空下闭二支撑核 \(E\)，保留 \(D+d\le18\)、\(T\le19\)，并按实际核数据计算 \(\kappa_E,t_{ij},\mathcal B_E\)。
* 取各自包含 \(D_{ij}\) 的下闭环境面 \(P_{ij}\subseteq\Delta_{37}\)，保留每个实际 \(k_{ij}\) 及三个面共同的路径费用。
* 由全部原混合投影准确确定 \(p_{ij}^B,p_i,r_i\)，取原轴长 \(n_i^B=p_i+\varepsilon_i\)，其中 \(0\le\varepsilon_i\le11\)，并保留零尾长的端点费用。
* 在原点、全部原纯轴、三个正环境面及 \((1,1,1)+E\) 的并集上重算原 \(C,J_{\rm ax}\)，保留共享必要界 (28)、(36) 及真正的严格负预算。坐标去重只能同时重命名整个原 \(B\)。

这些包含关系保证核的全部二支撑投影与环境面的全部纯轴投影都被保留，所以不遗漏任何原完整负预算形状。它们不把任意抽象形状自动视为 canonical 截面。后续算术判据必须使用每个原点集的实际 \(m=|B|\) 和完整标签，保留非单位标签及全部同余条件，不能把 \(2212\) 当作模数，也不能用各核面或环境面的独立标签替代整个原 \(B\) 的标签。

本批没有运行这个新有限域的任何枚举、权重程序或标签程序，没有使用 \(221\) 唯一表达性，也没有声称剩余域已经支付。原 \(6953\) 界的主要松弛在于把三个核截面大小、核净量及环境损失分别取最坏值，再让各面与各轴独立领取完整总额；本文保留它们的共同来源。共享量上界和联合点数界均为纸面推导，不来自经验截止或运行规模。

本文作者及唯一局部纸面任务先独立核对 \(\Psi\) 的四个小端点、原轴 \(\varepsilon=0\) 的正高度边界、\(\mathcal B_E\) 的两种 \(d\) 分支、十九次截止和加权 Cauchy 常数。该任务参与了构造阶段反审，不能作为本稿未参与构造者的独立终审。负责人另行从旧稿全部四十二式重建新常数与推理方向。成稿后作者完成全文自读，唯一构造参与者另行完整阅读四十二式、未编号恒等式、全部证明及重建文字，两项均通过；非空二支撑核前提已明确补齐，没有剩余必要修订。未参与构造者的[独立全文终审](review-two-support-core-joint-budget.md)亦已完整通过，结论为 PASS。

本稿仅新增本文件，旧二十六文件及主记录保持冻结。作者与唯一纸面任务均未执行数学程序、参数扫描、研究联网或 Git 操作，纸面任务没有编辑文件或再创建子任务。本批已证进展是共享几何充分条件与更强的完整必要有限约化；整个“不含 \((2,2,2)\)”类别和一般 Wilf 猜想仍未由本稿解决。
