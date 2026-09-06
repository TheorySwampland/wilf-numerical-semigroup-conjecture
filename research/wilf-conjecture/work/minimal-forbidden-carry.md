# 极小禁点的正进位接口

记录日期：2026-09-07。本文作者与唯一互补纸面任务均完整重读 [探索入口](../ENTRY.md)。本文继续 [部分正进位预算](positive-carry-budget.md)，研究完整 Apéry 表达唯一时，哪些局部不等式足以保证全部未列加法的单位正进位。

主要结论是：给定完整下闭形状及其循环标签，只须对每个极小禁点保留一个正确输出的单位正进位不等式。正实权重使归约每步至少下降原模数，因而这些局部条件与全部未列加法对的单位进位条件等价。整数提升再保留各非零根大于原模数，就恰好得到具有该完整形状、全部 Apéry 表达唯一的数值半群；标签满射已自动保证最大公因数为一。

这给出一般局部线性接口，没有输入全部准确进位表。它不证明这些约束总有支付 Wilf 的净乘子。三维全支撑禁点的较大进位下界实际上已由 primitive 下界蕴含；真正未解决的是带非零输出的关系如何共同支付。本文没有优化前批已付的三十模数族，也没有新增 Wilf 覆盖。

## 完整形状与极小禁点

设 \(d\ge1\)，令 \(B\subseteq\mathbb N^d\) 为有限下闭集，包含原点和全部单位向量。固定

\[
\begin{gathered}
m=|B|\ge d+1,\qquad
\phi:\mathbb Z^d\longrightarrow\mathbb Z/m\mathbb Z,\\
\phi(u)=\sum_{i=1}^d u_i r_i,\qquad
\phi|_B\text{ 为双射}.
\end{gathered}
\tag{1}
\]

以下 \(r_i\) 取模 \(m\) 的最小非负代表。式 (1) 保证它们互异且属于 \(\{1,\ldots,m-1\}\)。对任意 \(u\in\mathbb N^d\)，记 \(\beta(u)\in B\) 为唯一满足 \(\phi(\beta(u))=\phi(u)\) 的点。

记坐标偏序下的极小禁点集为

\[
\mathcal G
=\min_{\le}(\mathbb N^d\setminus B),\qquad
\beta_\gamma=\beta(\gamma)\quad(\gamma\in\mathcal G).
\tag{2}
\]

每个非 \(B\) 点都支配一个 \(\gamma\in\mathcal G\)。若 \(\gamma_i>0\)，则 \(\gamma-e_i\in B\)。因此 \(\mathcal G\) 有限：它包含在有限集合 \(\bigcup_i(B+e_i)\) 中。包含全部单位点还保证 \(|\gamma|\ge2\)。

先取任意正实权重 \(\omega=(\omega_1,\ldots,\omega_d)\)，并定义

\[
h_\gamma(\omega)
=\frac{(\gamma-\beta_\gamma)\cdot\omega}{m}.
\tag{3}
\]

此时标签是固定的形式索引；实数 \(\omega_i\) 不被解释为具有实际整数余数 \(r_i\) 的生成元。式 (3) 是线性量，尚不预设整数性或半群实现。

## 单位正进位的完整压缩

**定理 1（极小禁点判据）。** 在式 (1) 与 \(\omega_i>0\) 下，以下三组条件等价：

* 对全部 \(\gamma\in\mathcal G\)，有 \(h_\gamma(\omega)\ge1\)。
* 对全部 \(u\notin B\)，有 \((u-\beta(u))\cdot\omega/m\ge1\)。
* 对全部 \(x,y\in B\) 且 \(x+y\notin B\)，有 \((x+y-\beta(x+y))\cdot\omega/m\ge1\)。

**证明。** 假设第一组条件成立。从任意 \(u\notin B\) 选择 \(\gamma\le u\)，作替换

\[
u\longmapsto u-\gamma+\beta_\gamma.
\tag{4}
\]

新向量仍在 \(\mathbb N^d\)，标签不变，且其正实值比原值减少

\[
m h_\gamma(\omega)\ge m.
\]

所有非负向量的正实值都非负，因此从初始 \(u\) 出发最多发生 \(\lfloor u\cdot\omega/m\rfloor\) 次替换。只要当前点还在 \(B\) 外，就存在可替换的极小禁点，所以归约必终止于 \(B\)。终态由标签双射唯一确定，恰是 \(\beta(u)\)。

对任意一条归约路径，令 \(N_\gamma(u)\) 为其中使用 \(\gamma\) 的次数，就有准确恒等式

