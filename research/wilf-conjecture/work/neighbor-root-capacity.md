# 非邻接与分量根的联合容量

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，沿 [混合分解的联合支持容量](mixed-exchange-capacity.md) 继续保留上一批舍去的权。全文与独立子审均为纸笔工作，没有运行数学程序、扫描参数、联网、操作 Git 或读取其他研究单元。

本文给出三类可以同时相加的一般增量：左 primitive 图的非邻接强制保留整份 PD 权；Apéry 纤维的不同分解分量之间保留根容量；PP 与取整剩余也可逐项加入而不重复计数。支持倒数阈值由此进一步改为一个依赖共同邻域、分量数及非 Apéry PP 权的充分条件。

另给出一个真实左父图含三角形及不交边的五生成元无限族。仅用全部非左交换森林时仍缺 \(t-4\)，但一个和值恰为 \(c+m\) 的 PP 对就给出严格余量四。这个族的原支持下界已经为正，因此它用于显示遗漏容量的来源，不被宣称为此前全部充分条件之外的新 Wilf 区域。

一般 Wilf 猜想仍未解决。上一批原支持下界的普遍非负已经被真实端点否定；本文不复活该候选，也没有证明本批增强证书在全部半群上自动非负，不作文献新颖性判断。

## 原预算

先设 \(c>m\)。记 \(P\) 为最小生成元集，并沿用

\[
A=\operatorname{Ap}(S,m),\qquad
P_L^*=(P\cap[0,c))\setminus\{m\},\qquad
k=|P_L^*|=p-1,
\]

\[
Z=(A\cap[1,c))\setminus P,\quad h=|Z|,
\qquad \mathcal R=(A\cap[c,c+m))\setminus P,
\]

\[
R=R_P=|P\cap[c,c+m)|,\qquad e=p+R,
\qquad q=\left\lceil\frac cm\right\rceil,\quad\rho=qm-c,
\]

\[
\lambda(x)=\left\lceil\frac{c-x}{m}\right\rceil,
\quad N_P=\sum_{a\in P_L^*}\lambda(a),\quad
N_D=\sum_{z\in Z}\lambda(z),\quad
n=q+N_P+N_D,\quad W=en-c.
\]

允许对池 \(\mathcal P\) 包括无序 PP 对，允许对角，以及角色不同的 PD 对 \((b,z)\in P_L^*\times Z\)。对 \(\alpha\) 记实际和值为 \(s(\alpha)\)，实际链权为 \(\omega_\alpha\)。和值 \(w\) 的纤维为 \(\mathcal P_w\)，对数、总权、最大权分别为 \(r_w,T_w,M_w\)。令

\[
k_w=\left\lceil\frac{2c-w}{m}\right\rceil,
\qquad \varepsilon_\alpha=\omega_\alpha-k_{s(\alpha)}\in\{0,1\},
\]

\[
\eta_w=\sum_{\alpha\in\mathcal P_w}\varepsilon_\alpha.
\]

所有非空允许纤维都有 \(k_w\ge1\)。由 [原父对预算](left-parent-budget.md) 与 [实际和值分组](additive-capacity.md)，

\[
\Omega=\sum_{w\notin A}T_w
+\sum_{w\in\mathcal R}(T_w-M_w),
\]

\[
E_{\rm par}+H_{\rm round}
=\sum_{w\in Z}(T_w-\ell_w),
\qquad \ell_w=q+\lambda(w)-1\le k_w.
\]

为每个右纤维选择最大权对，便实现 \(\Omega\)。若相应超额与异常数为 \(V_*,b_*\)，原精确式为

\[
\boxed{
W=(R-h)N_P+(R+2)N_D-h
 +E_{\rm par}+H_{\rm round}+\Omega
 +V_*+\rho-b_*.
}
\tag{1}
\]

其中 \(V_*\ge0\)、\(b_*\le\rho\)。下面的主要工作是加强式 (1) 中间三项的下界。

## 非邻接强制整份保留

对 \(z\in Z\)，取全部实际 primitive 支持

