# 内禀关系下降与边界反射支付

记录日期：2026-09-06。本批先完整重读 [探索入口](../ENTRY.md)，再从 [实际轴链](intrinsic-axis-chain.md) 和 [首次关系振幅](first-relation-amplitude.md) 继续研究继承关系边界。本文按 style-markdown 整理纸面推导。作者与唯一理论子任务分别核验了主要证明；参与构造后的交叉核验与成稿后的独立全文审查须分别记录。

本文给出四类不同作用范围的结果。四生成元可能反例的三个混合 PP 和平方自由三项必须是唯一表达 Apéry 值；这借助已证二支撑定理，是旧覆盖的内禀必要条件。具有适当公因子的四生成元半群有精确的全 Apéry 分层，或直接由三生成元端点支付，或降到更小 multiplicity。对全部四生成元半群，最小支撑为三的多表达值另提供一份 \(\mu\) 需求修正。最后，表达坐标的第二大值精确记录唯一表达前缀，并在四生成元且 \(\mu\ge3\)，或任意维数但全部多表达值均为首次值时，支付有符号反射差。

最后一项支付的是 \(X_{\rm int}-X_U\) 的可能负值；跨界链顶容量的扣回仍然保留。它没有证明完整实际容量判据普遍成立，也没有解决一般 Wilf 猜想。作者与唯一理论子任务在本文路线中均未运行数学程序、扫描参数、联网或操作 Git；本路线只新增本文。

## 实际表达与轴量

先允许任意嵌入维数。设最小生成元为

\[
P=\{m,p_1,\ldots,p_d\},\qquad d=e-1,
\qquad A=\operatorname{Ap}(S,m),
\qquad \mathcal M=\max A=c+m-1.
\tag{1}
\]

全部非 \(m\) primitive 都保留，包括右侧 primitive。对 \(v\in A\) 定义

\[
\lambda(v)=\left\lfloor\frac{\mathcal M-v}{m}\right\rfloor,
\qquad \tau(v)=[\mathcal M-v]_m,
\qquad
\mathcal E(v)=\left\{\alpha\in\mathbb N_0^d:
v=\sum_i\alpha_i p_i\right\}.
\tag{2}
\]

\([\,\cdot\,]_m\) 表示最小非负剩余。若 \(u,v-u\in S\)、\(v\in A\)，则两者均在 \(A\)；否则其中一个减去 \(m\) 后仍在 \(S\)，会推出 \(v-m\in S\)。因此 Apéry 值的全部生成元表达都不含 \(m\)，式 (2) 的表达集非空且有限。

令 \(n=|S\cap[0,c)|\)、\(W=en-c\)。原 Apéry 列给出

\[
n=\sum_{v\in A}\lambda(v),
\qquad c-n=\sum_{v\in A}\left\lfloor\frac vm\right\rfloor,
\qquad W=dn-(c-n).
\tag{3}
\]

定义全部表达的坐标最大值、关系振幅和逐值需求

\[
\begin{aligned}
\nu_i(v)
&=\max_{\alpha\in\mathcal E(v)}\alpha_i
=\max\{j\in\mathbb N_0:v-jp_i\in S\},\\
E(v)&=\sum_i\nu_i(v)p_i-v,\\
z_{\rm int}(v)
&=\left\lfloor\frac vm\right\rfloor
-\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,
\qquad Z_{\rm int}=\sum_{v\in A}z_{\rm int}(v).
\end{aligned}
\tag{4}
\]

\(\nu(v)\) 不要求由同一份表达实现，但逐坐标支配每份表达，故 \(E(v)\ge0\)。记 \(t(v)=|\{i:\nu_i(v)>0\}|\) 及

\[
\zeta_\nu(v)
=\left\lfloor\frac{\sum_i[\nu_i(v)p_i]_m}{m}\right\rfloor,
\qquad
z_{\rm int}(v)
=\zeta_\nu(v)-\left\lfloor\frac{E(v)+[v]_m}{m}\right\rfloor,
\qquad 0\le\zeta_\nu(v)\le(t(v)-1)_+.
\tag{5}
\]

其中 \(x_+=\max(x,0)\)。第二式由 \(\sum_i\nu_i(v)p_i=v+E(v)\) 分离整数商与余数得到。这里是实际余数 \([v]_m\)，不是反射余数 \(\tau(v)\)。原点的 \(E,\zeta_\nu,z_{\rm int}\) 均为零。

