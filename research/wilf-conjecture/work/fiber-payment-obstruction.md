# 顶层与完整纤维支付的真实障碍

## 结论

本文给出实际数值半群的显式无限族，严格否定 [完整纤维支付](axis-fiber-payment.md) 中两项开放的普遍性候选：顶层需求总有 \(Z_0\le\mathcal X\)，以及全部实际 canonical 集总满足完整纤维 Hall 条件。

在本族的同一份完整 canonical 集上，实际最大目标为 \(r=m-1\)，且

\[
\mathcal X=0,
\qquad Z=4,
\qquad H=4>0,
\qquad Z_0=1.
\tag{1}
\]

唯一正顶层需求点的全部入射纤维容量都为零，所以仅一个点的切割就使 Hall 不等式变成 \(1\le0\)。所有 Apéry 表达均唯一，因此不能通过改变字典序或选择另一份 canonical 截面消除该障碍。

原 Hall 定理、顶层必要条件及单点纤维充分条件仍然正确；被否定的是它们对全部实际半群自动成立的候选。本族的真实 Wilf 余量始终为正，故不是 Wilf 反例，也不主张扩大文献已知的 Wilf 区域。

## 资源定义

设 \(S\ne\mathbb N\) 为数值半群，最小生成元为 \(m,\lambda_1,\ldots,\lambda_d\)，其中 \(d=e(S)-1\)。固定完整下闭 canonical 集 \(B\subseteq\mathbb N^d\)，使权重映射 \(y\mapsto\lambda\cdot y\) 双射到 \(\operatorname{Ap}(S,m)\)，并记

\[
\begin{gathered}
M=c+m-1=\max_{y\in B}\lambda\cdot y,
\qquad r=[M]_m,
\qquad \phi(y)=[\lambda\cdot y]_m,
\\
u_i=[\lambda_i]_m,
\qquad g_i(y)=[y_i u_i]_m,
\qquad r_y=[M-\lambda\cdot y]_m,
\qquad k_y=\left\lfloor\frac{M-\lambda\cdot y}{m}\right\rfloor,
\\
\zeta(y)=\left\lfloor\frac{\sum_i g_i(y)}m\right\rfloor,
\qquad
\chi_i(y)=\mathbf1_{\{r_{T_i(y)}+g_i(y)\ge m\}}.
\end{gathered}
\tag{2}
\]

这里 \([a]_m\) 为最小非负剩余，\(T_i(y)\) 是通过 \(y\) 的第 \(i\) 条完整坐标纤维的顶点。每条纤维保留方向标签；不同方向的单点纤维仍是不同资源。以 \(\mathcal F\) 表示全部带方向标签的完整纤维，并定义

\[
\begin{gathered}
a_F=|F|k_{\operatorname{top}(F)},
\qquad b(y)=\sum_{i:y+e_i\notin B}(y_i+1),
\qquad K=\sum_{F\in\mathcal F}a_F=\sum_{y\in B}b(y)k_y,
\\
Z=\sum_{y\in B}\zeta(y),
\qquad \mathcal X=\sum_{i,y}\chi_i(y),
\qquad H=Z-\mathcal X,
\\
T_0=\{y\in B:k_y=0\},
\qquad Z_0=\sum_{y\in T_0}\zeta(y),
\qquad W=e(S)|S\cap[0,c)|-c=K-H.
\end{gathered}
\tag{3}
\]

完整纤维支付允许点 \(y\) 的 \(\zeta(y)\) 个需求使用其全部入射纤维容量，或总容量 \(\mathcal X\) 的共享池；共享池只计一次。其精确 Hall 条件为

\[
\sum_{y\in D}\zeta(y)
\le\mathcal X+
\sum_{\substack{F\in\mathcal F\\F\cap D\ne\varnothing}}a_F
\qquad
\text{对每个非空 }D\subseteq\{y\in B:\zeta(y)>0\}.
\tag{4}
\]

由于 \(\lambda_i>m\)，每个 \(k_y=0\) 的点都是其所有入射纤维的顶点，这些纤维容量都为零。所以 \(Z_0\le\mathcal X\) 是式 (4) 的必要条件。下面直接构造违反它的真实对象。

## 参数族

**定理 1（实际顶层反例）.** 对每个整数 \(t\ge13\)，令

\[
\begin{gathered}
m=3t+2,
\qquad
\lambda_x=5t-1,
\quad \lambda_y=5t+2,
\quad \lambda_z=5t+3,
\\
U_t=\{2t-3,2t,2t+1\},
\\
V_t=t-\{0,1,2,4,5,8\},
\\
T_t=3t+1-\{0,1,2,3,4,5,6,8,9,12\},
\\
\mathcal R_t=
\{1,\ldots,m-1\}\setminus(U_t\cup V_t\cup T_t),
\\
S_t=\langle m,\lambda_x,\lambda_y,\lambda_z,
4m+\rho\ (\rho\in\mathcal R_t)\rangle.
\end{gathered}
\tag{5}
\]