\[
\operatorname{Supp}(z)=\{a\in P_L^*:z-a\in S\},
\qquad t_z=|\operatorname{Supp}(z)|\ge1.
\]

它包含出现在任意一份实际分解中的根，不只使用某份 canonical 表示。

对每个左 primitive，定义实际允许邻域

\[
N_A(a)=\{b\in P_L^*:a+b\in A\cap[1,c)\}.
\]

这里允许检查 \(a=b\)，但只有 \(2a\) 确在左 Apéry 时才把自身纳入。另以 \(H\) 记仅保留这些不同端点邻接的简单图；它只记录 primitive 的左二项和，不能与全部实际左父对图混淆。实际邻域满足 \(N_A(a)\subseteq N_H[a]\)，所以默认允许自身的简单图闭邻域只是较弱判据。定义

\[
C_z=\bigcap_{a\in\operatorname{Supp}(z)}N_A(a),
\qquad
\mathcal F=\{(b,z)\in P_L^*\times Z:b\notin C_z\}.
\tag{2}
\]

**引理 1。** 每个 \((b,z)\in\mathcal F\) 的和值均不在 Apéry 中。

**证明。** 存在 \(a\in\operatorname{Supp}(z)\) 使 \(a+b\) 不在左 Apéry 中，这里完全允许 \(a=b\)。若 \(w=b+z\in A\)，则

\[
w=(a+b)+(z-a),\qquad z-a>0.
\]

因子闭性使 \(a+b\in A\)。又 \(w<c+m\)，被减去的正因子至少为 \(m\)，所以 \(a+b<c\)，矛盾。证毕。

上一批对 PD 对分配的系数与基权是

\[
\theta_{b,z}=1-\frac1{|\operatorname{Supp}(z)\cup\{b\}|},
\qquad
\mathcal B_{\rm supp}=\sum_{(b,z)}\theta_{b,z}k_{b+z}.
\]

引理 1 允许对 \(\mathcal F\) 中每个实际对把它升级为完整链权。相应增量为

\[
\mathcal D_{\rm force}
=\sum_{(b,z)\in\mathcal F}
\bigl(\lambda(b)+\lambda(z)-\theta_{b,z}k_{b+z}\bigr)\ge0.
\tag{3}
\]

这是逐对升级，尚未强制的其他 PD 对仍保留原系数，因此同一个非 Apéry 纤维中的多个表示不会导致重计。

**推论 2。** 若同一个 \(z\) 的全部实际支持跨越 \(H\) 的两个连通分量，则 \(C_z=\varnothing\)，全部 \((b,z)\) 都强制保留，总权为

\[
N_P+k\lambda(z).
\]

事实上，共同闭邻点若存在，就会把两个分量连在一起。这里排除 \(P_L^*\) 延伸已经足够：\(z+m\) 永不属于 Apéry；右 primitive 加上 composite \(z\) 至少为 \(c+2m\)，也超过最大 Apéry 值。因此每个 primitive 延伸都不再是 Apéry，\(z\) 在任意 canonical Apéry 截面中也必为极大点。这个结论依赖全部实际支持；只看某一份表示会漏掉跨分量的等权表达。

## Apéry 纤维的分量根

对 \(w\in Z\cup\mathcal R\)，仍以 PD 表示为顶点构造交换图 \(\Gamma_w\)：根 \(a\ne b\) 相连，当且仅当 \(w-a-b\in S\setminus\{0\}\)，且两个余部都在 \(Z\)。记

\[
v_w=\#\{\text{PD 表示}},\qquad
c_w=\#\{\Gamma_w\text{ 的连通分量}},\qquad
\pi_w=\#\{\text{PP 表示}}.
\]

空 PD 图按 \(v_w=c_w=0\) 计。令

\[
\kappa_w=\pi_w+c_w\ge1.
\tag{4}
\]

上一批的支持引理给出

\[
\sum_{b+z=w}\theta_{b,z}
\le\operatorname{rank}\Gamma_w=v_w-c_w.
\tag{5}
\]