每个方向 \(i\) 将 \(A\) 分成极大实际链 \(\mathcal C=\{x,x+p_i,\ldots,x+(L-1)p_i\}\)。其起点满足 \(x-p_i\notin S\)，顶部为 \(t=x+(L-1)p_i\)，\(L\ge1\) 是点数。链上的 \(\nu_i(x+jp_i)=j\)。以 \(T_i(v)\) 表示全链顶部，定义

\[
\begin{aligned}
K_{\rm int}&=\sum_i\sum_{\mathcal C}L\lambda(t),\\
X_{\rm int}&=\sum_i\sum_{v\in A}
\mathbf1_{\{\tau(T_i(v))+[\nu_i(v)p_i]_m\ge m\}},\\
h_A(v)&=\max\left\{\sum_i\gamma_i:
\gamma\in\mathbb N_0^d,
\ v+\sum_i\gamma_i p_i\in A\right\},\\
C_{\rm int}&=\sum_i\sum_{\mathcal C}Lh_A(t).
\end{aligned}
\tag{6}
\]

在每条链中反射 \(x+jp_i\mapsto t-jp_i\)，得到

\[
\lambda(t-jp_i)
=\lambda(t)+\left\lfloor\frac{jp_i}{m}\right\rfloor
+\mathbf1_{\{\tau(t)+[jp_i]_m\ge m\}}.
\]

对全部链与方向求和，再用式 (3)、(4)，即

\[
W=K_{\rm int}-Z_{\rm int}+X_{\rm int},
\qquad 0\le C_{\rm int}\le K_{\rm int}.
\tag{7}
\]

后一不等式来自 \(\mathcal M-v\ge h_A(v)(m+1)\)，因而 \(\lambda(v)\ge h_A(v)\)。

记实际偏序 \(u\le_S v\iff v-u\in S\)，并令

\[
U=\{v\in A:|\mathcal E(v)|=1\},
\qquad D=A\setminus U,
\qquad D_{\rm mult}=|D|,
\qquad
s_{\min}(v)=\min_{\alpha\in\mathcal E(v)}
|\operatorname{supp}\alpha|,
\qquad J_{\min}=\sum_{v\in A}(s_{\min}(v)-1)_+.
\tag{8}
\]

原点与全部非 \(m\) primitive 在 \(U\)。给一份多表达加上同一个实际差的表达，会保持多表达，所以 \(U\) 下闭、\(D\) 上闭。每条实际轴链中的 \(U\) 为前缀，\(D\) 为后缀；允许任一部分为空。

## 四生成元反例的内禀必要条件

本节假设 \(e=4\)、\(d=3\)，使用已经证明的 [二支撑定理](two-support-budget.md)：若存在一份完整下闭 canonical Apéry 截面，其全部点至多使用两个坐标，则 \(W\ge0\)。本节不重跑该定理的有限核心，也不把以下约化另报为新 Wilf 覆盖。

**命题 1。** 若 \(W<0\)，则

\[
p_1+p_2,\quad p_1+p_3,\quad p_2+p_3,
\quad p_1+p_2+p_3
\quad\text{全部属于 }U.
\tag{9}
\]

**证明。** 先看不同方向的混合 PP 值 \(p_j+p_k\)。若它不在 \(A\)，任何 Apéry 表达都不能同时含 \(p_j,p_k\)，否则因子闭性会把该 PP 放入 \(A\)。此时任一完整 canonical 截面都至多二支撑。

若 \(p_j+p_k\in A\) 却有第二表达，该表达不能再含 \(p_j\) 或 \(p_k\)：取消其中一项，就会把另一 primitive 非平凡分解。因而第二表达只能使用第三方向，给出

\[
p_j+p_k=b p_i,\qquad i\notin\{j,k\},\qquad b\ge2.
\tag{10}
\]

取一个把 \(j\) 坐标置于 \(i\) 坐标之前的字典序，并在每个实际值的有限表达集中选字典序最小者。该选择下闭：若某个因子存在更小表达，用它替换原表达中的该因子，也会得到全值的更小表达。式 (10) 的混合对在此序中较大，所以选定表达不含该对，全部点至多二支撑。两种情形都被旧定理支付。因此负例的三个混合 PP 必为唯一表达 Apéry 值。

