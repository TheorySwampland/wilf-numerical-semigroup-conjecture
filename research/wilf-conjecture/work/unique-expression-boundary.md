# 唯一表达域的边界与原 Apéry 预算

本文固定嵌入维数 \(4\)，分别研究三生成元加法半群的多表达边界、原 Apéry 集中的唯一表达域，以及它们在完整预算中的作用。所有结论均为结构性约化；本文没有证明一般 Wilf 猜想，也没有证明下面的容量条件总能满足。

## 记号与原域

设

\[
S=\langle m,p_1,p_2,p_3\rangle,\qquad
m=m(S),\qquad e(S)=4,
\]

其中所列四个数都是最小生成元。记

\[
A=\operatorname{Ap}(S,m)
 =\{w\in S:w-m\notin S\},\qquad
M=\max A=c+m-1,
\]

\[
T=\langle p_1,p_2,p_3\rangle,\qquad
\mathcal E(w)=\{z\in\mathbb N^3:z\cdot p=w\}.
\]

这里 \(T\) 是加法子幺半群，未必余有限；不假定 \(\gcd(p_1,p_2,p_3)=1\)。每个 \(w\in A\) 的 \(S\)-表达都不含 \(m\)，因此 \(\mathcal E(w)\) 正是它的全部表达。定义

\[
U=\{w\in A:|\mathcal E(w)|=1\},\qquad
D=A\setminus U,\qquad
V=\{z\in\mathbb N^3:z\cdot p\in U\}.
\]

\(V\) 是有限坐标下闭集，且包含 \(0,e_1,e_2,e_3\)。令

\[
u_i=p_i\bmod m\in\{1,\ldots,m-1\},\qquad
\phi(z)=z\cdot u\bmod m.
\]

由于每个模 \(m\) 剩余类在 \(A\) 中只有一个元素，\(\phi|_V\) 单射。通常它不满射，且 \(|V|=|U|\) 可以严格小于 \(m\)。

以下反复使用因子封闭性：若 \(w=x+y\in A\)，其中 \(x,y\in S\)，则 \(x,y\in A\)。例如 \(x-m\in S\) 会推出 \(w-m\in S\)。因此 \(A\) 上的两种整除序相同：

\[
x\le_S y\ \Longleftrightarrow\ x\le_T y
\qquad(x,y\in A).
\]

事实上 \(y-x\in S\) 时，它也属于 \(A\)，从而存在不含 \(m\) 的表达。

## 全 \(T\) 的六个最小禁型

定义多表达上理想及其最小元集

\[
\mathcal I
 =\{z\in\mathbb N^3:|\mathcal E(z\cdot p)|\ge2\},
\qquad
G=\min_{\le_{\mathrm{coord}}}\mathcal I.
\]

若 \(z\in\mathcal I\)，给两份表达同时加上任意向量便知 \(z+\mathbb N^3\subseteq\mathcal I\)。对每个 \(i\)，定义纯临界指数

\[
a_i=\min\{a\ge1:ae_i\in\mathcal I\}.
\]

它存在，因为任意两条纯轴的正整数倍都有公共值；且 \(a_i\ge2\)，因为 \(p_i\) 是最小生成元。\(a_ip_i\) 的另一份表达不含 \(p_i\)：否则约去一个 \(p_i\) 会违背 \(a_i\) 的最小性。

**命题 1.** \(G\) 恰由三个纯禁型 \(a_ie_i\) 和至多三个混合禁型组成。混合禁型的支撑大小为 \(2\)，每个坐标对上至多一个。若

\[
\gamma=ae_i+be_j\in G,\qquad a,b>0,
\]

且 \(k\) 是剩余坐标，则

\[
\mathcal E(\gamma\cdot p)=\{\gamma,a_ke_k\}.
\]

**证明。** 若最小禁型 \(\gamma\) 的另一份表达 \(\beta\) 与 \(\gamma\) 共用一个正坐标，约去该坐标便得到严格小于 \(\gamma\) 的多表达向量。因此不同表达的支撑与 \(\gamma\) 不交，\(\gamma\) 的支撑至多为 \(2\)。纯支撑情形恰是 \(a_ie_i\)；二元支撑情形的其他表达只能为 \(ce_k\)，其中 \(c>0\)，故其他表达至多一份。

假设同一个坐标对上存在两个最小混合禁型

\[
\gamma=ae_i+be_j,\qquad
\delta=a'e_i+b'e_j.
\]

最小元互不包含，交换名称后有 \(a>a'\)、\(b<b'\)。写它们的另一侧为 \(ce_k,c'e_k\)。若 \(c\ge c'\)，则

