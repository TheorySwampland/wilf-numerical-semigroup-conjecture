# 全部左父对预算的独立审查

记录日期：2026-09-06。审查对象为 [全部左父对预算与密度桥梁](left-parent-budget.md)。本记录作者完整阅读了 [探索入口](../ENTRY.md) 和该稿，并对全文进行独立纸面核对。结论为 **PASS：未发现数学错误**。最后重读时，稿中已补充 \(L\) 的定义、明确 \(V\) 的超额公式，并修复末例的数学间隔显示；此前提出的措辞和显示问题均已处理。

本记录只登记本人的核对过程。研究负责人另经协作报告，其已对该稿全文逐式独立审查并判定 PASS；这是收到的另一项审查报告，不将负责人的具体审查过程计入本人的独立范围。

## 审查范围

本次逐项检查了左右父对的存在性与不交性、PP 对角和 PD 角色、总链权、式 (4) 与式 (8) 的精确恒等式、取整误差、两个充分条件、左链密度桥梁、已有低分解数定理的依赖，以及末例的纸面算术。审查支持新稿给出的充分区域，不支持一般 Wilf 猜想已经解决的判断，也不包含文献新颖性判定。

全文沿用新稿记号。非普通情形 \(c>m\) 中，\(p\) 包含左 primitive \(m\)，非零左 Apéry 元素由 \(P_L^*\) 与 \(Z\) 不交组成，故

\[
n=q+N_P+N_D=q+N,\qquad e=p+R,\qquad D=p+h+d.
\]

零 Apéry 基点计入 \(p+h\)，但不计入 \(N_P,N_D\)。这一端点与后续恒等式一致。

## 全部父对

若 Apéry 元素 \(w\) 有正分解 \(w=u+v\)，则 \(u,v\) 都是 Apéry 元素：例如 \(u-m\in S\) 将推出 \(w-m\in S\)，矛盾。特别地，分解不能含 \(m\)。

从左 composite \(z\) 的 primitive 分解中取出一个 primitive，剩余部分仍为正 Apéry 元素且小于 \(z<c\)，所以每个 \(z\) 至少有一个 PP 或 PD 父对。对右 Apéry composite \(w<c+m\)，正分解的任一真部分至多为 \(w-m<c\)，同样可选择一个允许对表示。这一步不要求分解唯一。

不同实际和值的父对集合不交。所有左和值小于 \(c\)，所有被选右和值至少为 \(c\)，所以全部左父对均属于右侧选择后的未用对。由链权为正，

\[
U\ge Q_L.
\]

PP 按无序对计一次，允许对角线；对角线的链权为 \(2\lambda_u\)。PD 按 primitive 与 composite 两端角色计一次，两种端点集合不交。计数对象是实际元素对，不能按同一元素的 primitive 分解词重复计数。

设 \(k=p-1\)。全部 PP 对中，每个 primitive 的链长共出现 \(k+1=p\) 次；全部 PD 对中，每个 primitive 出现 \(h\) 次，每个 composite 出现 \(p-1\) 次。因此新稿式 (3) 正确：

\[
T=pN_P+hN_P+(p-1)N_D=pN+hN_P-N_D.
\]

## 精确恒等式

被选右对的链权至少为 \(q-1\)，恰为 \(q-1\) 的和值位于长度为 \(\rho\) 的尾窗。不同右值的选择不同，故异常数 \(b\le\rho\)。新稿已明确

\[
V=\sum_{\text{右侧所选对 }\{u,v\}}
\max(\lambda_u+\lambda_v-q,0).
\]

每个异常对相对 \(q\) 少一，其余对的超额由 \(V\) 精确记录，因而

\[
qd=T-U-V+b.
\]

从 \(e=p+R\)、\(R=m-D\)、\(n=q+N\) 与 \(c=qm-\rho\) 直接整理得到

\[
W=RN+pn-qD+\rho.
\]

再代入 \(D=p+h+d\) 及 \(T\)，得到

\[
W=RN+N_D-h(N_P+q)+U+V+(\rho-b).
\]

将 \(U=Q_L+(U-Q_L)\) 分离，即为新稿式 (4)。这是精确恒等式，且余项 \(U-Q_L,V,\rho-b\) 均非负；没有将未证明的估计当作等式，也没有重复使用左父对。

## 取整与充分条件

对任意左父对 \(u+v=z<c\)，令

\[
\epsilon=\lambda_u+\lambda_v-
\left\lceil\frac{2c-z}{m}\right\rceil,\qquad
\delta=\lambda_z-
\left\lceil\frac{c-z-\rho}{m}\right\rceil.
\]

上取整的基本关系以及 \(0\le\rho<m\) 分别给出 \(\epsilon,\delta\in\{0,1\}\)。由 \(c=qm-\rho\)，

\[
\eta_{u,v}
=\lambda_u+\lambda_v-q-\lambda_z+1
=1+\epsilon-\delta\in\{0,1,2\}.
\]

当 \(\rho=0\) 时 \(\delta=0\)，所以 \(\eta_{u,v}\in\{1,2\}\)。以上关系也适用于 PP 对角。