\[
\boxed{
\frac{(u-\beta(u))\cdot\omega}{m}
=\sum_{\gamma\in\mathcal G}
N_\gamma(u)h_\gamma(\omega),\qquad
N_\gamma(u)\in\mathbb N.
}
\tag{5}
\]

若 \(u\notin B\)，至少发生一次替换，故右侧至少为一。各条路径的次数向量可以不同，但终态与总支付值相同。这里不需要预先构造单项式序，也不需要假设归约路径唯一。

第二组条件直接蕴含第三组。反过来，对任意 \(\gamma\in\mathcal G\)，选取 \(\gamma_i>0\)。由于 \(\gamma-e_i,e_i\in B\) 而其和 \(\gamma\notin B\)，第三组条件恰给 \(h_\gamma(\omega)\ge1\)。证毕。

对于 \(x+y\in B\)，正确代表就是 \(x+y\)，对应进位恒为零。因此定理 1 确定的是完整零／单位正进位模式，并且覆盖重复端点、输出为零以及任意长度的非正规表达。

若另有更强的局部下界 \(h_\gamma\ge\ell_\gamma\ge1\)，同一归约给出

\[
\frac{(u-\beta(u))\cdot\omega}{m}
\ge\sum_\gamma N_\gamma(u)\ell_\gamma.
\tag{6}
\]

完整传播没有要求知道任何 \(h_\gamma\) 的准确数值。单位下界不能改成实数意义的严格正号而仍保留定理中的单位结论。

## 整数实现与唯一表达

**定理 2（完整整数实现）。** 保持式 (1)，取整数

\[
p_i\equiv r_i\pmod m,\qquad p_i>m,\qquad
h_\gamma(p)\ge1\quad(\gamma\in\mathcal G),
\qquad
S=\langle m,p_1,\ldots,p_d\rangle.
\tag{7}
\]

则 \(S\) 是 multiplicity 为 \(m\)、embedding dimension 为 \(d+1\) 的数值半群，并且

\[
\operatorname{Ap}(S,m)=\{u\cdot p:u\in B\}.
\tag{8}
\]

式 (8) 中每个值在这组最小生成元上的表达唯一，且不使用 \(m\)。反过来，任何具有指定完整形状和标签、全部 Apéry 表达唯一的实际半群，都满足式 (7) 的全部极小禁点条件。

**证明。** 标签满射已保证

\[
\gcd(m,p_1,\ldots,p_d)=1.
\tag{9}
\]

事实上，全部 \(\phi(B)\) 都属于 \(r_1,\ldots,r_d\) 生成的子群，而它们覆盖整个 \(\mathbb Z/m\mathbb Z\)。所以无须额外假设最大公因数为一。

整数同余保证每个 \(h_\gamma(p)\) 为整数。对任意表达 \(tm+u\cdot p\)，定理 1 的归约给出

\[
tm+u\cdot p
=\beta(u)\cdot p+(t+K)m,
\qquad
t,K\in\mathbb N,
\tag{10}
\]

其中 \(K=0\) 当且仅当 \(u\in B\)。式 (1) 使 \(B\) 的整数值具有互异且完整的模 \(m\) 标签。因此每个值 \(\beta\cdot p\) 都是该余类在 \(S\) 中的最小值，得到完整的式 (8)。

若存在另一个表达 \(tm+u\cdot p=\beta\cdot p\)，归约终态仍只能是 \(\beta\)。式 (10) 迫使 \(t=K=0\)，于是 \(u\in B\)，再由标签单射得到 \(u=\beta\)。这证明实际唯一表达，所证并非仅仅存在一份 canonical 选择。

每个 \(p_i=e_i\cdot p\) 都属于式 (8)，其非平凡分解会违反刚证的唯一性，故均为 primitive。条件 \(p_i>m\) 保证 \(m\) 是最小正值，因而也 primitive。所列生成元于是恰为全部最小生成元。

反向从实际唯一表达的 Apéry 集取全部表达向量 \(B\)。子表达仍为 Apéry 表达且唯一，故 \(B\) 下闭；非 multiplicity primitive 都属于 Apéry 集，故单位点全在 \(B\)。对于 \(\gamma\in\mathcal G\)，其值若等于某个 Apéry 值，就与该值在 \(B\) 内的表达不同，违反唯一性。因此它严格高于同余 Apéry 代表，真实整数进位至少为一。证毕。

只要求 \(p_i>0\) 时，式 (8) 和唯一表达的证明仍成立，但指定的 \(m\) 未必是真正 multiplicity，甚至可能是冗余生成元。保留式 (7) 才能把该完整截面用于原 \(e,m\) 的 Wilf 问题。