整个纤维只扣掉一份左基准或一个右选对；但式 (5) 在每个 PD 分量都留下一个根，又没有使用 PP。因此尚有

\[
(r_w-1)-(v_w-c_w)=\pi_w+c_w-1=\kappa_w-1
\]

份基权可保留。定义

\[
\boxed{
\mathcal R_{\rm root}
=\sum_{w\in Z\cup\mathcal R}(\kappa_w-1)k_w.
}
\tag{6}
\]

每项非负。这里不假定 PP 本身永远未被选走：若右侧选了 PP，它恰使用全纤维唯一的扣除名额，PD 分量根仍能补替；若选了 PD，PP 就留在池中。

### 分量对应的关系桥

下面只解释固定 Apéry 值处的表达关系，不宣称一个未经证明的全局最小表示定理。

**引理 3。** 对固定 \(w\in Z\cup\mathcal R\)，把它的全部 primitive 表达作为顶点，共享一个 primitive 的表达相连。所得图的分量数恰为 \(\kappa_w\)。若允许使用全部较小实际和值的关系并添加正补表达，则仍不能跨越这些分量；加入 \(\kappa_w-1\) 条适当的新桥恰好足以把它们连通。

**证明。** Apéry 表达不会含 \(m\)，也不会含右 primitive 后再加一个正因子。因此全部表达都使用 \(P_L^*\)，且每个值的表达数有限。

一个 PP 表达不能与另一份不同表达共享 primitive：消去共有因子后，剩余 primitive 会被非平凡分解。因此每个 PP 自成分量，包括对角 PP。

对至少三项的表达，每个出现的 primitive 根对应一个 PD 顶点。含同一根的表达构成一个共享因子的团；两个根的表达族有交集，当且仅当存在一份至少三项表达同时含这两个根，等价于交换图中的边。故这些表达分量与 \(\Gamma_w\) 的分量一一对应，分量数合计为式 (4)。

若在较小值 \(u<w\) 上替换两份等权表达，再加同一个正补表达使总值为 \(w\)，两端至少共享补表达中的一个 primitive，所以这一步留在同一分量内。反过来，若两个表达共享 primitive \(a\)，消去它便得到和值 \(w-a<w\) 的关系。于是全部较小值关系生成的连通性恰为上述分量。

每条新桥至多把两个分量合并，所以至少需要 \(\kappa_w-1\) 条。任选各分量的代表表达，按一棵树连接它们即可达到该数。证毕。

因此式 (6) 的根容量确实对应不能由更小值关系提升得到的分量间桥，而不是给同一个交换环重新收费。这里的 \(\Gamma_w\) 分量解释仍使用不同 primitive 方向之间的交换；它与允许邻域是否含自身是两个不同定义。

## 可同时保留的取整与 PP 权

定义以下四项：

\[
\mathcal Q_L=\sum_{w\in Z}(\eta_w+k_w-\ell_w),
\qquad
\mathcal Q_R=\sum_{w\in\mathcal R}(\eta_w-1)_+,
\]

\[
\mathcal P_{\rm bad}
=\sum_{\substack{\alpha\text{ 是 PP}\\s(\alpha)\notin A}}\omega_\alpha,
\]

\[
\mathcal Q_{\rm bad}
=\sum_{\substack{(b,z)\notin\mathcal F\\b+z\notin A}}
\varepsilon_{(b,z)}.
\tag{7}
\]

这四项都非负。最后一项必须排除已升级到完整权的 \(\mathcal F\)，否则会重复计算该 PD 对的取整增量。

**定理 4。** 令

\[
\begin{aligned}
\mathcal C_{\rm nr}={}&\mathcal B_{\rm supp}
+\mathcal D_{\rm force}+\mathcal R_{\rm root}\\
&+\mathcal Q_L+\mathcal Q_R
+\mathcal P_{\rm bad}+\mathcal Q_{\rm bad}.
\end{aligned}
\tag{8}
\]

则有一般下界

\[
\boxed{E_{\rm par}+H_{\rm round}+\Omega\ge\mathcal C_{\rm nr}.}
\tag{9}
\]