再令 \(v=p_1+p_2+p_3\)。若 \(v\notin A\)，同样没有任何三支撑 Apéry 表达。若 \(v\in A\) 多表达，第二表达的支撑不可能为三：三个系数都至少一，实际值相等迫使它就是原表达。支撑也不可能为二：取消这两个方向各一项，会把缺失方向的 primitive 写成其余根的非负组合。故第二表达只能是 \(k p_i\)，取消原式中的一个 \(p_i\) 又得到式 (10)，已被排除。于是 \(v\in U\)。证毕。

由 \(p_i\ge m+1\) 及三项和不超过 \(\mathcal M\)，还得到

\[
p_j+p_k\le\mathcal M-(m+1)=c-2.
\tag{11}
\]

因此三个混合 PP 都是唯一表达的左 Apéry 值。式 (9)、(11) 是借助“存在一份截面”的既有定理得到的实际必要条件，不要求预先固定某个字典序，也不宣称全部满足这些条件的半群已被支付。

## 公因子的全 Apéry 分层下降

继续设 \(e(S)=4\)。选一个非 \(m\) primitive 记为 \(a\)，若另外两个与 \(m\) 有公因子

\[
g=\gcd(m,p_1,p_2)>1,
\qquad
m=gM,\quad p_1=gB,\quad p_2=gC,
\qquad S=\langle gM,gB,gC,a\rangle,
\tag{12}
\]

则 \(\gcd(g,a)=1\)、\(\gcd(M,B,C)=1\)，且 \(a>gM\)、\(B,C>M\)。定义

\[
T_0=\langle M,B,C\rangle,
\qquad T'=\langle M,B,C,a\rangle.
\tag{13}
\]