在式 (7) 的实际实现中，Apéry 偏序也与 \(B\) 的坐标偏序相同。若 \(v\cdot p-u\cdot p\in S\)，将该差写成 \(tm+a\cdot p\)，则

\[
v\cdot p=tm+(u+a)\cdot p
\]

的唯一表达迫使 \(t=0,v=u+a\)。反向显然成立。因此实际 type 为

\[
t(S)=|\max_{\le}B|.
\tag{11}
\]

这里使用标准的 Apéry 极大点与 pseudo-Frobenius gap 对应：极大值减去 \(m\) 恰为 PF gap。故四生成元的未覆盖 \(t\ge e\) 区域在本接口中仍要求至少四个坐标极大点，不能省略这一实际范围。

## 标签强制的支撑分离

以下结论只依赖下闭性和式 (1)，不依赖权重或归约不等式。

**命题 3（支撑分离）。** 对每个极小禁点，及任意同标签的两个不同极小禁点，分别有

\[
\begin{gathered}
\operatorname{supp}(\gamma)\cap
\operatorname{supp}(\beta_\gamma)=\varnothing,\\
\gamma\ne\delta,\quad\phi(\gamma)=\phi(\delta)
\quad\Longrightarrow\quad
\operatorname{supp}(\gamma)\cap
\operatorname{supp}(\delta)=\varnothing.
\end{gathered}
\tag{12}
\]

**证明。** 若第一式有共同坐标 \(i\)，则 \(\gamma-e_i,\beta_\gamma-e_i\in B\)，而二者同标签。标签单射迫使它们相等，进而 \(\gamma=\beta_\gamma\)，与 \(\gamma\notin B\) 矛盾。第二式同理：共同坐标 \(i\) 使两个 \(i\) 前驱都在 \(B\) 且同标签，从而 \(\gamma=\delta\)。证毕。

因此同一输出的极小禁点支撑两两不交。特别地，全支撑极小禁点只能输出零，且全部 \(\mathcal G\) 中至多存在一个全支撑极小禁点；如果它存在，其他极小禁点都不能再输出零。

在三维中，两支撑禁点只能输出遗漏轴上的一个纯点，或零。支撑至少为二的任意两个禁点必有共同坐标，所以它们的输出彼此不同。令 \(L_i=\max\{a:ae_i\in B\}\)，便有

\[
\begin{gathered}
\#\{\gamma\in\mathcal G:
\operatorname{supp}(\gamma)=\{i,j\}\}
\le L_k+1\qquad(\{i,j,k\}=\{1,2,3\}),\\
\#\{\gamma\in\mathcal G:|\operatorname{supp}(\gamma)|\ge2\}
\le1+L_1+L_2+L_3.
\end{gathered}
\tag{13}
\]

这两式是标签的必要限制，并不声称任意满足它们的抽象关系表都可实现。

## 三个唯一四次值与高进位的边界