**证明。** 对每个左纤维，精确有

\[
T_w-\ell_w=(r_w-1)k_w+\eta_w+(k_w-\ell_w).
\]

对每个右纤维，由 \(M_w=k_w+\mathbf1_{\{\eta_w>0\}}\)，精确有

\[
T_w-M_w=(r_w-1)k_w+(\eta_w-1)_+.
\]

将 \(r_w-1\) 分成 \(v_w-c_w\) 与 \(\kappa_w-1\)，前者由式 (5) 支付支持系数，后者支付根项，其余两项恰为式 (7) 的左、右取整项。

在非 Apéry 纤维中，把 PP 全权交给 \(\mathcal P_{\rm bad}\)。对 \(\mathcal F\) 中的 PD，支持项与式 (3) 的和恰为其全权；对其余 PD，已计权为

\[
\theta_{b,z}k_{b+z}+\varepsilon_{(b,z)}
\le k_{b+z}+\varepsilon_{(b,z)}
=\lambda(b)+\lambda(z).
\]

三类和值互不相交，每个对的基权与零一取整份额也只用一次。证毕。

证明还给出精确的未计余量

\[
\begin{aligned}
\mathcal G={}&
\sum_{w\in Z\cup\mathcal R}k_w
\left(\operatorname{rank}\Gamma_w-
\sum_{b+z=w}\theta_{b,z}\right)\\
&+\sum_{\substack{(b,z)\notin\mathcal F\\b+z\notin A}}
(1-\theta_{b,z})k_{b+z}\ge0,
\end{aligned}
\tag{10}
\]

并有 \(E_{\rm par}+H_{\rm round}+\Omega=\mathcal C_{\rm nr}+\mathcal G\)。这说明增强证书仍可能舍去交换秩相对于局部分配的余量，以及未被非邻接判定捕获的非 Apéry PD 基权。

### 原右尾项

式 (1) 的右超额与尾窗项也可以保留。右纤维满足 \(k_w\in\{q-1,q\}\)，故选择最大权对后，

\[
V_*=\#\{w\in\mathcal R:k_w=q,\ \eta_w>0\},
\]

\[
b_*=\#\{w\in\mathcal R:k_w=q-1,\ \eta_w=0\}.
\]

令 \(\mathcal T_{\rm tail}=V_*+\rho-b_*\ge0\)，得到

\[
\boxed{
W\ge(R-h)N_P+(R+2)N_D-h
 +\mathcal C_{\rm nr}+\mathcal T_{\rm tail}.
}
\tag{11}
\]

其与真实 \(W\) 的差恰为 \(\mathcal G\)。右尾项来自原式 (1) 的另一个位置，不与式 (7) 的纤维取整剩余重复计数。

## 邻域与根的充分阈值

先设 \(h>0\)，则 \(k\ge1,N_P>0\)。记

\[
n_z=|C_z|,\qquad U_z=\sum_{b\in C_z}\lambda(b),
\qquad
J_{\rm neigh}=\frac1{N_P}\sum_{z\in Z}\frac{U_z}{t_z},
\]

\[
B_0=\sum_{w\in Z\cup\mathcal R}(\kappa_w-1),
\qquad J_{\rm supp}=\sum_{z\in Z}\frac1{t_z}.
\tag{12}
\]

有 \(J_{\rm neigh}\le J_{\rm supp}\)。在共同邻域外使用完整权，在共同邻域内用 \(\theta\ge1-1/t_z\) 与 \(k_{b+z}\ge\lambda(b)+\lambda(z)-1\)，固定 \(z\) 的支持及强制项至少为

\[
\begin{aligned}
&(N_P-U_z)+(k-n_z)\lambda(z)\\
&\quad+\left(1-\frac1{t_z}\right)
\bigl(U_z+n_z(\lambda(z)-1)\bigr)\\
&=N_P-\frac{U_z}{t_z}
+\left(k-\frac{n_z}{t_z}\right)(\lambda(z)-1)
+(k-n_z).
\end{aligned}
\tag{13}
\]