逐对求和精确得到

\[
Q_L=h(q-1)+N_D+E_{\rm par}+H_{\rm round}.
\]

代回式 (4)，即得新稿式 (8)：

\[
\begin{aligned}
W={}&(R-h)N_P+(R+2)N_D-h+E_{\rm par}+H_{\rm round}\\
&+(U-Q_L)+V+(\rho-b).
\end{aligned}
\]

因此式 (9)、式 (10) 都是有效的充分条件。若 \(R\ge h\)，利用 \(N_P\ge0\)、\(N_D\ge h\) 可得

\[
W\ge(R+2)h-h=(R+1)h\ge0.
\]

非普通情形中，\(|\operatorname{Ap}(S,m)\cap L|=p+h\) 且 \(e=p+R\)，所以

\[
R\ge h
\quad\Longleftrightarrow\quad
e\ge|\operatorname{Ap}(S,m)\cap L|.
\]

## 密度桥梁

独立核对了 \(N\le q\Rightarrow h\le1\) 的全部步骤。若一个左 Apéry composite 有不相等的正端点 \(z=u+v\)，则 \(u,v,z\) 是三个不同的非零左 Apéry 基点，因而

\[
N\ge\lambda_u+\lambda_v+\lambda_z
\ge q+2\lambda_z-1\ge q+1,
\]

与 \(N\le q\) 矛盾。所以该假设下，每个 composite 的正分解只能有相等端点，即 \(z=2a\)。若 \(a=s+t\) 可正分解，则

\[
2a=s+(s+2t)
\]

给出不相等的正端点；二者仍为左 Apéry 元素，再次矛盾。故每个这样的根 \(a\) 都是 primitive。

两个不同平方 \(z_1=2a,z_2=2b\) 的根互不相同，且 primitive 根与 composite 基点不交。令 \(H=\lambda_{z_1}+\lambda_{z_2}\ge2\)，便有

\[
2N\ge2(\lambda_a+\lambda_b)+2H
\ge2q+3H-2\ge2q+4,
\]

仍与 \(N\le q\) 矛盾。故

\[
h\ge2\Longrightarrow N\ge q+1
\Longrightarrow n\ge2q+1.
\]

新稿随后明确调用 [至多一个左 Apéry 分解元素定理](additive-cover-budget.md) 处理 \(h\le1\)。本次核对的是该依赖的明确性及适用条件，不把旧定理重新算作新稿中无依赖的证明。在 \(h\ge2\)、\(e\ge m/2\) 时，直接有

\[
W\ge e(2q+1)-qm+\rho
=(2e-m)q+e+\rho>0.
\]

因此新稿的 \(e\ge m/2\) 推论成立；这一推论依赖旧 \(h\le1\) 定理，没有把一般 Wilf 猜想作为前提。

## 末例核对

对稿中沿用的 \(S=\langle7,8,13,19\rangle\)，按所列 Apéry 集及 \(c=26\) 作纸面核对，左 primitive \(8,13,19\) 的链长分别为 \(3,2,1\)，左 composite \(16,24\) 的链长分别为 \(2,1\)。所以

\[
N_P=6,\quad N_D=3,\quad N=9,\quad n=13,\quad
q=4,\quad \rho=2,\quad p=e=4,\quad R=0.
\]

全部合法左父对恰为 \(16=8+8\) 和 \(24=8+16\)，链权分别为 \(6,5\)。因此

\[
Q_L=11,\qquad T=4\cdot6+2\cdot6+3\cdot3=45.
\]

唯一右 Apéry composite 为 \(32\)。为其选择 \(13+19\) 时，链权为 \(3=q-1\)，故

\[
U=45-3=42,\qquad V=0,\qquad b=1.
\]

全部左父对的下界与实际余量分别为

\[
RN+N_D-h(N_P+q)+Q_L=3-20+11=-6,
\]

\[
W=4\cdot13-26=26.
\]

式 (4) 正确补回

\[
-6+(42-11)+0+(2-1)=26.
\]

该例证实全部左父对下界本身仍可能为负，不能据此宣称一般非负；它同时满足 \(e\ge m/2\)，与密度推论没有冲突。

## 边界与冻结

普通半群 \(c=m\) 有 \(p=0\)，不能直接套用非普通情形的 \(p-1\) 或左 Apéry 基点计数；新稿已单独处理 \(e=m,n=1,W=0\)。\(\mathbb N\) 也已单独处理为 \(m=e=1,c=n=0,W=0\)。所有父对及链长论证只要求 \(S\) 本身为数值半群，不要求选定的左 primitive 子集互素。

本轮数学程序执行次数为 **零**。未进行半群扫描、网络访问、Git 操作、进一步子代理分派或旧文件修改；文件读取与本审查记录的新建不属于数学程序核验。

本记录完成后冻结。审查通过范围是新稿的恒等式、明确充分条件和密度桥梁。\(R<h\)、\(e<m/2\) 时剩余未用对容量的一般控制，以及附加 PF 树误差的支付，仍未由本稿解决。