[平面三支撑核定理](planar-core.md#类别定理与内禀必要条件) 已证明：四生成元的潜在 Wilf 反例必须具有三个唯一表达的四次 Apéry 值，其向量为

\[
\alpha_i=(1,1,1)+e_i\qquad(i=1,2,3).
\tag{14}
\]

本文进一步讨论全部 Apéry 表达都唯一的分支，因而 \(\alpha_i\in B\)。三点的完整下闭包给出

\[
|\gamma|\ge|\operatorname{supp}(\gamma)|+2
\qquad(\gamma\in\mathcal G,\ d=3).
\tag{15}
\]

具体地，纯轴禁点至少三次，两支撑禁点至少四次，全支撑禁点至少五次。这只是逐支撑检查式 (14) 的因子，并未假设所有高次点均唯一表达于一般半群；全部唯一性是本文分支的额外前提。

对任何输出为零的禁点，由整数 primitive 条件 \(p_i\ge m+r_i\)，有

\[
h_\gamma(p)
=\frac{\gamma\cdot p}{m}
\ge |\gamma|+\frac{\gamma\cdot r}{m}
\ge|\gamma|+1.
\tag{16}
\]

因为 \(\phi(\gamma)=0\)，中间的 \(\gamma\cdot r/m\) 是正整数。所以若式 (14) 分支存在全支撑禁点，其真实进位至少为六。

这个下界合法，但它并未提供独立于 primitive 的新约束。式 (16) 的第一个不等式正是

\[
\gamma\cdot p\ge\sum_i\gamma_i(m+r_i),
\tag{17}
\]

即各个 \(p_i\ge m+r_i\) 的非负线性组合。因而只把式 (16) 的全支撑进位下界加入已含 primitive 下界的实线性系统，不能提高其最优值。带非零输出的禁点关系包含负的输出坐标，才可能增加这种系统的约束；它们仍须结合完整合法标签和实际极大点来分析。

## 接入部分正进位净容量

定理 1 的每个局部条件本身就是一个实际加法对的条件。对 \(\gamma\in\mathcal G\)，任选 \(i_\gamma\in\operatorname{supp}(\gamma)\)，定义

\[
P_\gamma=(\gamma-e_{i_\gamma},e_{i_\gamma};\beta_\gamma),
\qquad
\partial_\gamma f
=f(\gamma-e_{i_\gamma})+f(e_{i_\gamma})-f(\beta_\gamma).
\tag{18}
\]

两个端点都属于 \(B\)，此对的真实进位恰为 \(h_\gamma(p)\)。不同的 \(i_\gamma\) 给出相同的进位量；在保留内部零加法等式后，这些是等价条件，多种写法没有增加独立信息。

为明确符号，设 \(q=\lceil c/m\rceil\)、\(c=qm-\rho\)、\(0\le\rho<m\)，对 \(z\in B\) 令

\[
\lambda_z=\left\lceil\frac{c-z\cdot p}{m}\right\rceil,\qquad
s_z=(\rho+\phi(z))\bmod m,\qquad
n=\sum_{z\in B}\lambda_z.
\tag{19}
\]

对任一正确输出的对 \(P=(x,y;w)\)，记

\[
\eta_P=\frac{c+s_x+s_y-s_w}{m}.
\]

内部零加法关系 \(R\) 满足 \(\partial_R\lambda=\eta_R\)。对式 (18) 则有

\[
\partial_\gamma\lambda=\eta_{P_\gamma}-h_\gamma(p),
\qquad
h_\gamma(p)\ge\ell_\gamma
\ \Longrightarrow\
-\partial_\gamma\lambda\ge\ell_\gamma-\eta_{P_\gamma}.
\tag{20}
\]

在有效基线 \(0\le b_z\le\lambda_z\) 上，指定准确链权集合 \(C\)，令 \(\mu_z=\lambda_z-b_z\)、\(\mu|_C=0\)。对选定零关系取任意实乘子 \(\alpha_R\)，对选定禁点下界取非负乘子 \(\theta_\gamma\)。定义

\[
\begin{aligned}
A_z&=\sum_R\alpha_R\partial_R(z)
-\sum_\gamma\theta_\gamma\partial_\gamma(z),\\
H&=\sum_zb_z
+\sum_R\alpha_R(\eta_R-\partial_Rb)\\
&\hspace{1.5em}
+\sum_\gamma\theta_\gamma
(\ell_\gamma-\eta_{P_\gamma}+\partial_\gamma b).
\end{aligned}
\tag{21}
\]

于是有准确余量

\[
\boxed{
n-H
=\sum_{z\notin C}(1-A_z)\mu_z
+\sum_\gamma\theta_\gamma
\bigl(h_\gamma(p)-\ell_\gamma\bigr).
}
\tag{22}
\]

证明只须将零等式和式 (20) 代入 \(\sum_zA_z\mu_z\)，再从 \(n\) 中相减，与 [混合净容量定理](positive-carry-budget.md#混合净容量与精确余量) 相同。未知点只需 \(A_z\le1\)，固定点没有净容量限制；环与重复端点按重数计入。正进位项在 \(A_z\) 中的前置负号、以及 \(\theta_\gamma\ge0\)，均不能省略。

因此极小禁点给出一组足以控制全部模式、又能直接进入原净容量公式的部分进位约束。本文没有证明总能选择乘子使 \(e\lceil H\rceil\ge c\)。

## 三维直接支付的准确剩余条件

同一缺口也可在三维原生成元权重上明确表达。记

\[
\sigma=\sum_{u\in B}u,\qquad
v\in B,\quad M=v\cdot p=\max_{u\in B}u\cdot p,\qquad
k=3mv-4\sigma.
\tag{23}
\]

由完整 Apéry 集的 genus 公式，或逐余类数链，得到

\[
\begin{gathered}
c=M-m+1,\qquad
n=M-\frac{m-1}{2}-\frac{\sigma\cdot p}{m},\\
\boxed{m(4n-c)=k\cdot p-m(m-1).}
\end{gathered}
\tag{24}
\]

所以一个不输入全部准确进位量的明确充分条件如下：存在 \(\kappa_i\ge0\)、选定禁点的 \(\theta_\gamma\ge0\)、以及 \(\zeta_u\ge0\)，使

\[
\begin{gathered}
k=\kappa
+\sum_\gamma\theta_\gamma(\gamma-\beta_\gamma)
+\sum_{u\in B}\zeta_u(v-u),\\
\sum_i\kappa_i(m+r_i)
+m\sum_\gamma\theta_\gamma\ell_\gamma
\ge m(m-1).
\end{gathered}
\tag{25}
\]

其中 \(\kappa\) 是坐标为 \(\kappa_i\) 的向量。将第一式与 \(p\) 内积，分别使用 primitive 下界、选定进位下界及实际最大点不等式 \((v-u)\cdot p\ge0\)，再由第二式和式 (24)，便得 \(4n-c\ge0\)。

式 (25) 保留了所要找的非负乘子及其准确支付阈值；本文不声称它对全部合法三维输入可行。式 (17) 还说明，只给输出为零的禁点增加已由 primitive 得到的高进位下界，在这里不会扩大可支付域：其乘子可以吸收入 \(\kappa\)，不产生额外预算。尚需控制的是输出非零、支撑分离的局部关系如何与真实最大点共同作用。

这项障碍并非 Wilf 反例，也不是对全部极小禁点条件的否定。定理 1–2 给出的是完整且准确的局部实现接口；式 (25) 的一般支付仍未闭合。

## 两个不可省略的假设

### canonical 不自动给单位正进位

取 \(S=\langle6,7,8,9\rangle\)。其 conductor 为十二，完整 Apéry 集为 \(\{0,7,8,9,16,17\}\)。取非六根坐标的下闭 canonical 集

\[
B=\{0,e_1,e_2,e_3,2e_2,e_2+e_3\}.
\tag{26}
\]

它的六个模六标签完整互异，但 \(\gamma=e_1+e_3\) 是极小禁点，输出为 \(2e_2\)，而 \(7+9=2\cdot8\)。因此该禁点进位为零。支撑分离仍正确；错误的是仅从“选择了一份 canonical 集”推出每个禁点都至少支付一。

完整 Apéry 集可直接核验：六个值按余数零至五分别为 \(0,7,8,9,16,17\)，其减六均不在 \(S\)；十二至十七均在 \(S\)，而十一不在 \(S\)。这个例子只检验唯一性假设，不涉及新的 Wilf 覆盖。

### 指定模数不自动成为 multiplicity

令

\[
m=27,\qquad p=(9,28,30),\qquad
B=\{0,1,2\}^3.
\tag{27}
\]

标签为 \(9u_1+u_2+3u_3\bmod27\)，正好是重排后的三进制完整代表。三个极小禁点的归约为

\[
3p_1=27,\qquad
3p_2=p_3+2\cdot27,\qquad
3p_3=p_1+3\cdot27.
\tag{28}
\]

所以所有局部进位都至少为一，\(B\) 也包含式 (14) 的三个四次点。定理 1 及整数归约证明给出完整且表达唯一的 \(\operatorname{Ap}(\langle9,28,30\rangle,27)\)。

然而真正 multiplicity 是九，二十七是冗余生成元。三个实际 primitive 为 \(9,28,30\)：二十八不能由九和三十生成；三十既非九的倍数，也不能使用二十八作非平凡分解。因而实际 embedding dimension 是三。这个例子明确排除从 \(p_i>0\) 与局部正进位直接推断原 \(m,e\) 的做法；它不是四生成元未覆盖区域的实例。

## 依赖与审查范围

本文的归约、完整整数实现与支撑分离均在文内证明。净容量接口依赖 [部分正进位预算](positive-carry-budget.md)，所读版本 SHA-256 为 e9683edc2849dfe480f64b38d88b2bd3216266e4bf8e4c07e20f160774ea00a4。三个唯一四次值的必要性依赖 [平面三支撑核定理](planar-core.md)，所读版本 SHA-256 为 343d038e7b72d4e676bfd033303ee0374302d5eace04f6d924e0ed67ce8ebc0c；本文未重做该定理的有限证书核验。

作者与唯一互补纸面任务分别推导了下降终止、标签唯一、支撑分离及全部整数实现边界。互补任务独立确认最大公因数无需另加，并给出上述两个假设边界实例；作者另写出三维的准确未闭合乘子条件与高进位冗余性。成稿后的参与者交叉核验应另行记录；未参与者独立全文审查已通过（PASS），见 [独立全文终审报告](review-minimal-forbidden-carry.md)。

本批作者及其唯一互补任务的数学程序真实执行次数均为零，没有参数扫描、联网检索或 Git 操作。作者只新增本文件，没有修改旧稿。结论限于已证明的局部线性接口和必要结构；一般 \(t\ge e\) 区域以及一般 Wilf 猜想仍未解决。