最后两项非负。因此 \(\mathcal B_{\rm supp}+\mathcal D_{\rm force}\ge(h-J_{\rm neigh})N_P\)。又每个非 \(m\) 左 primitive 都有 \(\lambda\le q-1\)，所以

\[
N_P\le k(q-1),\qquad
\mathcal R_{\rm root}\ge(q-1)B_0\ge\frac{N_PB_0}{k}.
\tag{14}
\]

**推论 5。** 任一条件

\[
\boxed{R+\frac{B_0}{k}\ge J_{\rm supp},}
\tag{15}
\]

或适用范围更宽的邻域／PP 充分条件

\[
\boxed{
R+\frac{B_0}{k}+\frac{\mathcal P_{\rm bad}}{N_P}
\ge J_{\rm neigh}
}
\tag{16}
\]

都足以推出 \(W\ge(R+1)h\ge0\)。

事实上，将式 (13)、(14) 代入式 (11)，并保留非 Apéry PP 项，\(N_P\) 相关部分非负；其余至少为 \((R+2)N_D-h\ge(R+1)h\)。式 (15) 是丢去非邻接与 PP 改进后的条件。若 \(h=0\)，直接用空 \(Z\) 预算得到 \(W\ge RN_P\ge0\)，不定义含 \(N_P\) 分母的量；普通半群与 \(\mathbb N\) 另有 \(W=0\)。

这些是充分条件，不等价于一般 Wilf。即使式 (16) 不成立，精确系数、式 (13) 中的正项或式 (11) 的其他容量仍可能支付。

## 三角形加不交边的真实族

对整数 \(t\ge5\)，设

\[
m=3t+1,\quad a=m+1,\quad b=m+2,\quad d=m+3,
\quad c=tm,\quad f=c-3,
\]

\[
S_t=\langle m,a,b,d,f\rangle.
\tag{17}
\]

用 \(f\) 表示第五生成元，与 conductor、genus 和分量数区分。

### Apéry 最小性与真实 conductor

先看 \(T_t=\langle m,a,b,d\rangle\)。对余数 \(0\le r<m\)，候选

\[
w_r=\left\lceil\frac r3\right\rceil m+r
\]

由零个或一个 \(a\)、零个或一个 \(b\) 及若干 \(d\) 实现。任意表达的剩余增量为 \(i+2j+3u=r+vm\)、\(v\ge0\)，其项数至少为 \(\lceil(r+vm)/3\rceil\)，因此实际值不能低于该候选。这证明

\[
A(T_t)=\{jd:0\le j\le t\}
\ \dot\cup\ \{a+jd:0\le j\le t-1\}
\ \dot\cup\ \{b+jd:0\le j\le t-1\}.
\tag{18}
\]

最大值是 \(td=c+m-1\)，故 \(c(T_t)=c\)。值 \(f=c-3\) 的旧最小代表为 \(a+(t-1)d=f+m\)，所以 \(f\) 是旧缺口。由于 \(f+m\ge c\)，加入 \(f\) 后的全部正延伸已在旧半群中，故

\[
S_t=T_t\cup\{f\}.
\]

缺口 \(c-1\) 保留，真实 conductor 仍为 \(c\)。新 Apéry 集只把 \(a+(t-1)d\) 换成 \(f\)。前四个生成元小于 \(2m\)，新 \(f\) 又是旧缺口，故全部五个均 primitive；它们都在左侧，\(p=e=5,R=0\)。右 Apéry 值恰为

\[
V=b+(t-1)d=c+m-2,\qquad D=td=c+m-1.
\]

### 左链与全部表达

左 composite 为三条不交链

\[
D_j=jd\quad(2\le j\le t-1),
\]

\[
A_j=a+jd,\quad B_j=b+jd\quad(1\le j\le t-2).
\tag{19}
\]

关系

\[
2a=m+b,\qquad a+b=m+d,\qquad 2b=a+d
\tag{20}
\]