表达 \(a-E\) 表示集合 \(\{a-e:e\in E\}\)。则 \(S_t\) 的 multiplicity 为 \(m\)、嵌入维数为 \(m-16\)，其全部实际 Apéry 表达唯一。同一完整 canonical 集满足式 (1)，并且

\[
\begin{gathered}
M=5m-1,
\qquad c=4m,
\qquad |S_t\cap[0,c)|=19,
\\
W=15m-304>0,
\qquad K=15m-300.
\end{gathered}
\tag{6}
\]

该族完整纤维网络的四个单位需求中，恰有三个能够支付；剩余一个顶层需求没有任何可访问容量。

### 完整循环标签

用单项式表示指数向量，并以 \(1\) 表示零向量。三个变量 \(x,y,z\) 的权重为式 (5) 的 \(\lambda_x,\lambda_y,\lambda_z\)。对每个 \(\rho\in\mathcal R_t\)，加入一个独立变量 \(f_\rho\)，权重为 \(4m+\rho\)。候选截面为

\[
B_t=
\{x^i y^j z^k:i,j,k\ge0,\ i+j+k\le3\}
\ \dot\cup\ \{f_\rho:\rho\in\mathcal R_t\}.
\tag{7}
\]

三个非零次数层的全部标签为

| 次数 | 点数 | 模 \(m\) 标签 |
| --- | --- | --- |
| 1 | 3 | \(U_t=\{2t-3,2t,2t+1\}\) |
| 2 | 6 | \(V_t=\{t-8,t-5,t-4,t-2,t-1,t\}\) |
| 3 | 10 | \(T_t=\{3t-11,3t-8,3t-7,3t-5,3t-4,3t-3,3t-2,3t-1,3t,3t+1\}\) |

为验证表内没有隐藏重数，把三个单位标签写为 \(2t+1-\delta\)，其中 \(\delta\in\{4,1,0\}\)。两个因子的无序 \(\delta\) 和恰为 \(\{0,1,2,4,5,8\}\)，三个因子的无序和恰为 \(\{0,1,2,3,4,5,6,8,9,12\}\)，分别对应六种和十种不同的单项式。

由于 \(t\ge13\)，有

\[
0<t-8\le\max V_t=t
<\min U_t=2t-3
\le\max U_t=2t+1
<\min T_t=3t-11
\le\max T_t=3t+1=m-1.
\tag{8}
\]

所以原点与这三个次数层共二十个标签，两两不同。余下每个标签由对应的 \(f_\rho\) 恰补一次。因而

\[
|\mathcal R_t|=m-20,
\qquad |B_t|=m,
\qquad
\phi:B_t\longrightarrow\mathbb Z/m\mathbb Z
\text{ 为双射}.
\tag{9}
\]

式 (7) 显然下闭，并含全部 \(d=3+(m-20)=m-17\) 个单位向量。参数下界也不能在这份模表中直接放宽到十二：当 \(t=12\) 时，最小三次标签 \(3t-11\) 与最大一次标签 \(2t+1\) 同为二十五，完整单射已经失败。

### 实际 Apéry 与最小生成元

候选的最大权重为

\[
M=3\lambda_z=15t+9=5m-1.
\tag{10}
\]

所有三变量次数至多三的权重都不超过它；全部补充单位的权重 \(4m+\rho\) 也不超过它。任意不在 \(B_t\) 中的非 multiplicity 表达，或含至少四个 \(x,y,z\) 因子，或含补充根与另一个非 multiplicity 因子。前一种情形满足

\[
4\lambda_x-M=5t-13>0.
\tag{11}
\]

后一种情形甚至在另一个因子取最小正元 \(m\) 时，也至少为 \(4m+1+m>M\)。所以每个不超过 \(M\) 的非 multiplicity 表达都恰为式 (7) 中的一个点。

若某候选权重 \(w\) 满足 \(w-m\in S_t\)，从其表达中取出全部 multiplicity 因子，就会得到一个小于 \(w\)、与 \(w\) 同余的非 multiplicity 表达。它也不超过 \(M\)，故必须来自 \(B_t\)，与式 (9) 矛盾。因此每个候选都是 Apéry 元。反之，任何超过 \(M\) 的元素都与一个较小候选同余，可以减去 \(m\) 后仍留在半群中。于是

\[
\operatorname{Ap}(S_t,m)
=\{i\lambda_x+j\lambda_y+k\lambda_z:i+j+k\le3\}
\ \dot\cup\ \{4m+\rho:\rho\in\mathcal R_t\}.
\tag{12}
\]