这里不要求 \(a\) 预先属于 \(T_0\)。两个半群均余有限，\(m(T')=M\)。\(M,B,C\) 在 \(T'\) 中仍是 primitive：若 \(B\) 或 \(C\) 在 \(T'\) 中分解，将等式乘以 \(g\)，其中的 \(ga\) 可写成 \(g\) 份原根 \(a\)，便使原 \(gB\) 或 \(gC\) 分解，矛盾；\(M\) 的最小性也保留。因此 \(T_0\) 恰为三生成元，\(T'\) 的嵌入维数恰为三或四，不会退化为 \(\mathbb N_0\)。

**命题 2。** 存在不交分层

\[
S=\bigsqcup_{j=0}^{g-1}(ja+gT'),
\qquad
\operatorname{Ap}(S,gM)
=\bigsqcup_{j=0}^{g-1}
\bigl(ja+g\operatorname{Ap}(T',M)\bigr).
\tag{14}
\]

**证明。** 把原 \(a\) 的次数写为 \(j+g\ell\)、\(0\le j<g\)，其余部分除以 \(g\) 后恰为 \(T'\) 元素。反过来，\(gT'\subseteq S\)，所以两边相等。不同 \(j\) 的值模 \(g\) 不同，因为 \(a\) 可逆，故并集不交。在同一层中减去 \(gM\)，恰对应 \(T'\) 中减去 \(M\)，于是第二式成立。证毕。

令 \(c'=c(T')\)、\(n'=n(T')\)。由完整 Apéry 分层取最大值，得到

\[
c(S)=gc'+(g-1)(a-1).
\tag{15}
\]

为计算 \(n\)，完整 Apéry 集的剩余系求和给出

\[
c-n=\frac1m\sum_{v\in A}v-\frac{m-1}{2}.
\]

式 (14) 中每个基值出现 \(g\) 次，每层有 \(M\) 个值，故

\[
\sum_{v\in\operatorname{Ap}(S,gM)}v
=g^2\sum_{x\in\operatorname{Ap}(T',M)}x
+Ma\frac{g(g-1)}2.
\]

代入原模数 \(gM\)，得到

\[
c(S)-n(S)=g(c'-n')+\frac{(g-1)(a-1)}2,
\qquad
n(S)=gn'+\frac{(g-1)(a-1)}2.
\tag{16}
\]

其中 \((g-1)(a-1)\) 必为偶数：\(g\) 奇时前因子为偶数，\(g\) 偶时由互素性知 \(a\) 奇。

为避免把三生成元基底的真实 Wilf 量误用成四生成元量，另记 \(W_4(T')=4n'-c'\)。式 (15)、(16) 给出精确全局预算

\[
\boxed{W(S)=gW_4(T')+(g-1)(a-1).}
\tag{17}
\]

若 \(a\in T_0\)，则 \(T'=T_0\) 恰为三生成元，其任一 canonical 截面至多使用两个非 \(M\) 方向，故由旧二支撑定理有 \(W(T_0)=3n'-c'\ge0\)。于是

\[
W(S)=gW(T_0)+gn'+(g-1)(a-1)
\ge gn'+(g-1)(a-1)>0.
\tag{18}
\]

若 \(a\notin T_0\)，则 \(T'\) 仍为四生成元，\(M=m/g<m\)。任何 \(W(S)<0\) 都迫使 \(W(T')<0\)。因此，在全部四生成元负例中按 multiplicity 取极小者，它必须满足

\[
\boxed{\gcd(m,p_i,p_j)=1\qquad(1\le i<j\le3).}
\tag{19}
\]

这是最小 multiplicity 负例的必要条件，不能省略最小性而施用于每一个假设负例。

### 下降保留全部表达

在 \(a\notin T_0\) 的四生成元分支，取 \(x\in\operatorname{Ap}(T',M)\)、\(0\le j<g\)，令 \(v=ja+gx\)。基底表达与原表达有双射

\[
(\beta,\gamma,\ell)\in\mathcal E_{T'}(x)
\quad\longleftrightarrow\quad
(\beta,\gamma,j+g\ell)\in\mathcal E_S(v),
\tag{20}
\]

两侧的方向分别是 \((B,C,a)\) 与 \((gB,gC,a)\)。正向由展开直接得到；反向由模 \(g\) 强制原 \(a\) 次数等于 \(j+g\ell\)，再除以 \(g\) 即得。全部表达都不含各自 multiplicity，因此没有遗漏其他项。

所以唯一／多表达分类逐层原样复制，且

\[
\nu^S(v)
=\bigl(\nu_B^{T'}(x),\nu_C^{T'}(x),j+g\nu_a^{T'}(x)\bigr),
\qquad E_S(v)=gE_{T'}(x).
\tag{21}
\]

该下降保留全部关系重叠和振幅，没有只选择一份代表后丢掉继承关系。

例如，若有首次 pure-vs-twoaxis 关系

\[
r a=u(gB)+v(gC),\qquad u,v>0,
\]

则模 \(g\) 强制 \(g\mid r\)。当 \(r=g\) 时，\(a=uB+vC\in T_0\)，由式 (18) 完整支付。一般 \(r/g>1\) 不保证 \(a\in T_0\)，只能使用式 (17) 的下降，不能把这一分支也说成已支付。

## 三支撑多表达的额外需求修正

本节假设 \(e=4\)，但不附加式 (9) 的必要条件。令

\[
\mu=\min_{1\le i\le3}\left\lfloor\frac{p_i}{m}\right\rfloor\ge1,
\qquad
D_j=|\{v\in D:s_{\min}(v)=j\}|\quad(j=1,2,3).
\tag{22}
\]

非 \(m\) primitive 不可能是 \(m\) 的倍数，所以每个 \(p_i\ge\mu m+1\)。三个 \(D_j\) 按实际值互不重叠，且和为 \(D_{\rm mult}\)。

先重述旧逐值修正的短证明。取最小支撑表达 \(\alpha\) 和另一份表达 \(\beta\)。取消共同坐标后，两边都是非空组合，且次数都至少二；若一边只有一个 primitive，它会被另一边非平凡分解。于是

\[
\sum_i\left(
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor
-\left\lfloor\frac{\alpha_i p_i}{m}\right\rfloor
\right)
\ge\mu\sum_i(\nu_i(v)-\alpha_i)\ge2\mu,
\]

故

\[
z_{\rm int}(v)\le s_{\min}(v)-1-2\mu,
\qquad v\in D.
\tag{23}
\]

**命题 3。** 若 \(v\in D\) 且 \(s_{\min}(v)=3\)，则

\[
E(v)\ge3\min_i p_i\ge3\mu m+3,
\qquad z_{\rm int}(v)\le2-3\mu.
\tag{24}
\]

**证明。** 任取两份不同表达 \(\alpha,\beta\)，逐坐标取正部，令 \(\Delta_+=(\beta-\alpha)_+\)、\(\Delta_-=(\alpha-\beta)_+\)。它们具有不交支撑和相同正权重 \(w\)，两边次数均至少二。

若两边次数都为二，在三个坐标中只有两种可能：两份纯平方，或一份纯平方与另两根的平方自由乘积。第一种使两个 primitive 相等，不可能。第二种给出 \(2p_i=p_j+p_k\)。但这时 \(v\) 的任意三支撑表达都可以反复把 \(p_j+p_k\) 替换成 \(2p_i\)，恰做 \(\min(\alpha_j,\alpha_k)\) 次便使一个坐标为零，得到至多二支撑表达，与 \(s_{\min}(v)=3\) 矛盾。

所以至少一边次数为三或更大，\(w\ge3\min_i p_i\)。又因 \(\nu(v)\ge\max(\alpha,\beta)=\alpha+\Delta_+\)，有 \(E(v)\ge w\)。式 (5) 中 \(\zeta_\nu\le2\)、\([v]_m\ge0\)，遂得第二个不等式。证毕。

对 \(D_1,D_2\) 使用式 (23)，对 \(D_3\) 使用式 (24)，逐值上界分别为

\[
-2\mu,\qquad 1-2\mu,\qquad 2-3\mu.
\tag{25}
\]

唯一表达值仍有 \(z_{\rm int}(v)\le(s_{\min}(v)-1)_+\)。求和后得到对全部四生成元半群成立的加强

\[
\boxed{Z_{\rm int}\le J_{\min}-2\mu D_{\rm mult}-\mu D_3,}
\tag{26}
\]

因而

\[
\boxed{
\begin{aligned}
W&\ge K_{\rm int}+X_{\rm int}-J_{\min}
+2\mu D_{\rm mult}+\mu D_3\\
&\ge C_{\rm int}-J_{\min}+2\mu D_{\rm mult}+\mu D_3.
\end{aligned}}
\tag{27}
\]

例如 \(\mu=1\) 时，旧 \(2D_{\rm mult}\) 修正另增加 \(D_3\)。这里没有按表达对数发放余量；每个实际多表达值只按其最小支撑归类一次。证明不依赖混合 PP 唯一性，也不依赖本节以外的二支撑 Wilf 定理。式 (27) 提供加强的充分条件，尚未证明其右边普遍非负，也未证明它严格扩大全部旧覆盖。

## 第二大坐标与唯一表达前缀

本节恢复任意 \(d\)。固定 \(v\in D\)，按不同表达计数定义各坐标的第二大值 \(\delta_i(v)\)。若两份表达的该坐标都等于最大值，则第二大值也等于最大值；这里不能先对坐标数值去重。准确地，

\[
\delta_i(v)
=\max\{j\in\mathbb N_0:v-jp_i\in D\},
\qquad r_i(v)=\nu_i(v)-\delta_i(v).
\tag{28}
\]

**命题 4。** \(\delta_i(v)\) 是 \(v\) 在其 \(D\) 后缀中的位置，\(r_i(v)\) 恰为该原实际轴链的 \(U\) 前缀点数。

**证明。** 对每个 \(j\in\mathbb N_0\)，减去 \(j e_i\) 给出双射

\[
\{\alpha\in\mathcal E(v):\alpha_i\ge j\}
\longleftrightarrow\mathcal E(v-jp_i).
\]

右边至少有两份表达的最大 \(j\)，正是左边坐标列表的第二大值。原全链中 \(v\) 的位置为 \(\nu_i(v)\)；从第一个 \(D\) 点到 \(v\) 的步数为 \(\delta_i(v)\)，两者之差就是 \(U\) 前缀点数。证毕。

当 \(r_i(v)>0\) 时，最大坐标由唯一一份表达实现，称该表达为此坐标最大值的唯一拥有者。令

\[
R(v)=\sum_i r_i(v)p_i,
\qquad
R_\alpha(v)=\sum_{\substack{i:r_i(v)>0\\
\alpha\text{ 是坐标 }i\text{ 最大值的唯一拥有者}}}
r_i(v)p_i,
\qquad \kappa(v)=|\mathcal E(v)|\ge2.
\tag{29}
\]

每个正 \(r_i\) 恰分给一份表达，因此 \(\sum_{\alpha\in\mathcal E(v)}R_\alpha(v)=R(v)\)。

**命题 5。** 每个实际多表达值满足

\[
E(v)\ge R(v)-R_\alpha(v)\quad(\alpha\in\mathcal E(v)),
\qquad
(\kappa(v)-1)R(v)\le\kappa(v)E(v),
\qquad R(v)\le2E(v).
\tag{30}
\]

若有一份表达不拥有任何唯一坐标最大值，还可加强为 \(R(v)\le E(v)\)。

**证明。** 对不由 \(\alpha\) 独占最大值的每个正 \(r_i\)，有 \(\alpha_i\le\delta_i(v)\)，所以 \(\nu_i(v)-\alpha_i\ge r_i(v)\)。又有 \(E(v)=\sum_i(\nu_i(v)-\alpha_i)p_i\)，故第一式成立。对全部 \(\kappa(v)\) 份表达求和，右边为 \((\kappa(v)-1)R(v)\)，得到第二式与 \(R\le2E\)。若某个 \(R_\alpha=0\)，直接使用第一式即可。证毕。

这个不等式把振幅与实际跨界前缀的长度连接起来，涵盖已经继承了多个关系的目标；它不要求目标是首次值，也没有把不同关系的权重相加作为供给。

## 完整截断与后缀反射

继续使用原 \(m,\mathcal M,\lambda\)。一条全链有 \(L\) 点、顶部 \(t\)，其中 \(U\) 前缀有 \(r\) 点；若 \(r>0\)，令前缀顶部为 \(u\)。定义

\[
\begin{aligned}
K_U&=\sum_i\sum_{\mathcal C:r>0}r\lambda(u),\\
A_{\rm cross}&=\sum_i\sum_{\mathcal C:r>0}
r\bigl(\lambda(u)-\lambda(t)\bigr),\\
K_D^{\rm top}&=\sum_i\sum_{\mathcal C}(L-r)\lambda(t).
\end{aligned}
\tag{31}
\]

三者非负；空前缀不取 \(u\)，单点链仍保留。逐链相减给出

\[
K_{\rm int}=K_U-A_{\rm cross}+K_D^{\rm top}.
\tag{32}
\]

\(K_U-K_{\rm int}\) 不预设符号，恢复全链必须扣回 \(A_{\rm cross}\)，同时加回 \(K_D^{\rm top}\)。

对 \(V=U,D\)，记

\[
n_V=\sum_{v\in V}\lambda(v),
\qquad G_V=\sum_{v\in V}\left\lfloor\frac vm\right\rfloor,
\qquad
F_V=\sum_{v\in V}\sum_i
\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor,
\qquad Z_V=G_V-F_V.
\tag{33}
\]

\(G_V\) 是原模数下的部分整数商和，不是新半群的 genus。对 \(v\in U\)，用 \(T_{U,i}(v)\) 表示其唯一表达前缀顶部，令

\[
X_U=\sum_i\sum_{v\in U}
\mathbf1_{\{\tau(T_{U,i}(v))+[\nu_i(v)p_i]_m\ge m\}}.
\tag{34}
\]

原位置 \(\nu_i(v)\) 仍是前缀位置，前缀反射和全链反射相减给出

\[
K_U+X_U=dn_U-F_U,
\qquad
(K_{\rm int}-K_U)+(X_{\rm int}-X_U)=dn_D-F_D,
\qquad
W=K_U-Z_U+X_U+dn_D-G_D.
\tag{35}
\]

现在反射 \(D\) 后缀。由命题 4，其位置是 \(\delta_i(v)\)，顶部仍为全链的 \(T_i(v)\)。定义

\[
F_D^\delta=\sum_{v\in D}\sum_i
\left\lfloor\frac{\delta_i(v)p_i}{m}\right\rfloor,
\qquad
X_D^\delta=\sum_i\sum_{v\in D}
\mathbf1_{\{\tau(T_i(v))+[\delta_i(v)p_i]_m\ge m\}}.
\tag{36}
\]

这次仍是有限链内置换，不要求 \(D\) 下闭，也没有更换模数，故

\[
dn_D=K_D^{\rm top}+F_D^\delta+X_D^\delta.
\tag{37}
\]

将式 (32)、(35)、(37) 合并，得到精确的有符号差

\[
\boxed{
X_{\rm int}-X_U-Z_D
=A_{\rm cross}+F_D^\delta+X_D^\delta-G_D.
}
\tag{38}
\]

所以拟支付的条件为

\[
X_{\rm int}-X_U\ge Z_D
\quad\Longleftrightarrow\quad
G_D\le A_{\rm cross}+F_D^\delta+X_D^\delta.
\tag{39}
\]

这不是 \(X_{\rm int}-X_U\ge0\)，也不是把 \(-Z_D\) 免费加到 \(K_U\) 上。即使式 (39) 成立，式 (32) 的跨界扣项仍存在，完整 Wilf 支付仍有剩余问题。

### 跨界容量的逐值分配

对每个 \(v\in D\)，定义

\[
a_\partial(v)
=\sum_{i:r_i(v)>0}r_i(v)
\bigl(\lambda(v-p_i)-\lambda(v)\bigr),
\qquad s_\partial(v)=\sum_i r_i(v).
\tag{40}
\]

正 \(r_i(v)\) 保证 \(\nu_i(v)\ge1\)，所以 \(v-p_i\in A\)；零 \(r_i\) 项不求可能不存在的前驱。每条链的 \(r_i(v)\) 在整个 \(D\) 后缀上恒等于其前缀点数 \(r\)，而差分从首个 \(D\) 点到全链顶端望远镜相消，故

\[
\boxed{A_{\rm cross}=\sum_{v\in D}a_\partial(v),}
\qquad
a_\partial(v)\ge\sum_i r_i(v)
\left\lfloor\frac{p_i}{m}\right\rfloor.
\tag{41}
\]

后一式来自

\[
\lambda(v-p_i)-\lambda(v)
=\left\lfloor\frac{p_i}{m}\right\rfloor
+\mathbf1_{\{\tau(v)+[p_i]_m\ge m\}}.
\]

令 \(F_\nu(v)=\sum_i\lfloor\nu_i(v)p_i/m\rfloor\)、\(F_\delta(v)=\sum_i\lfloor\delta_i(v)p_i/m\rfloor\)。因为 \(\nu_i=\delta_i+r_i\)，有

\[
F_\nu(v)-F_\delta(v)
\le\sum_i r_i(v)
\left(\left\lfloor\frac{p_i}{m}\right\rfloor+1\right).
\tag{42}
\]

例如逐坐标写 \(p_i=mq_i+b_i\)、\(0\le b_i<m\)，两个整数商的差不超过 \(r_iq_i+\lceil r_i b_i/m\rceil\le r_i(q_i+1)\)；\(r_i=0\) 时差恰为零。式 (4)、(41)、(42) 因而给出

\[
a_\partial(v)+F_\delta(v)-\left\lfloor\frac vm\right\rfloor
\ge-z_{\rm int}(v)-s_\partial(v).
\tag{43}
\]

此式还没有宣称右边普遍非负。它把待付取整项限定为真实唯一表达前缀的总点数。

## 两种完整的反射差支付

**定理 6。** 若 \(e=4\) 且式 (22) 的 \(\mu\ge3\)，则式 (39) 成立。

**证明。** 对任意 \(v\in D\) 简记 \(s=s_\partial(v)\)。由式 (30) 及 \(p_i\ge\mu m+1\)，

\[
E(v)\ge\frac{R(v)}2
\ge\frac{s(\mu m+1)}2.
\]

式 (5) 的三方向余数界，以及式 (23) 的旧多表达修正，分别给出

\[
-z_{\rm int}(v)
\ge\left\lfloor\frac{\mu s}{2}\right\rfloor-2,
\qquad
-z_{\rm int}(v)\ge2\mu-2.
\tag{44}
\]

若 \(s\le3\)，第二式在 \(\mu\ge3\) 时至少为四，故足以支付 \(s\)。若 \(s\ge4\)，第一式至少为 \(\lfloor3s/2\rfloor-2\ge s\)。所以对每个实际多表达值都有 \(-z_{\rm int}(v)\ge s_\partial(v)\)。代入式 (43)，得到逐值支付

\[
a_\partial(v)+F_\delta(v)
\ge\left\lfloor\frac vm\right\rfloor.
\tag{45}
\]

对 \(D\) 求和，准确得到

\[
G_D\le A_{\rm cross}+F_D^\delta,
\qquad
X_{\rm int}-X_U-Z_D\ge X_D^\delta\ge0.
\tag{46}
\]

这比式 (39) 略强，证明并未使用 \(X_D^\delta\) 来补差。证毕。

**定理 7。** 在任意嵌入维数，若 \(D\) 为实际偏序 \(\le_S\) 的反链，即全部多表达值都是首次值，则式 (39) 成立。

**证明。** 若两个多表达值可比，较大的就不是首次值；反之，非首次值有多表达真前驱，所以两个条件等价。此时 \(D\) 每个实际轴后缀只有一个点，\(\delta_i(v)=0\)、\(r_i(v)=\nu_i(v)\)，于是

\[
F_D^\delta=X_D^\delta=0.
\]

首次值的两份不同表达不可能共享某个正坐标，否则各减去该方向的一项会产生多表达真前驱。因此其全部 \(\kappa(v)\ge2\) 份表达支撑两两不交，得到

\[
\sum_i\nu_i(v)p_i=\kappa(v)v\ge2v.
\tag{47}
\]

因为 \(p_i>m\)，有 \(\lfloor p_i/m\rfloor\ge p_i/(2m)\)。由式 (41)，

\[
a_\partial(v)
\ge\sum_i\nu_i(v)\left\lfloor\frac{p_i}{m}\right\rfloor
\ge\frac1{2m}\sum_i\nu_i(v)p_i
\ge\frac vm
\ge\left\lfloor\frac vm\right\rfloor.
\tag{48}
\]

求和便给 \(G_D\le A_{\rm cross}\)，再用式 (38) 即得所需支付。证毕。

不同首次目标可以共享唯一表达前驱；这里没有为这些前驱重复发放独立供给。式 (41) 从原实际轴链的逐边差分精确分配 \(A_{\rm cross}\)，使用的始终是同一份完整容量。

## 支付范围与端点

公因子分层覆盖式 (12) 的全部真实关系，不要求多表达只由一个 binomial 生成。在 \(a\in T_0\) 的已支付分支，将式 (18) 与完整截断式 (35) 合并，得到

\[
K_U-Z_U+X_U+3n_D-G_D
=gW(T_0)+gn'+(g-1)(a-1)>0.
\tag{49}
\]

这是整个半群的联合支付。一般四生成元分支则只有式 (17) 的严格 multiplicity 下降，不能跳过仍为四生成元的基底问题。

与之不同，定理 6、7 只证明反射差支付。即使已经有 \(X_{\rm int}-X_U\ge Z_D\)，完整账本仍是

\[
W=K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}
+\bigl(X_{\rm int}-X_U-Z_D\bigr).
\tag{50}
\]

末项已支付不代表其余项非负。不能删去 \(-A_{\rm cross}\)，也不能在保留截断量的同时，再把已使用的 \(-Z_D\) 作为免费供给相加。一般 \(\mu=1,2\) 且存在继承多表达值时，式 (39) 尚未获得全域证明或真实反例；本文停止在这一明确缺口。

原点不属于 \(D\)，所有第二大坐标只在至少两份表达的值上定义。单点链、空 \(U\) 前缀和空 \(D\) 后缀始终保留。若某 \(p_i\ge c\)，该方向唯一非单点链为 \(\{0,p_i\}\)，两点均在 \(U\)；其他点作为单点链保留，\(v\in D\) 的该方向 \(\nu_i=\delta_i=r_i=0\)，式 (40) 不会访问不存在的前驱。

若 \(D=\varnothing\)，则全部边界和后缀量为空和，式 (39) 为等式。ordinary 半群 \(\{0\}\cup[m,\infty)\)、\(m\ge2\) 的 Apéry 值全部唯一表达，已包含在这个端点。\(S=\mathbb N_0\) 时 \(m=1,d=0,A=\{0\},c=\mathcal M=n=W=0\)，一般空轴恒等式直接成立；它不满足四生成元前提，无需定义式 (22) 的 \(\mu\)。

本文引用的既有证明接口为完整二支撑定理，以及在开头重新给出的实际轴与振幅恒等式。式 (26)、(30)、(38)、(46)、(48) 均由本文纸面推导获得，未以有限试验代替一般证明。一般四生成元不可约边界、完整实际容量判据和一般 Wilf 猜想仍未解决。

独立全文审查状态：已由 [review-intrinsic-relation-descent.md](review-intrinsic-relation-descent.md) 完成全部五十式、未编号证明及边界的独立审查，结论为 **PASS**。