还给出 \(3b=m+2d\)。因此 Apéry 表达不能含两个 \(a\)、不能同时含 \(a,b\)、不能含三个 \(b\)。所有表达遂限于纯 \(d\)、\(a+d\) 型、\(b+d\) 型，以及 \(2b+d\) 型；最后一种恰是 \(A_j\) 的另一份表达。第五生成元 \(f=c-3\) 大于全部左 composite，不能进入其表达。

故三类全部实际支持分别为

\[
\operatorname{Supp}(D_j)=\{d\},\quad
\operatorname{Supp}(A_j)=\{a,b,d\},\quad
\operatorname{Supp}(B_j)=\{b,d\}.
\tag{21}
\]

特别是 \(2b=a+d\) 不能从支持分析中省略。

全部实际左父图含三角形 \(\{b,d,2d\}\)：三个和值 \(b+d,b+2d,3d\) 都在左侧；另有与这三个顶点不交的边 \(\{a,3d\}\)，因为 \(a+3d=A_3\) 在左侧。因此其分数匹配数至少为 \(3/2+1=5/2\)，已经越过非环边两两相交的区域。

链长为

\[
\lambda(a)=\lambda(b)=\lambda(d)=t-1,\quad\lambda(f)=1,
\]

\[
\lambda(D_j)=t-j,\qquad
\lambda(A_j)=\lambda(B_j)=t-j-1.
\]

求和得到

\[
q=t,\quad\rho=0,\quad h=3t-6,\quad N_P=3t-2,
\quad N_D=\frac32(t-2)(t-1),
\]

\[
n=\frac{3t^2-t+2}{2},\qquad
W=\frac{9t^2-7t+10}{2}.
\tag{22}
\]

### 全部允许对与左父预算

四个非 \(m\) primitive 给出十个 PP 对。左 PP 为 \(\{a,d\},\{b,b\},\{b,d\},\{d,d\}\)；右 PP 为 \(\{a,f\},\{b,f\}\)；非 Apéry PP 为 \(\{a,a\},\{a,b\},\{d,f\},\{f,f\}\)。它们的和值位置分别由式 (20) 和 \(f+a=V,f+b=D,f+d=c+m\) 核对。

左纯链 \(D_j\) 每值一个父对。\(B_1\) 有一个 PP 父对，\(B_j\)、\(j\ge2\) 有两个 PD 父对。\(A_1\) 有两个 PP 父对，\(A_j\)、\(j\ge2\) 有三个 PD 父对，分别来自根 \(a,b,d\)。因此

\[
\begin{aligned}
Q_D&=\frac{(t-2)(3t-1)}2,\\
Q_B&=3(t-2)(t-1)-2,\\
Q_A&=\frac{9t^2-25t+10}{2},
\end{aligned}
\]

\[
Q_L=9t^2-25t+10.
\]

额外父对由 \(A_1\) 的第二份 PP、各 \(A_j\) 的两份额外 PD 及各 \(B_j\) 的一份额外 PD 提供；每个左父对的取整补偿恰为一。故

\[
E_{\rm par}=\frac{9t^2-35t+30}{2},\qquad
H_{\rm round}=6t-14.
\tag{23}
\]

完整数量核对为

| 对类 | 左 Apéry | 右 Apéry | 非 Apéry | 合计 |
| --- | ---: | ---: | ---: | ---: |
| PP | \(4\) | \(2\) | \(4\) | \(10\) |
| PD | \(6t-18\) | \(3\) | \(6t-9\) | \(12t-24\) |

保留全部左父对后的精确缺额为

\[
\boxed{
\Delta=hN_P+h-2N_D-E_{\rm par}-H_{\rm round}
=\frac{3t^2-t-2}{2}.
}
\tag{24}
\]

### 非左纤维与单个 PP 的支付

所有非左 PD 纤维可按下面各类完整列出。

首先，\(t-2\) 个非 Apéry 和

\[
a+B_j=b+A_j=m+(j+1)d,\qquad1\le j\le t-2,
\]

各有两个 PD 顶点和一条交换边，边权为 \(2t-j-2\)。这些边的总权为

\[
F_0=\frac32(t-2)(t-1).
\]