这里所有指数均为非负整数。每个候选权重的全部非 multiplicity 表达都已经包含在式 (7) 的穷尽中，而标签单射排除了不同点具有相同权重。因此这些 Apéry 表达唯一，任意固定字典序都会选到同一份 \(B_t\)。

三个 \(\lambda_x,\lambda_y,\lambda_z\) 都严格介于 \(m\) 与 \(2m\) 之间，所以都是 primitive，且 \(m\) 是最小正元。补充根不能在表达中使用 \(m\)，因为它是 Apéry 元；如果用其他非 multiplicity 根表达，则会出现式 (7) 中与该单位点不同、却同标签的点，也不可能。因此全部列出的生成元均为 primitive，且

\[
e(S_t)=1+3+(m-20)=m-16.
\tag{13}
\]

式 (9) 又表明每个模 \(m\) 类都有半群代表，故半群余有限。更具体地，每个代表都不超过 \(5m-1\)，所以所有 \(n\ge4m\) 都可由其同余代表加上非负倍数的 \(m\) 得到。另一方面，标签 \(m-1\) 的唯一 Apéry 代表是 \(M=3\lambda_z\)，所以 \(4m-1=M-m\notin S_t\)。因此 conductor 精确为 \(c=4m\)，不只是一个上界。

### 所有完整纤维的进位为零

实际目标为 \(r=m-1\)，于是

\[
r_v=m-1-\phi(v),
\qquad
\chi_i(y)=\mathbf1_{\{g_i(y)>\phi(T_i(y))\}}.
\tag{14}
\]

每条位于三变量单纯形内的非平凡坐标纤维，其顶点都是三次点，标签至少为 \(3t-11\)。在一个三变量方向上，令单位标签为 \(u_i=2t+1-\delta_i\)，其中 \(\delta_i\in\{4,1,0\}\)。坐标指数为一、二时分别有

\[
g_i=u_i=2t+1-\delta_i\le2t+1,
\qquad
g_i=[2u_i]_m=t-2\delta_i\le t.
\tag{15}
\]

它们非负，并严格小于 \(3t-11\)。指数为零时 \(g_i=0\)；指数为三时只能是对应纯三次顶点本身，其轴剩余恰等于自身标签。式 (14) 因而对所有三变量方向都给出 \(\chi_i(y)=0\)。经过补充单位的三变量方向纤维是单点，相应坐标为零，也没有进位。

每个 \(f_\rho\) 方向只有一条非平凡纤维 \(\{1,f_\rho\}\)。在其单位点上，轴剩余与顶点标签都为 \(\rho\)；在其余点上该方向坐标为零。因此这些方向也全无进位。全部 \(d\) 个坐标已被覆盖，得到

\[
\boxed{\mathcal X=0.}
\tag{16}
\]

### 全部需求与顶层

对三个交叉二次点 \(xy,xz,yz\)，两项单位标签之和大于 \(m\) 而小于 \(2m\)，故每点 \(\zeta=1\)。混合三次点若仅使用两个坐标，其轴剩余之和为

\[
[2u_i]_m+u_j
=3t+1-2\delta_i-\delta_j
\in[0,m-1],
\qquad i\ne j,
\tag{17}
\]

所以其 \(\zeta=0\)。唯一三支撑点 \(xyz\) 则满足

\[
u_x+u_y+u_z=6t-2=2m-6,
\qquad
\zeta(xyz)=1.
\tag{18}
\]

原点与所有纯轴点的 \(\zeta\) 均为零。故正需求精确为 \(xy,xz,yz,xyz\) 四点，每点一个单位，得到 \(Z=4\)、\(H=Z-\mathcal X=4\)。

全部三次点距 \(M\) 至多十二，补充单位距 \(M\) 至多 \(m-2\)，所以它们均在 \(T_0\)。二次点则有 \(k=1\)，三变量单位点有 \(k=3\)。特别地，

\[
\lambda_x+\lambda_y+\lambda_z=15t+4=M-5,
\qquad k_{xyz}=0,
\qquad Z_0=1>0=\mathcal X.
\tag{19}
\]

### 完整 Hall 的确切失败

令 \(p=xyz\)。其三个三变量入射纤维分别为

\[
F_x(p)=\{yz,xyz\},
\qquad F_y(p)=\{xz,xyz\},
\qquad F_z(p)=\{xy,xyz\}.
\tag{20}
\]

其余每个方向的纤维都是带方向标签的单点 \(\{p\}\)。所有这些纤维的顶点都是 \(p\)，全部 \(k_{\operatorname{top}}=0\)，所以全部容量为零。对 \(D=\{p\}\)，式 (4) 的左端为一，右端为零。这是保留全部原纤维与全局共享池后的严格失败，没有删除任何零长度纤维或负项。

