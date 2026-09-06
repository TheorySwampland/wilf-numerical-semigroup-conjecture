# 二层关系的整权转移与相容影子

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，从 [邻域根容量](neighbor-root-capacity.md) 的一般增强式继续研究全局关系如何分配原允许池。本文的关系恒等式由独立子任务提出，作者逐纤维重建；二层图判据、阈值比较与余隙展开再作相互独立核查。全部工作为纸笔推导，没有运行数学程序、扫描参数、联网或操作 Git。

本文得到两个接口。第一个把所有二项表达之间、以及二项表达与更长表达之间的关系，统一转成未选 PP 的完整链权；所得邻域阈值包含上一批相应条件。第二个用同一份相容的最小权二项代表限制全部 canonical 高层，给出只检查二层图的度、共同邻点及平方标记的 Wilf 充分条件。

这些条件仍非自动成立。本文没有证明增强容量普遍支付，也没有给出 Wilf 反例；后面的两生成元族只用于否定把远处关系数直接移入当前允许池的论证，不被当作新的覆盖区域。

## 记号与原接口

先设 \(c>m\)。记 \(P\) 为最小生成元集，\(M=S\setminus\{0\}\)，以 \(rM=\{s_1+\cdots+s_r:s_i\in M\}\) 表示加法集，并沿用

\[
\begin{gathered}
A=\operatorname{Ap}(S,m),\qquad
P_L^*=(P\cap[0,c))\setminus\{m\},\qquad
k=|P_L^*|,
\\
Z=(A\cap[1,c))\setminus P,\qquad h=|Z|,\qquad
\mathcal R=(A\cap[c,c+m))\setminus P,
\\
R=|P\cap[c,c+m)|,\qquad p=k+1,\qquad e=p+R,
\\
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,
\qquad \lambda(x)=\left\lceil\frac{c-x}{m}\right\rceil,
\\
N_P=\sum_{a\in P_L^*}\lambda(a),\qquad
N_D=\sum_{z\in Z}\lambda(z),\qquad
W=e(q+N_P+N_D)-c.
\end{gathered}
\tag{1}
\]

\(N_P\) 始终不含 multiplicity 链。允许池为两个端点均在 \(P_L^*\) 中的无序 PP 对（允许对角），以及 PD 对 \((b,z)\in P_L^*\times Z\)；其实际链权为两端 \(\lambda\) 之和。固定和值 \(w\)，记

\[
k_w=\left\lceil\frac{2c-w}{m}\right\rceil,
\qquad
\varepsilon_\alpha=\omega_\alpha-k_w\in\{0,1\},
\qquad
\ell_w=q+\lambda(w)-1\quad(w\in Z).
\]

每个非空允许纤维都有 \(k_w\ge1\)，左纤维满足 \(k_w\ge\ell_w\)，右纤维满足 \(k_w\in\{q-1,q\}\)。对 \(w\in Z\cup\mathcal R\)，以 \(\pi_w\) 记 PP 表示数，以 \(c_w\) 记 PD 交换图 \(\Gamma_w\) 的分量数；没有 PD 时取 \(c_w=0\)。令

\[
\kappa_w=\pi_w+c_w,
\quad
B_0=\sum_{w\in Z\cup\mathcal R}(\kappa_w-1),
\quad
B_1=\sum_{\substack{w\in Z\cup\mathcal R\\c_w>0}}(c_w-1).
\tag{2}
\]

每个 composite Apéry 元素的全部 primitive 表达只使用 \(P_L^*\)：若含 \(m\)，它不再是 Apéry；若含右 primitive 后再加一个正因子，其值至少为 \(c+m\)，超过 \(\max A=c+m-1\)。因此每个这样的值都有允许父对。