其次，旧值 \(U=a+(t-1)d=f+m\) 已变成非 Apéry。它有三个 PD 顶点，根为 \(a,b,d\)，每对权为 \(t\)。交换图是路径 \(a-d-b\)，不是三角形：\(a-d\) 的核为 \((t-2)d\)，\(b-d\) 的核为 \(B_{t-3}\)，均合法；而 \(a-b\) 的核为

\[
(t-1)d-b=(t-2)d+1=A_{t-2}-m,
\]

是缺口。因此此处森林秩为二，权为 \(2t\)。

右值 \(V\) 有 PP \(\{a,f\}\) 及两个 PD \(\{b,D_{t-1}\},\{d,B_{t-2}\}\)，后两者形成权 \(t\) 的一条边。右值 \(D\) 有 PP \(\{b,f\}\) 及唯一 PD \(\{d,D_{t-1}\}\)，交换图为单点。全部右允许对权均为 \(t\)。

其余非 Apéry PD 全是孤立纤维：\(\{a,A_j\}\) 的余部若改用根 \(b\) 或 \(d\)，会因式 (20) 而退出 Apéry；新增 \(\{f,z\}\)、\(z\in Z\) 的和值均至少为 \(c+2m+1\)，而所有只用根 \(a,b,d\) 的 PD 和都不超过 \(c+m-1\)，所以彼此不混合。

这穷尽表中的非左 PD。全部非左交换森林的最大总权恰为

\[
F=F_0+3t=\frac{3t^2-3t+6}{2},
\qquad\boxed{\Delta-F=t-4>0.}
\tag{25}
\]

但是 PP 对 \(\{f,d\}\) 的和值为 \(c+m\)，必在 Apéry 外，链权为 \(1+(t-1)=t\)。它与全部森林所用 PD 对不交。因此，只保留森林与这一份 PP，就有

\[
\boxed{W\ge-\Delta+F+t=4.}
\tag{26}
\]

森林选根论证对右纤维最多扣掉一个选对；非 Apéry 纤维的所有表示本来都未用。因此式 (26) 不要求右侧固定选 PD 或固定选 PP，也没有借用一个左父对两次。

这反驳的是“删去其他未用池后，非左森林自己支付”的加强，不反驳原来保留非 Apéry 整池的森林不等式，更不是 Wilf 反例。

### 遗漏容量的完整分解

非 Apéry PP 的总权为 \(5t-2\)。孤立非 Apéry PD 的两部分总权为

\[
F_0,\qquad h+N_D=\frac32(t-2)(t+1),
\]

合计为 \(3t(t-2)\)。选择右 PP 表示后，前述非 Apéry 两点纤维、三点路径及两个右 PD 分量在森林之外留下的根权又恰为 \(F\)：两点纤维留下 \(F_0\)，三点路径留下 \(t\)，两个右 PD 分量共留下 \(2t\)，其中包括右值 \(D\) 的单点 PD 分量。于是

\[
\Omega=2F+(5t-2)+3t(t-2)=6t^2-4t+4.
\tag{27}
\]

其中 \(\Omega_{\rm nonA}=6t^2-7t+4\)，两个右纤维保留 \(3t\)。\(\rho=0\) 且所有右选权为 \(q\)，故准确恢复

\[
W=\Omega-\Delta=\frac{9t^2-7t+10}{2}.
\]

这三类遗漏分别展示 PP、孤立对与分量根各自的作用。主定理的非邻接判定在此也真实可用：primitive 左图只有 \(a-d,b-d\) 两条非环边，\(f\) 为孤立点；实际允许邻域分别为 \(N_A(a)=\{d\}\)、\(N_A(b)=\{b,d\}\)、\(N_A(d)=\{a,b,d\}\)、\(N_A(f)=\varnothing\)。于是全部 \(f+Z\)、全部 \(a+A_j\)，以及相应共同邻域外的对，都可不先枚举右纤维就判定为非 Apéry。

## 与原支持界的关系