\[
(a-a')p_i=(b'-b)p_j+(c-c')p_k,
\]

使纯向量 \((a-a')e_i\) 成为严格包含于 \(\gamma\) 的多表达向量。若 \(c<c'\)，则

\[
(b'-b)p_j=(a-a')p_i+(c'-c)p_k,
\]

使 \((b'-b)e_j\) 成为严格包含于 \(\delta\) 的多表达向量。两者均矛盾。

最后，\(cp_k=\gamma\cdot p\) 蕴含 \(c\ge a_k\)。取 \(a_kp_k\) 的一份不含 \(p_k\) 的表达 \(\eta\)。若 \(c>a_k\)，则 \(\gamma\cdot p>\eta\cdot p\)。不能有 \(\gamma\le\eta\)；若 \(\eta\le\gamma\)，则 \(\eta\) 是 \(\gamma\) 的严格多表达因子；若二者不可比，则在二维平面内，\((\gamma-\eta)_+\) 是 \(\gamma\) 的严格纯因子，并满足

\[
(\gamma-\eta)_+\cdot p
 =(\eta-\gamma)_+\cdot p+(c-a_k)p_k.
\]

这仍给出严格多表达因子。故 \(c=a_k\)。证毕。

令 \(F_T\) 为多表达值在 \(\le_T\) 下的最小元，称为首次多表达值。它与最小表达禁型是不同的对象。

**命题 2.** \(F_T\) 至多有三个元素。每个首次多表达值的表达支撑两两不交，其表达形状只有以下三类：

* 两份纯表达；
* 一份纯表达与一份二元混合表达；
* 三份纯表达。

\(G\) 中的混合禁型与第二类首次值一一对应；纯禁型的值则可以是继承已有首次值的后续多表达值。

**证明。** 若首次值的两份表达共用一个正坐标，约去该坐标就得到严格更小的多表达值，矛盾。三个坐标最多容纳三个不交的非空支撑，因此得到所列形状，且每个首次值至少用到一条纯轴。两个不同首次值不能共用同一条纯轴，因为该轴上两个正倍数在 \(\le_T\) 下可比。故首次值至多三个。

第二类首次值的两份表达都是最小禁型，否则某个严格多表达因子会给出更小首次值。反过来，命题 1 中的混合禁型只有两份且支撑不交的表达。若其值继承严格更小的多表达值，给该较小值的两份表达同时加上非零差值的一份表达，会得到两份共用正坐标的表达，矛盾。证毕。

任选 \(a_ip_i\) 的另一份表达 \(\beta_i\)。命题 1 还给出一个关于单项式上理想的精确等式：

\[
\mathcal I
 =\bigcup_{i=1}^3
 \bigl((a_ie_i+\mathbb N^3)
       \cup(\beta_i+\mathbb N^3)\bigr).
\tag{1}
\]

所有右侧生成元均为多表达向量；而每个最小混合禁型对应一个恰有两份表达的纯临界值，故必被相应的 \(\beta_i\) 选中。式 (1) 不声称这三个二项关系已经生成全部关系理想。

因此，全 \(T\) 唯一表达指数域

\[
V_\infty=\mathbb N^3\setminus\mathcal I
\]

是盒子 \(0\le z_i<a_i\) 去掉至多三个二元上正交块。回到原 Apéry 集时，仍必须使用原来的 \(m\)-过滤：

\[
V=\{z\in V_\infty:z\cdot p-m\notin S\}.
\tag{2}
\]

定义活跃禁型与原首次值

\[
G_A=\{\gamma\in G:\gamma\cdot p\in A\},
\qquad
F_A=\min_{\le_S}D.
\]

因子封闭性给出

\[
F_A=F_T\cap A,\qquad |G_A|\le6.
\tag{3}
\]

例如，若 \(w\in D\) 不是全 \(T\) 的首次值，则它在 \(T\) 中的严格多表达因子也在 \(A\)，故不是原首次值。反向同理。

## 原 Apéry 链的三个正门槛

固定方向 \(i\)。将原 \(A\) 分解成完整 \(p_i\)-链

\[
C=\{x+jp_i:0\le j<N\},
\qquad
t=x+(N-1)p_i.
\]

完整是指上下都不能继续留在 \(A\)。因子封闭性保证链中没有缺项。多表达性沿加 \(p_i\) 传播，所以 \(U\cap C\) 是初段；记其长度为 \(r(C)\)，允许 \(0\) 和 \(N\)。

设

\[
L_i=\{\gamma_i:\gamma\in G_A,\ \gamma_i>0\}.
\]

命题 1 表明

\[
|L_i|\le3,
\tag{4}
\]

因为包含坐标 \(i\) 的禁型只有一个纯禁型和两个可能的混合禁型。

**命题 3.** 若 \(C\cap D\ne\varnothing\)，则

\[
r(C)\in\{0\}\cup L_i.
\tag{5}
\]

所以对每个 \(v\in D\)，取它在三个原完整链中的唯一初段长度 \(r_i(v)\)，向量

\[
(r_1(v),r_2(v),r_3(v))
\]

至多取 \(4^3=64\) 种值。

**证明。** 链底若在 \(D\)，整链都在 \(D\)，于是 \(r(C)=0\)。否则设链底的唯一表达为 \(\beta\)。完整链底满足 \(\beta_i=0\)，因为 \(\beta_i>0\) 会使 \(x-p_i\in A\)。

沿链只考察 \(\beta+je_i\)。由于 \(\beta\notin\mathcal I\)，不含 \(i\) 的禁型永远不会在这条射线上首次出现。全 \(T\) 中的首次多表达位置是

\[
\ell_i(\beta)
 =\min\left(
 \{a_i\}\cup
 \{\gamma_i:
      \gamma\in G,\quad
      \operatorname{supp}\gamma=\{i,j\},\
      \beta_j\ge\gamma_j\}
 \right).
\tag{6}
\]

于是

\[
r(C)=\min(N,\ell_i(\beta)).
\]

若链包含 \(D\) 且 \(r(C)>0\)，就有 \(N>\ell_i(\beta)\)。位置 \(\beta+\ell_i(\beta)e_i\) 仍表示原 \(A\) 元素，触发它的禁型是该元素的因子，所以属于 \(G_A\)。故 \(r(C)=\ell_i(\beta)\in L_i\)。若链在全 \(T\) 门槛以前结束，则整链唯一，并不会制造新的正门槛。证毕。

这个初段长度也有无需预先选表达的内在公式。对 \(v\in D\)，令 \(\nu_i(v)\) 和 \(\delta_i(v)\) 分别为全部表达的第 \(i\) 坐标的最大值和第二大值，重复坐标值按不同表达重复计数。则

\[
r_i(v)=\nu_i(v)-\delta_i(v).
\tag{7}
\]

事实上，\(v-hp_i\) 的表达与 \(v\) 中满足 \(z_i\ge h\) 的表达一一对应，因此唯一表达恰发生在 \(\delta_i(v)<h\le\nu_i(v)\)。这些点正是所在完整链的唯一初段。

有限门槛并不消去原链的偏移和完整顶点。令

\[
\lambda(w)=\left\lfloor\frac{M-w}{m}\right\rfloor
          =\left\lceil\frac{c-w}{m}\right\rceil,
\qquad
n=|S\cap[0,c)|=\sum_{w\in A}\lambda(w).
\tag{8}
\]

当 \(r(C)>0\) 时，记唯一初段顶点为 \(u_C=x+(r(C)-1)p_i\)。对固定方向的完整链族，有恒等式

\[
\begin{aligned}
K_i^{\mathrm{int}}
 &=\sum_C N(C)\lambda(t_C),\\
K_i^U
 &=\sum_{C:r(C)>0}r(C)\lambda(u_C),\\
K_i^{D,\mathrm{top}}
 &=\sum_C(N(C)-r(C))\lambda(t_C),\\
A_i^{\mathrm{cross}}
 &=\sum_{C:r(C)>0}
   r(C)\bigl(\lambda(u_C)-\lambda(t_C)\bigr),\\
K_i^{\mathrm{int}}
 &=K_i^U-A_i^{\mathrm{cross}}+K_i^{D,\mathrm{top}}.
\end{aligned}
\tag{9}
\]

有非零跨界项的链可以按至多三个正 \(r(C)\) 分组；各组的链底、完整链顶和数量仍属于原 \(A\) 的数据。式 (4)—(9) 没有给出支付 \(A_i^{\mathrm{cross}}\) 的统一非负容量。

## 原 \(V\) 的最小边界

定义

\[
\Gamma=\min_{\le_{\mathrm{coord}}}
       (\mathbb N^3\setminus V),\qquad
b_i=\min\{b\ge1:be_i\notin V\}.
\]

于是 \(2\le b_i\le a_i\)，三个纯边界点是 \(b_ie_i\)。对任意 \(\gamma\in\Gamma\)，令 \(w_\gamma\) 是 \(\gamma\cdot p\) 在原 \(A\) 中的剩余类代表，并定义整数进位

\[
\gamma\cdot p=w_\gamma+h_\gamma m,
\qquad h_\gamma\ge0.
\tag{10}
\]

**命题 4.** 若 \(\gamma\) 支撑于 \(\{i,j\}\)，且两个坐标均为正，则存在唯一整数 \(c_\gamma\)，使

\[
w_\gamma=c_\gamma p_k,\qquad k\notin\{i,j\}.
\]

其精确分类为

\[
\begin{cases}
h_\gamma>0:
 &0\le c_\gamma<b_k,\quad w_\gamma\in U;\\
h_\gamma=0:
 &c_\gamma=b_k=a_k,\quad w_\gamma\in D,
 \quad
 \mathcal E(w_\gamma)=\{\gamma,a_ke_k\}.
\end{cases}
\tag{11}
\]

零进位混合边界恰是活跃的混合最小禁型，因此来自原 Apéry 集中的纯—混合首次值。

**证明。** \(\gamma\) 的每个严格坐标因子都在 \(V\)。若 \(h_\gamma>0\)，\(w_\gamma\) 的任意表达都不能与 \(\gamma\) 共用正坐标，否则约去一个共同坐标会使一个严格因子离开 \(A\)。因此所有表达只使用剩余轴 \(k\)，且只能是一份 \(c_\gamma e_k\)，包括 \(w_\gamma=0\) 时的空表达。它在 \(V\)，故 \(c_\gamma<b_k\)。

若 \(h_\gamma=0\)，\(\gamma\cdot p\in A\)，而 \(\gamma\notin V\)，所以其值多表达。任何其他表达与 \(\gamma\) 的支撑不交，否则约去共同坐标会得到严格多表达因子。故它只有另一份纯表达 \(c_\gamma e_k\)。所有严格因子都属于全 \(T\) 唯一表达域，所以 \(\gamma\in G_A\)，命题 1 给出 \(c_\gamma=a_k\)。

还须说明此时 \(b_k=a_k\)。对 \(0\le d<a_k\)，\(dp_k\) 是 \(a_kp_k\in A\) 的因子，故属于 \(A\)；而 \(a_k\) 的最小性保证其唯一表达。因此 \(d e_k\in V\)，同时 \(a_ke_k\notin V\)。反过来，活跃混合禁型的严格因子在全 \(T\) 中唯一，并由因子封闭性属于 \(A\)，所以该禁型确是 \(\Gamma\) 的零进位混合边界。证毕。

纯边界 \(b_ie_i\) 的输出可以属于 \(D\)，不能把它的输出预设为一个唯一表达顶点。若它的进位为零，则 \(b_i=a_i\)，但这个纯临界值未必是首次多表达值。

若 \(\gamma\in\Gamma\) 有三个正坐标，同样的约去论证迫使 \(w_\gamma=0\) 且 \(h_\gamma>0\)。这种边界至多一个：两个这样的 \(\gamma,\delta\) 满足

\[
\phi(\gamma-e_i)=\phi(\delta-e_i)=-u_i
\]

且两个前驱都在 \(V\)，故由单射性 \(\gamma=\delta\)。此外，

\[
h_\gamma\ge|\gamma|_1+1.
\tag{12}
\]

这是因为 \(p_i\ge m+u_i\)，且 \(\gamma\cdot u\) 为正的 \(m\) 倍数。若三个 \((1,1,1)+e_i\) 都在 \(V\)，则三元边界的总次数至少为 \(5\)，从而 \(h_\gamma\ge6\)。这个下界直接来自生成元下界及剩余类条件，不能重复算成独立预算。

## 二元边界的反序与三角余量

**命题 5.** 对同一坐标对上的两个不同混合边界 \(\gamma,\delta\)，有

\[
(c_\gamma-c_\delta)
(h_\gamma-h_\delta)<0.
\tag{13}
\]

**证明。** 写成

\[
\gamma=ae_i+be_j,\qquad
\delta=a'e_i+b'e_j,\qquad
a>a',\ b<b'.
\]

若 \(c_\gamma\ge c_\delta\) 且 \(h_\gamma\ge h_\delta\)，相减得

\[
(a-a')p_i
 =(b'-b)p_j
 +(c_\gamma-c_\delta)p_k
 +(h_\gamma-h_\delta)m.
\]

左侧是 \(\gamma\) 的严格因子，属于 \(U\)。若最后一个系数为正，它离开 \(A\)；若为零，它有另一份表达。两种情况都矛盾。若两个不等式同时反向，交换等式两侧便对 \((b'-b)p_j\) 得到相同矛盾。因此两对坐标必须严格反序。证毕。

对某一坐标对任选 \(r\) 个正进位混合边界，按输出系数递增排序，则

\[
0\le c_1<\cdots<c_r<b_k,\qquad
h_1>\cdots>h_r\ge1.
\]

从而

\[
r\le b_k,\qquad
\sum_{\ell=1}^r h_\ell
 \ge\frac{r(r+1)}2.
\tag{14}
\]

同一坐标对还至多有一个零进位混合边界，其输出系数为 \(b_k\)。连同纯边界及可能的三元边界，这给出

\[
|\Gamma|\le b_1+b_2+b_3+7.
\tag{15}
\]

式 (15) 随原纯轴截断变化；它不是常数个原 \(V\) 边界的断言。式 (14) 是有效整数余量，能否加强某个完整线性预算还取决于全部端点的净系数。

## 完整 \(A\) 上的净容量恒等式

写

\[
c=qm-\rho,\qquad 0\le\rho<m,\qquad
s_w=(\rho+w)\bmod m.
\]

由式 (8) 有

\[
w=c-m\lambda(w)+s_w.
\]

对任意正确的 Apéry 加法关系

\[
P=(x,y;w),\qquad x+y=w+hm,\qquad x,y,w\in A,
\]

定义线性算子和剩余类常数

\[
\partial_P f=f(x)+f(y)-f(w),\qquad
\eta_P=\frac{c+s_x+s_y-s_w}{m}.
\]

于是

\[
\partial_P\lambda=\eta_P-h.
\tag{16}
\]

重复端点按重数计。对于混合边界 \(\gamma\)，任选其支撑内的一个坐标 \(\ell\)，取

\[
x_\gamma=(\gamma-e_\ell)\cdot p,\qquad
y_\gamma=p_\ell,\qquad
w=w_\gamma.
\]

两个输入均在 \(U\)，但式 (11) 中零进位行的输出在 \(D\)，必须保留这个原 Apéry 变量。

选择若干零进位关系 \(R\)，以及若干正进位混合边界组 \(g\)。每组只使用一个坐标对，但不同组可以重叠。记

\[
r_g=|g|,\qquad
\ell_g=\frac{r_g(r_g+1)}2,\qquad
D_g=\sum_{\gamma\in g}\partial_\gamma,\qquad
E_g=\sum_{\gamma\in g}\eta_\gamma.
\]

由式 (14)、(16) 得

\[
\partial_R\lambda=\eta_R,\qquad
-D_g\lambda\ge\ell_g-E_g.
\tag{17}
\]

为每个 \(w\in A\) 选择已证实的基线 \(b_w\le\lambda(w)\)，令

\[
\mu_w=\lambda(w)-b_w\ge0.
\]

取一个已知 \(\mu_w=0\) 的集合 \(\mathcal C\subseteq A\)。允许所有零行乘子 \(\alpha_R\in\mathbb R\)，并取正组乘子 \(\theta_g\ge0\)。把算子按 \(A\) 中的所有端点展开，定义

\[
A_w^{\mathrm{net}}
 =\sum_R\alpha_R\,\partial_R(w)
  -\sum_g\theta_g\,D_g(w),
\tag{18}
\]

其中 \(\partial_R(w)\)、\(D_g(w)\) 表示相应变量的线性系数。再令

\[
\begin{aligned}
H={}&\sum_{w\in A}b_w
 +\sum_R\alpha_R(\eta_R-\partial_R b)\\
 &+\sum_g\theta_g(\ell_g-E_g+D_g b).
\end{aligned}
\tag{19}
\]

**命题 6.** 上述量满足精确恒等式

\[
\begin{aligned}
n-H={}&
 \sum_{w\in A\setminus\mathcal C}
 (1-A_w^{\mathrm{net}})\mu_w\\
 &+\sum_g\theta_g
 \left(\sum_{\gamma\in g}h_\gamma-\ell_g\right).
\end{aligned}
\tag{20}
\]

因此，若

\[
A_w^{\mathrm{net}}\le1
\qquad(w\in A\setminus\mathcal C),
\tag{21}
\]

则 \(n\ge H\)。若进一步 \(H\ge c/4\)，就得到该半群的 Wilf 不等式。

**证明。** 从式 (16) 减去基线：

\[
\partial_R\mu=\eta_R-\partial_Rb,\qquad
D_g\mu=E_g-D_gb-\sum_{\gamma\in g}h_\gamma.
\]

用所选乘子相加，再从 \(n=\sum_A b_w+\sum_A\mu_w\) 中减去式 (19)，得到式 (20)。右侧第二项由式 (14) 非负，第一项在式 (21) 下非负。证毕。

所有共享输入、共享输出和重叠组都通过式 (18) 使用同一个变量的净容量。因而三角余量不能在若干局部不等式里各自获得额外的独立容量。本文没有给出使式 (21) 与 \(H\ge c/4\) 对所有半群同时成立的乘子选择。任何对 \(D\) 中元素采用的正基线也都需要单独证明；不能统一预设 \(\lambda(w)\ge1\)。

完整权重预算也显示丢弃 \(D\) 的具体代价。令

\[
\sigma_V=\sum_{z\in V}z,
\]

并任取原最大值的一份真实表达 \(M=v\cdot p\)，允许 \(M\in D\)。按剩余类写 \(w_r=r+k_rm\)，每类恰有 \(k_r\) 个缺口，故

\[
g=\frac1m\sum_{w\in A}w-\frac{m-1}{2}.
\]

结合 \(c=M-m+1\)、\(n=c-g\) 及 \(W=4n-c\)，得到

\[
mW
 =(3mv-4\sigma_V)\cdot p
  -4\sum_{w\in D}w-m(m-1).
\tag{22}
\]

因此将完整指数域直接换成 \(V\) 会漏掉真实的负项 \(-4\sum_Dw\)。若要恢复完整指数公式，必须为每个 \(w\in D\) 选择一份表达，并把这些表达加入 \(\sigma_V\)。同样，不能把 \(m\) 改成 \(|V|\)、把 \(n\) 改成 \(\sum_U\lambda\)，或把原最大值及完整链顶替换为 \(V\) 中的极大元。

## 完整唯一表达情形的线性冗余

本节额外假设 \(D=\varnothing\)，记完整唯一表达域为 \(B=V\)。此时 \(|B|=m\)，且 \(\phi|_B\) 双射。固定这个有限下闭集及其剩余类标记；对任意 \(x\in\mathbb N^3\)，以 \(\beta_x\in B\) 表示同剩余类的唯一向量。

考虑正实权重 \(\omega_i>0\)。对全部最小禁点 \(\varepsilon\in\Gamma\) 同时施加原单位进位约束

\[
h_\varepsilon(\omega)
 =\frac{(\varepsilon-\beta_\varepsilon)\cdot\omega}{m}
 \ge1.
\tag{23}
\]

这些约束在原整数权重 \(p\) 处成立：完整 Apéry 集没有多表达值，最小禁点都具有正进位。

**命题 7.** 在式 (23) 已完整列入的线性系统中，同一坐标对的边界按输出系数递增排列后，较早边界的进位减去较晚边界的进位至少为 \(1\)。这些差值下界及式 (14) 的三角和下界，都是已有单位行的非负组合与非负常数的推论。

**证明。** 首先，对于任何 \(x\notin B\)，取 \(\varepsilon\le x\) 为一个最小禁点，作替换

\[
x\longmapsto x-\varepsilon+\beta_\varepsilon.
\]

替换保持非负整数向量和剩余类，且在满足式 (23) 的正权重下，权重每步至少下降 \(m\)。所以有限步后到达 \(B\)，终点必为 \(\beta_x\)。固定这样一条有限替换路径，便得到向量恒等式及其权重形式

\[
\frac{(x-\beta_x)\cdot\omega}{m}
 =\sum_{\varepsilon\in\Gamma}
  N_\varepsilon h_\varepsilon(\omega),
\qquad
N_\varepsilon\in\mathbb N,\qquad
\sum_\varepsilon N_\varepsilon\ge1.
\tag{24}
\]

可先在原权重 \(p\) 下选定路径；固定后的向量恒等式对所有实权重成立。

取同一坐标对上的两个边界

\[
\gamma=ae_i+be_j,\qquad
\delta=a'e_i+b'e_j,\qquad
a>a',\ b<b'.
\]

其输出为 \(c_\gamma e_k,c_\delta e_k\)，且由命题 5，两个 \(c\) 不相等。先设 \(c_\gamma<c_\delta\)。定义

\[
x=(a-a')e_i+(c_\delta-c_\gamma)e_k,
\qquad
y=(b'-b)e_j.
\]

\(y\) 是 \(\delta\) 的严格因子，所以在 \(B\)；两向量有相同剩余类且不相等，所以 \(x\notin B\) 且 \(\beta_x=y\)。因此

\[
h_\gamma(\omega)-h_\delta(\omega)
 =\frac{(x-y)\cdot\omega}{m}
 =\sum_\varepsilon N_\varepsilon h_\varepsilon(\omega)
 \ge1.
\tag{25}
\]

若 \(c_\gamma>c_\delta\)，则改取

\[
x'=(b'-b)e_j+(c_\gamma-c_\delta)e_k,
\qquad
y'=(a-a')e_i,
\]

相同论证给出 \(h_\delta-h_\gamma\ge1\)。

现在对任取的 \(r\ge1\) 个边界按 \(c_1<\cdots<c_r\) 排序。其三角余量满足恒等式

\[
\sum_{j=1}^r h_j-\frac{r(r+1)}2
 =r(h_r-1)
  +\sum_{j=1}^{r-1}
   j\bigl((h_j-h_{j+1})-1\bigr).
\tag{26}
\]

每个相邻差由式 (25) 表示为 \(\sum N_\varepsilon h_\varepsilon\)，故

\[
(h_j-h_{j+1})-1
 =\sum_\varepsilon N_\varepsilon(h_\varepsilon-1)
  +\left(\sum_\varepsilon N_\varepsilon-1\right).
\]

全部系数及最后常数均非负；\(h_r-1\) 本身就是一个单位行。因此式 (26) 给出所述精确线性冗余。证毕。

该结论要求完整唯一表达域及全部最小禁点单位行。对只使用部分行的系统，三角和可以是有效压缩；对 \(D\ne\varnothing\) 的原 \(V\)，本节的满射标记与全正进位归约不能直接套用。式 (20) 是保留完整原 \(A\) 时仍有效的预算表达。

## 一个满足全部六点唯一性的原半群

取

\[
S=\langle96,105,133,140\rangle,\qquad
m=96,\qquad
(p_1,p_2,p_3)=(105,140,133)
              =7(15,20,19),
\]

并记 \(T_0=\langle15,20,19\rangle\)。这些数的最大公约数为 \(1\)，且三个 \(p_i\) 都在 \(m\) 与 \(2m\) 之间，所以它们连同 \(m\) 均为最小生成元。

先确定全 \(T_0\) 的唯一表达域。关系

\[
4\cdot15=3\cdot20=60,
\qquad
5\cdot19=5\cdot15+20=15+4\cdot20=95
\tag{27}
\]

说明盒子外的所有向量都多表达。反之，若

\[
0\le x\le3,\qquad
0\le y\le2,\qquad
0\le z\le4,
\]

另一份表达的 \(19\) 坐标由模 \(5\) 同余必为 \(z+5t\)，其中 \(t\ge0\)。但 \(15x+20y\le85<95\)，故 \(t=0\)。剩余关系 \(3x+4y=3x'+4y'\) 的整数解满足 \(x'=x+4s,\ y'=y-3s\)，非负性和盒子上界迫使 \(s=0\)。因此

\[
V_\infty=[0,3]\times[0,2]\times[0,4]\cap\mathbb Z^3,
\qquad
G=\{4e_1,3e_2,5e_3\}.
\tag{28}
\]

缩放因子 \(7\) 不改变表达。

由于

\[
96=20+4\cdot19\in T_0,\qquad \gcd(7,96)=1,
\]

原 Apéry 集满足

\[
A=7\,\operatorname{Ap}(T_0,96).
\tag{29}
\]

为证明此式，Apéry 元素的表达不能含 \(96\)，所以它必为 \(7t\)。若 \(7t-96=a96+7s\) 且 \(a\ge0,\ s\in T_0\)，则 \(a+1=7\ell\)、\(t-s=96\ell\)，其中 \(\ell\ge1\)。这等价于 \(t-96\in T_0\)；反向可用 \(7t-96=6\cdot96+7(t-96)\) 验证。

\(96\) 在 \(T_0\) 的唯一表达是 \(\eta=(0,1,4)\)，因为它位于式 (28) 的盒子内。对盒子内的唯一表达 \(\alpha\)，有

\[
\alpha\cdot(15,20,19)-96\in T_0
\quad\Longleftrightarrow\quad
\alpha\ge(0,1,4).
\]

反向显然；正向把差值的一份表达加上 \(\eta\)，再用 \(\alpha\) 的唯一性即可。故原域为

\[
V=V_\infty\setminus\{(x,y,z):y\ge1,\ z\ge4\},
\qquad
|U|=60-8=52,\qquad |D|=44.
\tag{30}
\]

它的全部最小边界是

\[
\Gamma=\{4e_1,3e_2,5e_3,e_2+4e_3\}.
\tag{31}
\]

前三个纯边界均零进位，输出属于 \(D\)；最后一个混合边界满足

\[
p_2+4p_3=672=7m,
\qquad c_\gamma=0,\quad h_\gamma=7.
\]

原首次多表达值只有 \(420=7\cdot60\)。事实上式 (28) 表明全部多表达值构成 \((60+T_0)\cup(95+T_0)\)，而 \(95=60+15+20\)，所以该集合就是 \(60+T_0\)。\(60<96\) 使其在式 (29) 中仍为原首次值。

然而

\[
665=5p_3=5p_1+p_2=p_1+4p_2\in A
\tag{32}
\]

是后续多表达值。它只有所列三份表达：在未缩放的 \(95\) 上，模 \(5\) 使 \(19\) 坐标为 \(0\) 或 \(5\)；坐标为零时 \(3x+4y=19\) 只有 \((x,y)=(5,1),(1,4)\)。纯禁型 \(5e_3\) 不包含首次值的任何表达 \(4e_1\) 或 \(3e_2\)。因此“只有一个原首次值”不能删除继承值产生的纯表达禁型。

再定义需要检查的六个点

\[
\alpha_i=(1,1,1)+e_i,\qquad
\theta_i=(2,2,2)-e_i.
\]

它们在 \(T_0\) 的权重分别为

\[
(\alpha_i\cdot(15,20,19))_{i=1}^3
 =(69,74,73),
\]

\[
(\theta_i\cdot(15,20,19))_{i=1}^3
 =(93,88,89).
\]

六点都在式 (28) 的盒子内，权重均小于 \(96\)，所以它们全部属于原 \(V\)。这个例子在六点唯一的前提下仍出现式 (32) 的继承纯禁型。

为保留真实的列长，继续纸面求出原最大值。对 \(T_0\) 模 \(15\)，关系 \(3\cdot20=4\cdot15\) 和 \(5\cdot19=5\cdot15+20\) 把任意表达化为

\[
15a+20b+19d,\qquad
a\ge0,\quad0\le b\le2,\quad0\le d\le4.
\]

这十五个 \(20b+19d\) 的模 \(15\) 类互异：先模 \(5\) 确定 \(d\)，再模 \(3\) 确定 \(b\)。所以它们正是 \(\operatorname{Ap}(T_0,15)\)，最大值为 \(116\)，从而 \(F(T_0)=101\)。一般地，对正的 \(q\in T_0\)，有 \(\max\operatorname{Ap}(T_0,q)=F(T_0)+q\)：\(F+q\) 属于该 Apéry 集，更大的数减去 \(q\) 后已经在 \(T_0\)。结合式 (29) 得

\[
M=7(101+96)=1379,\qquad c=1284.
\tag{33}
\]

同一十五点集合的权重和为 \(870\)，故 \(g(T_0)=870/15-7=51\)。由完整 Apéry 权重公式，

\[
\sum_{t\in\operatorname{Ap}(T_0,96)}t
 =96\left(51+\frac{95}{2}\right)=9456.
\]

因此原半群的完整预算为

\[
\sum_{w\in A}w=66192,\qquad
g(S)=642,\qquad n=642,\qquad W=1284.
\tag{34}
\]

最后看从 \(0\) 开始的完整 \(p_3\)-链。它恰为

\[
C=\{jp_3:0\le j\le8\}.
\]

当 \(j\le5\) 时，未缩放权重 \(19j<96\)；而 \(j=6,7,8\) 时，减去 \(96\) 分别得到 \(18,37,56\)，均不在 \(T_0\)。例如模 \(5\) 分别迫使 \(19\) 的系数至少为 \(2,3,4\)，已经超过相应目标。到 \(j=9\) 时，\(171-96=75\in T_0\)，此后都离开 Apéry 集。由式 (30)，该链的唯一初段恰为 \(j=0,\ldots,4\)。所以

\[
N(C)=9,\qquad r(C)=5,\qquad
u_C=532,\qquad t_C=1064,
\]

\[
\lambda(u_C)=8,\qquad
\lambda(t_C)=3,\qquad
r(C)(\lambda(u_C)-\lambda(t_C))=25.
\tag{35}
\]

这一条完整链在式 (9) 中具体给出

\[
9\cdot3=5\cdot8-25+4\cdot3.
\]

因此即使全 \(T\) 只有纯禁型、原首次值只有一个且六个指定点都唯一，继承纯禁型仍改变原唯一初段，而完整链顶与 \(D\) 的预算仍不可省略。

## 已闭合部分与未闭合部分

本文已经给出全 \(T\) 至多六个最小表达禁型、原 Apéry 链至多三个正门槛及至多 \(64\) 个 \(r\) 向量、原 \(V\) 二元边界的严格反序与三角和，以及保留全部原 Apéry 变量的净容量恒等式。完整唯一表达情况下，三角和又有原单位行的明确冗余证书。

尚未闭合的是：如何仅由这些结构，对全部原半群构造满足式 (21) 且 \(H\ge c/4\) 的统一乘子，或以其他全局预算支付式 (9) 的跨界损失。有限门槛与正整数余量本身都不能代替这一付款证明。

## 记录与审查

本稿形成于 2026-09-07（Asia/Shanghai）。本批研究以全文阅读研究入口 ENTRY.md 为前提，采用自含纸面推导。

* 作者 modular_proof 已全文读回数学正文；负责人已全文阅读并重建全部七个命题、三十五个编号式及未编号证明，结果为 PASS。
* 实际参与构造的 minimal_carry_final_audit 与 modular_geometry/topology/planar 均已完整阅读 ENTRY.md 和全稿，各自完成全部结论的参与者全文交审，结果均为 PASS。两者的身份均是构造参与者。
* 未参与本稿构造者已完成 [独立全文终审](review-unique-expression-boundary.md)，七个命题、三十五式及全部未编号证明 PASS；负责人已完整阅读并重建审查报告。
* 本批数学程序、参数扫描、研究联网及 Git 操作均为零；文件操作仅新增和整理本稿，未修改旧稿或主文。