以下直接使用 [联合增强式](neighbor-root-capacity.md#可同时保留的取整与-pp-权) 及其中的精确余隙。为了标明每一项的来源，记

\[
\mathcal P_{\rm bad}
=\sum_{\substack{\alpha\text{ 是 PP}\\s(\alpha)\notin A}}\omega_\alpha,
\qquad
\mathcal R_{\rm root}
=\sum_{w\in Z\cup\mathcal R}(\kappa_w-1)k_w.
\]

设 \(\eta_w^{\rm PP},\eta_w^{\rm PD}\) 分别为 PP、PD 对的 \(\varepsilon\) 之和，\(\eta_w=\eta_w^{\rm PP}+\eta_w^{\rm PD}\)，并记 PP 总权为 \(T_w^{\rm PP}=\pi_wk_w+\eta_w^{\rm PP}\)。原取整项为

\[
\mathcal Q_L=\sum_{w\in Z}(\eta_w+k_w-\ell_w),
\qquad
\mathcal Q_R=\sum_{w\in\mathcal R}(\eta_w-1)_+.
\]

右纤维选择最大链权 \(M_w\)，则

\[
\mathcal T_{\rm tail}
=\rho+\sum_{w\in\mathcal R}(M_w-q)\ge0.
\]

令 \(\mathcal B_{\rm supp},\mathcal D_{\rm force},\mathcal Q_{\rm bad}\) 分别为原支持分数容量、实际共同邻域外的整权升级、未强制非 Apéry PD 的零一取整项。它们及 \(\mathcal G\) 均非负，并有精确式

\[
\begin{aligned}
W={}&(R-h)N_P+(R+2)N_D-h
+\mathcal B_{\rm supp}+\mathcal D_{\rm force}
+\mathcal Q_{\rm bad}+\mathcal G+\mathcal P_{\rm bad}
\\
&+\mathcal R_{\rm root}+\mathcal Q_L+\mathcal Q_R
+\mathcal T_{\rm tail}.
\end{aligned}
\tag{3}
\]

共同邻域沿用全部实际根支持和真实左 Apéry 二项和；对角仅在 \(2a\) 确在左 Apéry 时允许。若 \(h>0\)，记相应量为 \(J_{\rm neigh}\)，则

\[
\mathcal B_{\rm supp}+\mathcal D_{\rm force}
\ge(h-J_{\rm neigh})N_P,
\qquad N_P\le k(q-1).
\tag{4}
\]

后面的关系重组不会更改这个共同邻域定义。

## 二层原子与无权关系账

定义

\[
A_2=\{w\in Z\cup\mathcal R:c_w=0\},
\qquad A_+=(Z\cup\mathcal R)\setminus A_2.
\tag{5}
\]

**引理 1。** \(A_2\) 恰为所有 primitive 表达均有且只有两项的 composite Apéry 值，且内在地有

\[
A_2=A\cap(2M\setminus3M).
\tag{6}
\]

它也恰为 composite Apéry 元素在 \(S\) 加法偏序下的极小元；每个 composite Apéry 值都有一个 \(A_2\) 中的加法前驱。

**证明。** 任意 composite 表达至少有两项。如果存在至少三项的 primitive 表达，拆出一个 primitive，余部为左 Apéry composite，便得到 PD 父对。反之，PD 父对给出至少三项表达。因此 \(c_w=0\) 等价于没有三项以上表达，也等价于式 (6)。

若一个 composite Apéry 值 \(w\) 有 composite 真前驱 \(u\)，则 \(w=u+s\)、\(s\in M\)，所以 \(w\in3M\)。反过来，三项以上表达拆去一个 primitive 后仍是 composite Apéry 真前驱。有限下降给出最后的前驱存在性。证毕。

所以这里的二层不是任意选定表达的次数二，而是最大实际分解长度恰为二的内在集合。一个 PP 值若还存在更长表达，就属于 \(A_+\)，不能计入 \(A_2\)。

**命题 2。** 令 \(n_{\rm bad}^{\rm PP}\) 为非 Apéry PP 对的个数，则

\[
\boxed{
B_0+n_{\rm bad}^{\rm PP}
=\binom{k+1}{2}-|A_2|+B_1.
}
\tag{7}
\]

**证明。** 全部 PP 共 \(\binom{k+1}{2}\) 个，其 Apéry 部分的数目为 \(\sum_w\pi_w\)。逐值写成

\[
\kappa_w-1=
\begin{cases}
\pi_w-1,&w\in A_2,\\
\pi_w+(c_w-1),&w\in A_+.
\end{cases}
\]

求和并加上非 Apéry PP 数即得式 (7)。证毕。

这是一条精确迁移账：同值的二项别名、具有更长表达的二项和值、以及非 Apéry 二项和共同决定可见的二层关系数量；纯 PD 分量之间的额外根由 \(B_1\) 单独保留。

## 带链权的二层消去

定义二层基准总量

\[
Q_2=\sum_{w\in A_2\cap Z}\ell_w
+q|A_2\cap\mathcal R|,
\qquad
\nu=|\{w\in A_+\cap\mathcal R:k_w=q-1\}|.
\tag{8}
\]

令

\[
\begin{aligned}
\Xi={}&
\sum_{w\in A_+\cap Z}
\bigl((c_w-1)k_w+k_w-\ell_w+\eta_w^{\rm PD}\bigr)
\\
&+\sum_{w\in A_+\cap\mathcal R}
\bigl((c_w-1)k_w+\eta_w^{\rm PD}\bigr)
+\rho-\nu.
\end{aligned}
\tag{9}
\]

**定理 3。** 有 \(\Xi\ge0\)，并且

\[
\boxed{
\mathcal P_{\rm bad}+\mathcal R_{\rm root}
+\mathcal Q_L+\mathcal Q_R+\mathcal T_{\rm tail}
=(k+1)N_P-Q_2+\Xi.
}
\tag{10}
\]

**证明。** 全部无序 PP 的实际总链权为 \((k+1)N_P\)：每个根在 \(k-1\) 个非对角对中各出现一次，在自己的平方对中出现两次。

固定左纤维，原根项加左取整项为

\[
(\pi_w+c_w-1)k_w+\eta_w+k_w-\ell_w
=T_w^{\rm PP}+c_wk_w+\eta_w^{\rm PD}-\ell_w.
\]

若 \(c_w=0\)，恰为 PP 总权减去 \(\ell_w\)；若 \(c_w>0\)，减去 PP 总权后恰留下式 (9) 的左项。

固定右纤维，以 \(M_w=k_w+\mathbf1_{\{\eta_w>0\}}\) 写根项、右取整和该值的尾项，得到

\[
\begin{aligned}
&(\pi_w+c_w-1)k_w+(\eta_w-1)_++(M_w-q)
\\
&\qquad=T_w^{\rm PP}+c_wk_w+\eta_w^{\rm PD}-q.
\end{aligned}
\]

若 \(c_w=0\)，减去 \(q\)。若 \(c_w>0\)，余量为

\[
(c_w-1)k_w+\eta_w^{\rm PD}-\mathbf1_{\{k_w=q-1\}}.
\]

把所有 PP 权（包括非 Apéry 部分）合并，再加尾项剩余的 \(\rho\)，便得式 (10)。

最后，\(k_w=q-1\) 本身就推出

\[
w\ge2c-(q-1)m=c+m-\rho.
\]

因此 \(\nu\) 个不同和值落在恰含 \(\rho\) 个整数的 \([c+m-\rho,c+m)\)，故 \(\nu\le\rho\)。注意这里可以包含右纤维中 \(\eta_w>0\) 的情况；不能把 \(\nu\) 错写成仅统计最大对权为 \(q-1\) 的原异常数。式 (9) 的每一项均非负。证毕。

结合式 (3)、(4)，得到一般下界

\[
\boxed{
W\ge(e-J_{\rm neigh})N_P+(R+2)N_D-h-Q_2
+\Xi+\mathcal Q_{\rm bad}.
}
\tag{11}
\]

其中用了 \(R+k+1=e\)。例如，当 \(h>0\) 且

\[
e\ge J_{\rm neigh}+\frac{Q_2}{N_P},
\tag{12}
\]

便有 \(W\ge(R+1)h\)。直接检查式 (11) 的较完整右端还可以更宽。式 (12) 本身与上一批阈值不宣称全称强弱次序；下一节保留二层代表的实际权后，会得到包含旧条件的明确比较。

## 未选 PP 的整份权

对每个 \(w\in A_2\) 选一份 PP 代表 \(\sigma_w\)，并令

\[
Q_\sigma=\sum_{w\in A_2}\omega_{\sigma_w},
\qquad
U_\sigma=(k+1)N_P-Q_\sigma,
\qquad
R_{\rm hi}=\sum_{w\in A_+}(c_w-1)k_w.
\tag{13}
\]

因此 \(U_\sigma\) 就是删去这些代表后全部未选 PP 的完整实际链权，包含非 Apéry PP。每个值取最小链权代表可使 \(U_\sigma\) 最大。此处仅作分账时，任何逐值选择都有效；下一节涉及高层形状时会要求统一相容的选择。

记

\[
\beta_\sigma=|\{w\in A_2\cap\mathcal R:
\omega_{\sigma_w}=q-1\}|,
\qquad
v_\sigma=|\{w\in A_2\cap\mathcal R:
\omega_{\sigma_w}=q+1\}|.
\]

定义

\[
\begin{aligned}
\Psi_\sigma={}&
\sum_{w\in A_2\cap Z}(\omega_{\sigma_w}-\ell_w)
+\sum_{w\in A_+\cap Z}(k_w-\ell_w+\eta_w^{\rm PD})
\\
&+\sum_{w\in A_+\cap\mathcal R}\eta_w^{\rm PD}
+v_\sigma+\rho-\nu-\beta_\sigma.
\end{aligned}
\tag{14}
\]

**定理 4。** 对任何上述代表选择，有 \(\Psi_\sigma\ge0\)，并且

\[
\boxed{
\mathcal P_{\rm bad}+\mathcal R_{\rm root}
+\mathcal Q_L+\mathcal Q_R+\mathcal T_{\rm tail}
=U_\sigma+R_{\rm hi}+\Psi_\sigma.
}
\tag{15}
\]

**证明。** 在式 (10) 中加减 \(Q_\sigma\)，按左、右二层代表拆开 \(Q_\sigma-Q_2\)，即得式 (14)、(15)。左代表权至少为 \(\ell_w\)；右代表权只可能为 \(q-1,q,q+1\)，其相对 \(q\) 的和为 \(v_\sigma-\beta_\sigma\)。

若右代表权为 \(q-1\)，必有 \(k_w=q-1\)，故其值落在同一个末端 \(\rho\) 窗口。这些纯 PP 值与 \(\nu\) 所数的 PD 非空值互不相交，因此

\[
\nu+\beta_\sigma\le\rho.
\]

式 (14) 所有项均非负；同一个尾窗位置没有支付两次。证毕。

这说明 PP 的完整权并非只能在非 Apéry 值处使用：有高阶表达的 PP 可以全部保留，纯二层值只需删去一个代表，同值的其他 PP 也全部保留。PD 分量之间尚存的根另外放在 \(R_{\rm hi}\) 中。

**推论 5。** 若 \(h>0\)，则

\[
\boxed{
R+\frac{B_1}{k}+\frac{U_\sigma}{N_P}
\ge J_{\rm neigh}
\quad\Longrightarrow\quad W\ge(R+1)h\ge0.
}
\tag{16}
\]

该条件包含 [上一批邻域／PP 条件](neighbor-root-capacity.md#邻域与根的充分阈值)。

**证明。** \(h>0\) 使 \(k,N_P>0\)。由 \(k_w\ge q-1\ge N_P/k\)，

\[
R_{\rm hi}\ge\frac{N_P}{k}B_1.
\]

将式 (15) 和式 (4) 代入式 (3)，再用 \(N_D\ge h\)，即得式 (16)。

为了比较旧条件，未选的 Apéry PP 数精确为

\[
\sum_w\pi_w-|A_2|=B_0-B_1.
\]

每份这样的 PP 权至少为 \(q-1\ge N_P/k\)，而全部非 Apéry PP 的整份权也都在 \(U_\sigma\) 中。因此

\[
\boxed{
U_\sigma\ge\mathcal P_{\rm bad}
+\frac{N_P}{k}(B_0-B_1),
}
\tag{17}
\]

从而式 (16) 的左侧至少为旧条件的 \(R+B_0/k+\mathcal P_{\rm bad}/N_P\)。此比较使用同一个实际共同邻域与 \(J_{\rm neigh}\)，没有改换支持。证毕。

还可以直接保留 \(R_{\rm hi}\) 的实际权及式 (14) 的余量，得到比式 (16) 更精确的数值检验。这里证明的是充分条件的包含关系，没有声称增强式自身因此普遍非负。若 \(h=0\)，沿用空 \(Z\) 预算 \(W\ge RN_P\ge0\)，不定义本节含 \(k,N_P\) 分母的量。此前排除的 \(c\le m\) 只留下普通半群和 \(\mathbb N\)，均直接有 \(W=0\)。

## 同一份二层代表与全部高层

下面把最小权二层代表与原完整 canonical 截面连接起来。列出全部非 multiplicity primitive

\[
a_1,\ldots,a_d,\qquad d=e-1,
\]

包括右 primitive，且令 \(\lambda_i=\lambda(a_i)\)；右 primitive 的 \(\lambda_i=0\)，但其坐标和单位点不能删除。对每个 \(w\in A\)，在全部表达 \(\alpha\in\mathbb N^d\)、\(\sum_i a_i\alpha_i=w\) 中依次选择

\[
\text{最大 }|\alpha|,\qquad
\text{最小 }\sum_i\lambda_i\alpha_i,\qquad
\text{固定同一 lex 次序下的最小表达}.
\tag{18}
\]

每个值的表达有限，最后一步使选择唯一。记所有所选向量组成的集合为 \(B\)。

**引理 6。** \(B\) 是含全部单位点、按实际 Apéry 值单射的下闭集。其二次点恰对应 \(A_2\)，并为每个 \(A_2\) 值选择最小实际 PP 链权的代表。

**证明。** 三级比较对添加同一向量都保持不变。若所选 \(\alpha\) 的因子 \(\beta\le\alpha\) 不是其自身值的所选表达，以更好的 \(\beta'\) 替换它会使 \(\alpha-\beta+\beta'\) 在第一项出现差别的比较中改善，矛盾。因子闭性保证 \(\beta\) 的值仍是 Apéry，所以 \(B\) 下闭。各 primitive 的表达唯一，故全部单位点保留。

第一层规则使所选次数等于最大实际分解长度，故二次点恰为式 (6)。在这些值处，第二层规则正是选择最小 PP 链权。证毕。

所以任意更高 \(\alpha\in B\) 的每一个二次因子，都必须是这一份二层代表中的点。PP 别名与可变长的二项关系会删除相应的二次向量，并同时禁止所有以它为因子的高层向量。这比只检查实际二项和值是否属于 Apéry 更精确。

这里不能任意逐值选边，再默认所得二层选择可同时延伸成一个下闭 canonical 截面。式 (18) 给出一份足够的统一相容规则；本节不声称任意局部最优图都能实现。

## 二层关系的图判据

在上述同一个完整 \(B\) 上，仅取实际值小于 \(c\) 的二次点。以全部 \(d\) 个坐标为顶点构造非环图 \(G_\sigma\)：当 \(e_i+e_j\in B\)、\(i\ne j\)，且其值小于 \(c\) 时连边。另记

\[
\ell_i=\mathbf1_{\{2e_i\in B,\ 2a_i<c\}},
\qquad
N(i)=N_{G_\sigma}(i),
\qquad
\operatorname{codeg}(i,j)=|N(i)\cap N(j)|.
\tag{19}
\]

图边与平方标记均由同一份二层代表产生；平方不计入 \(\deg(i)\)。右 primitive 仍是保留的孤立坐标。

**定理 7。** 若每个所选左平方与每条所选左非环边分别满足

\[
\boxed{
2\deg(i)+2\le d
\quad(\ell_i=1),
}
\tag{20}
\]

\[
\boxed{
2\operatorname{codeg}(i,j)+3(\ell_i+\ell_j)\le d+2
\quad(ij\in E(G_\sigma)),
}
\tag{21}
\]

则 \(S\) 满足 Wilf。更精确地，由 [二次后继定理](successor-budget.md#只检查二次点的定理)，同一个原完整 \(B\) 满足

\[
W\ge C(B)-J'(B)\ge U_1+M_1+2M_2\ge0,
\tag{22}
\]

其中 \(U_1\) 为原单位层容量，\(M_1\) 计指数型 \((D-1,1)\) 的混合高点，\(M_2\) 计其他混合高点。

**证明。** 对二次 \(y\in B\)，记实际立即后继方向数及缺失方向容量为

\[
a(y)=|\{j:y+e_j\in B\}|,
\qquad
b(y)=\sum_{j:y+e_j\notin B}(y_j+1).
\]

若一个二次点是三次 Apéry 点的因子，其余部为一个非 \(m\) primitive，因此该二次实际值至多为

\[
\max A-(m+1)=c-2<c.
\]

所以任何三次点的全部二次因子都在上述所选左影子中。右二次点则不可能有后继，自动满足 \(b\ge a=0\)。

对左平方 \(y=2e_i\)，可能后继方向只在 \(\{i\}\cup N(i)\)。若这些方向全部存在，其后继数和缺失容量分别为

\[
a_*=1+\deg(i),\qquad b_*=d-a_*.
\]

式 (20) 正是 \(b_*\ge a_*\)。

对左非环点 \(y=e_i+e_j\)，不同于 \(i,j\) 的后继方向必须位于 \(N(i)\cap N(j)\)；方向 \(i\) 还要求 \(\ell_i=1\)，方向 \(j\) 还要求 \(\ell_j=1\)。这三个集合互不相交，故全部潜在方向的数目和对应缺失容量为

\[
a_*=\operatorname{codeg}(i,j)+\ell_i+\ell_j,
\qquad
b_*=d-a_*+2-\ell_i-\ell_j.
\]

式 (21) 恰为 \(b_*\ge a_*\)。

实际后继只是上述潜在集合的子集。少一个潜在方向会使 \(a\) 减一、\(b\) 增加该方向的 \(y_j+1\ge1\)，所以 \(b-a\) 只会增加。每个二次点均有 \(b\ge a\)，可以调用原二次后继定理得到式 (22)。整个过程保留全部 \(d\) 个坐标，并且只在原完整 \(B\) 上使用真实模预算。证毕。

**推论 8。** 若 \(\Delta_\sigma\) 为 \(G_\sigma\) 的最大度，无边时取零，则

\[
\boxed{e\ge2\Delta_\sigma+3\quad\Longrightarrow\quad W\ge0.}
\tag{23}
\]

例如，对边 \(ij\)，\(\operatorname{codeg}(i,j)\le\Delta_\sigma-1\)，且 \(\ell_i+\ell_j\le2\)，所以式 (23) 保证式 (21)；平方条件同样直接满足。也可在任一有后继的二次点支持中选取一个方向，直接得到 \(a(y)\le\Delta_\sigma+1\)。

由于 \(G_\sigma\) 是全部实际 primitive 左和图的子图，式 (23) 包含上一批对应的实际最大度条件。式 (20)、(21) 又允许不用全图最大度，逐个平方和共同邻点检查。本文不将这个包含关系误写成已经找到旧全部充分条件之外的真实实例。

## 精确余隙的缺边展开

上面的重组并没有消除式 (3) 中的 \(\mathcal G\)。其 Apéry 部分可以进一步直接解释为交换分量内的缺边量。

**命题 9。** 对 Apéry 纤维 \(w\) 的每个 PD 顶点 \(b\)，有

\[
\operatorname{Supp}(w-b)\cup\{b\}=N_{\Gamma_w}[b],
\qquad
1-\theta_{b,w-b}=\frac1{\deg_{\Gamma_w}(b)+1}.
\tag{24}
\]

所以对于 \(\Gamma_w\) 的每个分量 \(D\)，令 \(n_D=|D|\)，则其秩余隙恰为

\[
\begin{aligned}
\delta_D
&=\sum_{b\in D}\frac1{\deg(b)+1}-1
\\
&=\frac1{n_D}
\sum_{\substack{\{a,b\}\in\binom{D}{2}\\ab\notin E(\Gamma_w)}}
\left(\frac1{\deg(a)+1}+\frac1{\deg(b)+1}\right).
\end{aligned}
\tag{25}
\]

因此

\[
\mathcal G_A=\sum_{w\in Z\cup\mathcal R}k_w
\sum_{D\in\pi_0(\Gamma_w)}\delta_D.
\tag{26}
\]

它为零当且仅当每个交换分量都是团，包括单点团。

**证明。** 对 \(a\ne b\)，\(a\in\operatorname{Supp}(w-b)\) 等价于 \(w-a-b\in M\)。因 \(w\) 是 Apéry，另一个余部 \(w-a=b+(w-a-b)\) 自动为左 Apéry composite，所以这恰是交换边条件，证明式 (24)。

在一个分量中，\(\deg(b)+1\le n_D\)。于是

\[
\frac1{\deg(b)+1}-\frac1{n_D}
=\frac{n_D-1-\deg(b)}{n_D(\deg(b)+1)}.
\]

对顶点求和，每个缺边恰被两端各计一次，便得到式 (25)。无缺边等价于分量为团；任一缺边都会给严格正贡献。原秩为 \(|D|-1\)，原支持系数之和为 \(|D|-\sum_b1/(\deg(b)+1)\)，其差也正是 \(\delta_D\)，证明式 (26)。证毕。

式 (25) 只能计同一个连通分量内部的缺边；不同分量之间的非邻接已经属于根容量，不能再加入这份余隙。三点路径的余隙为 \(1/3\)，而三点团为零。非 Apéry 纤维没有未经证明地套用这个度公式；原 \(\mathcal G\) 的另一部分仍是共同邻域未强制到的非 Apéry PD 基权。

## 远处关系不能替代尾项

下面给出一个全参数的迁移障碍。取 \(m\ge4\)，令

\[
a=2m-1,\qquad S=\langle m,a\rangle.
\]

模 \(m\) 的最小代表为 \(ja\)、\(0\le j\le m-1\)，因为任一同余表达的 \(a\) 系数与 \(j\) 相差 \(m\) 的整数倍。因此

\[
\begin{gathered}
A=\{0,a,2a,\ldots,(m-1)a\},
\qquad c=(m-1)a-m+1=2(m-1)^2,
\\
q=2m-3,\qquad \rho=m-2,
\qquad Z=\{2a,\ldots,(m-2)a\},\qquad h=m-3.
\end{gathered}
\tag{27}
\]

全部 Apéry 表达唯一。所有允许 PP、PD 和仍是 Apéry，所以 \(B_0=\mathcal P_{\rm bad}=0\)，整个非 Apéry 允许池为空。只有一个右 composite 值 \((m-1)a\)，它的唯一允许对权为 \(q-1\)，所以

\[
\mathcal T_{\rm tail}=\rho-1=m-3=h.
\tag{28}
\]

另一方面，两生成元表达关系必来自 \(a\) 系数相差 \(m\)，最小关系的实际值为 \(ma\)，严格大于 \(c+m\)。它不能提供当前 Apéry 纤维的分量根，也没有落入非 Apéry PP／PD 池。

本族 \(W=0\)，且 \(\mathcal G=0\)。例如直接求和给 \(N_P=2m-5\)、\(N_D=(m-3)^2\)，每个左值的取整剩余为一，故 \(\mathcal Q_L=h\)，原基项为 \(-2h\)。正好由 \(\mathcal Q_L+\mathcal T_{\rm tail}=2h\) 支付。于是若删去尾项，再企图仅用全局最小关系数量、可见分量根或非 Apéry 允许池补回缺额，会留下随 \(m\) 无界的负数。

这没有反驳式 (10)、(15) 或增强证书；它说明一般关系计数必须说明关系如何进入当前带权窗口，不能把窗口之外的生成关系自动当作可用容量。

## 剩余范围

式 (7)、(10)、(15) 是全部允许二项关系的全局恒等式。式 (16) 的邻域阈值包含旧条件，式 (20)、(21) 则把同一二层代表与任意高层的限制转成实际 Wilf 充分条件。两个接口都保留原坐标、真实值及右尾，没有仅凭抽象局部选择声称 canonical 实现。

仍缺少的是：在上述充分条件不成立时，内在二层原子及其最小代表权如何共同约束高层链权、实际共同邻域与未强制非 Apéry PD；或者这些量如何与式 (25) 的同分量缺边余隙一起控制一般缺额。本文没有证明 \(Q_2\)、\(Q_\sigma\) 或所选图的度自动满足新条件，也没有证明原增强下界普遍非负。普通 Wilf 的这些预算仍不等于附加 PF 树误差的支付，不作文献新颖性判断。

正文全部 28 个编号式已通过负责人全文重建、参与构造后的全文交审及另一审查者的独立全文审核。审查范围与最终版本绑定见 [独立审稿](review-relation-capacity.md)；参与构造后的交审没有被标作整篇独立发现。