本族已经被上一批原支持下界支付，不能把式 (26) 误报为新的未覆盖 Wilf 类。由式 (21)，三条链对 \(\mathcal B_{\rm supp}\) 的贡献分别为

\[
\frac74(t-2)(t-1),\qquad
\frac{27}{8}(t-2)(t-1),\qquad
\frac{17}{6}(t-2)(t-1).
\]

这些值可逐项核对：在同一条链上，三个小 primitive 与 \(z\) 的 \(k\) 分别为纯链的 \(2t-j-1\) 或混合链的 \(2t-j-2\)；\(f+z\) 的 \(k\) 恰为 \(\lambda(z)\)，比实际对权少一。纯链的非零系数为三个 \(1/2\)；\(A_j\) 的系数为三个 \(2/3\) 与一个 \(3/4\)；\(B_j\) 的系数为两个 \(1/2\) 与两个 \(2/3\)。因此

\[
\mathcal B_{\rm supp}=\frac{191}{24}(t-2)(t-1).
\]

原基项为 \(-6t(t-2)\)，故原证书已给

\[
W\ge\frac{(t-2)(47t-191)}{24}>0
\qquad(t\ge5).
\tag{28}
\]

这里保留该比较，正是为了区分新的一般容量机制与一族已经成立的 Wilf 结论。最小预设成员为 \(\langle16,17,18,19,77\rangle\)，\(c=80,\Delta=34,F=33\)，单个 PP 对 \(\{77,19\}\) 的权为五，式 (26) 给四；全部这些数均为纸面代入，没有执行程序。

增强证书本身在同一族上的值也可精确核对。由实际允许邻域，\(C_{D_j}=\{a,b,d\}\)、\(C_{A_j}=\{d\}\)、\(C_{B_j}=\{b,d\}\)。所以所有非 Apéry PD 都被强制保留，只有 \(\{a,D_{t-1}\},\{b,B_{t-2}\},\{d,A_{t-2}\}\) 这三个和值为 \(U=f+m\) 的 PD 例外；它们的 \(\theta\) 为 \(1/2,1/2,2/3\)，留下式 (10) 中的 \(4t/3\)。Apéry 纤维中，只有 \(A_j\)、\(2\le j\le t-2\) 还留下交换秩松弛：其图为三顶点路径，秩二而系数和为 \(5/3\)，各留下 \(k_{A_j}/3\)。这里左纤维自身的 \(k_{A_j}=2t-j-1\)，不能与上一段“小 primitive 加 \(A_j\)”的延伸和值所用 \(2t-j-2\) 混淆。因此

\[
\mathcal G
=\frac13\sum_{j=2}^{t-2}(2t-j-1)+\frac{4t}{3}
=\frac{t^2-t+2}{2}.
\]

本族 \(\mathcal T_{\rm tail}=0\)，式 (11) 的证书值恰为 \(W-\mathcal G\)。代入式 (22) 后，完整增强下界为

\[
\boxed{
W\ge4t^2-3t+4>0
\qquad(t\ge5).
}
\tag{29}
\]

式 (29) 右侧是代入已独立算出的真实余量后，对增强证书数值的核对，并未用它反向证明一般定理。最小成员的原支持下界为 \(11/2\)，增强下界为 \(89\)，真实余量为 \(100\)；新增容量与仍未计入的余量均清楚可见。

## 证据与剩余范围

非邻接引理、跨分量支持推论、分量根与关系桥、可同时相加的取整项、两个阈值及无限族的全部实际纤维均经独立纸笔复核。本批数学执行次数为零，没有新增核验程序或计算 JSON。

增强证书始终保留原实际半群与允许对池，不按分解词重复收费。它比原支持界保留更多容量，但式 (11) 的右边尚未被证明对全部半群非负；不能从所有新增项非负推出旧负项一定被支付。

式 (10) 已精确指出余下两类未计权。今后的普遍证明仍须利用真实加法，控制这些余量与原缺额的全局关系，或从增强证书中提取更强的结构条件。本文没有把三角形加不交边这一类例子的成功当成一般 Wilf 的完成，也没有扩张附加 PF 树误差的支付范围。