另一方面，任取一个 \(\rho\in\mathcal R_t\)，对 \(xy,xz,yz\) 分别使用 \(f_\rho\) 方向的单点纤维。它们是三条不同的带方向标签的纤维，每条 \(k=1\)，可以支付这三个需求。顶层需求无法支付，而其余三个全部可以支付，故完整纤维网络的最大可支付量精确为三，未支付量精确为一。

### 真实整数预算

Apéry 左链可以逐类计数。原点提供 \(0,m,2m,3m\) 四个左元素。每个三变量单位权重都在 \((m,2m)\)，各有三个左链元素。全部六个二次权重都在 \((3m,4m)\)，各只有一个左链元素。三次点与补充单位均位于 conductor 右侧。因此

\[
|S_t\cap[0,c)|=4+3\cdot3+6=19,
\qquad
W=19(m-16)-4m=15m-304>0.
\tag{21}
\]

记补充方向数 \(\ell=m-20\)。原点边界重数为零。每个三变量一次、二次点都能沿全部三个三变量方向继续，仅缺全部 \(\ell\) 个补充方向，因此其 \(b(y)=\ell\)。其整数层数分别为三和一；三次点及补充单位的整数层数为零。直接求完整整数容量得到

\[
K=3\cdot\ell\cdot3+6\cdot\ell\cdot1
=15(m-20)=15m-300,
\qquad K-H=W.
\tag{22}
\]

这也独立校准了式 (3) 的总账。全局整数容量充分，但正顶层需求不能访问任何这些正容量；只允许同一完整坐标纤维内转移整数资源仍然不足。定理 1 证毕。

## 最小参数校准

当 \(t=13\) 时，\(m=41\)，三个三变量根为 \(64,67,68\)，且

\[
\mathcal R_{13}=
\{1,2,3,4,6,7,10,14,15,16,17,18,19,20,21,22,24,25,29,30,33\}.
\tag{23}
\]

于是 \(S_{13}=\langle41,64,67,68,164+\rho\ (\rho\in\mathcal R_{13})\rangle\)，并有

\[
e=25,
\quad M=204,
\quad c=164,
\quad |S_{13}\cap[0,c)|=19,
\quad Z=H=4,
\quad \mathcal X=0,
\quad Z_0=1,
\quad K=315,
\quad W=311.
\tag{24}
\]

正顶层点的实际值为 \(64+67+68=199=M-5\)。其三个有长度的入射纤维及全部单点方向的容量仍都为零。这里实际 conductor 为 \(4m\)，目标确为实际最大标签 \(m-1\)，不是任意抽象目标的反例。

## 部分纤维进位不能替代完整纤维进位

这个反例也显示一个直接的注入障碍。由顶层点 \(xyz\) 依次删除 \(x,y,z\) 坐标块，残数经历

\[
5\longrightarrow2t+2\longrightarrow t\longrightarrow3t+1=r.
\tag{25}
\]

对应的部分块相加进位依次为 \(0,1,0\)，总量为 \(\zeta(xyz)=1\)。但中间点 \(yz\) 在 \(y\) 方向不是完整纤维的顶点；该顶点是 \(y^2z\)，距 \(M\) 为二。因而这个方向的实际完整纤维进位为

\[
\chi_y(yz)
=\mathbf1_{\{2+2t\ge3t+2\}}=0,
\tag{26}
\]

没有提供那一个部分块进位。把删除过程中的每次进位直接当成一个可用 \(\chi\) 会多计资源。式 (16) 已证明其他点也没有可代替的进位。

## 适用边界与核验

本族否定的是实际 \(Z_0\le\mathcal X\) 与完整纤维 Hall 条件的普遍成立。第 23 批的 Hall 等价定理及其所有充分条件没有被否定；第 23 批的九生成元族仍有完整纤维支付。本文三支撑需求的全部入射容量为零，因此仅将进位池改成全局共享也不能修补，需要允许整数资源跨出当前入射纤维，或使用另一份正确预算。

全部二支撑 canonical 形状满足 Wilf，并不能反向证明其中的完整 Hall 条件；本文反例含三支撑点，也没有判定二支撑区域的顶层条件。本文保持原 multiplicity、全部最小生成元、实际最大目标及唯一的完整 canonical 集，没有向截断集配置新模数。

本路线作者及唯一参与式核算子线 exposed_geometry 均未执行数学程序，未联网。作者已全文自读。未参与构造的审查者已独立重建全部二十六式、完整真实族与全部参数端点，结论通过，见 [全文审查](review-fiber-payment-obstruction.md)；参与构造核算的子线不充当独立全文审稿人。
