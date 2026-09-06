# 三次关系对完整增强容量的障碍

记录日期：2026-09-06。本批先完整阅读 [探索入口](../ENTRY.md)，在 [非邻接与分量根的联合容量](neighbor-root-capacity.md) 和 [关系与未选二项权的容量](relation-capacity.md) 的既有恒等式上继续作纸面推导。作者、负责人及参与构造核查的子代理分别重建了下述真实四生成元族；数学程序、参数扫描、联网和 Git 操作均为零。

本文否定一个此前尚未裁决的一般候选：即使同时保留全部七项增强容量和完整右尾，所得下界也不一定非负。真实无限族的下界为 \((35-8t)/3\)，从 \(t=5\) 起严格为负，并随 \(t\) 趋向负无穷。这里没有删去取整、根、PP 或尾项。

该族的真实 Wilf 余量为 \(21t+19>0\)，已有实际二次后继证书也给出 \(W\ge18\)。因此它是这一增强计数证书的反例，不是 Wilf 反例，也不属于此前全部充分条件之外的新 Wilf 区域。下述计算定位了真实三次约化及其四次延伸中尚未计入的权；一般 Wilf 猜想仍未解决。

## 既有预算的含义

先固定一般数值半群 \(S\)，其 multiplicity、conductor、最小生成元集分别为 \(m,c,P\)，并设 \(c>m\)。沿用

\[
\begin{gathered}
A=\operatorname{Ap}(S,m),\qquad
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,\\
P_L^*=(P\cap[0,c))\setminus\{m\},\qquad
k=|P_L^*|,\qquad p=k+1,\\
Z=(A\cap[1,c))\setminus P,\qquad h=|Z|,\\
\mathcal R=(A\cap[c,c+m))\setminus P,\qquad
R=|P\cap[c,c+m)|,\qquad e=p+R,\\
\lambda(v)=\left\lceil\frac{c-v}{m}\right\rceil,\qquad
N_P=\sum_{a\in P_L^*}\lambda(a),\qquad
N_D=\sum_{z\in Z}\lambda(z),\\
n=|S\cap[0,c)|=q+N_P+N_D,\qquad W=en-c.
\end{gathered}
\tag{1}
\]

允许对池包括两个端点均在 \(P_L^*\) 的无序 PP 对，允许对角，以及角色不同的 PD 对 \((b,z)\in P_L^*\times Z\)。对实际和值 \(w\)，其基权及对的实际链权为

\[
k_w=\left\lceil\frac{2c-w}{m}\right\rceil,\qquad
\omega_{\{a,b\}}=\lambda(a)+\lambda(b),\qquad
\omega_{(b,z)}=\lambda(b)+\lambda(z),
\]

\[
\varepsilon_\alpha=\omega_\alpha-k_{s(\alpha)}\in\{0,1\},
\qquad
\eta_w=\sum_{s(\alpha)=w}\varepsilon_\alpha,\qquad
\ell_w=q+\lambda(w)-1\quad(w\in Z).
\tag{2}
\]

这里的支持是全部实际表达的 primitive 支持。令

\[
\operatorname{Supp}(z)=\{a\in P_L^*:z-a\in S\},
\quad
N_A(a)=\{b\in P_L^*:a+b\in A\cap[1,c)\},
\]

\[
C_z=\bigcap_{a\in\operatorname{Supp}(z)}N_A(a),
\quad
\mathcal F=\{(b,z):b\notin C_z\},
\quad
\theta_{b,z}=1-\frac1{|\operatorname{Supp}(z)\cup\{b\}|}.
\tag{3}
\]

对 Apéry composite 和值 \(w\)，以 PD 根为顶点、以 \(w-a-b\in S\setminus\{0\}\) 为不同根间的边构造 \(\Gamma_w\)。设其分量数为 \(c_w\)，PP 表示数为 \(\pi_w\)，并令 \(\kappa_w=\pi_w+c_w\)。空 PD 图的分量数为零。

既有七项容量为

\[
\begin{aligned}
\mathcal B_{\rm supp}
&=\sum_{(b,z)}\theta_{b,z}k_{b+z},\\
\mathcal D_{\rm force}
&=\sum_{(b,z)\in\mathcal F}
\bigl(\omega_{(b,z)}-\theta_{b,z}k_{b+z}\bigr),\\
\mathcal R_{\rm root}
&=\sum_{w\in Z\cup\mathcal R}(\kappa_w-1)k_w,\\
\mathcal Q_L
&=\sum_{w\in Z}(\eta_w+k_w-\ell_w),\\
\mathcal Q_R
&=\sum_{w\in\mathcal R}(\eta_w-1)_+,\\
\mathcal P_{\rm bad}
&=\sum_{\substack{\alpha\ {\rm PP}\\s(\alpha)\notin A}}\omega_\alpha,\\
\mathcal Q_{\rm bad}
&=\sum_{\substack{(b,z)\notin\mathcal F\\b+z\notin A}}\varepsilon_{(b,z)}.
\end{aligned}
\tag{4}
\]

记其和为 \(\mathcal C_{\rm nr}\)。对每个右纤维选择实际最大权对，令

\[
\begin{aligned}
V_*&=\#\{w\in\mathcal R:k_w=q,\ \eta_w>0\},\\
b_*&=\#\{w\in\mathcal R:k_w=q-1,\ \eta_w=0\},\\
\mathcal T_{\rm tail}&=V_*+\rho-b_*.
\end{aligned}
\]

既有结果的完整增强下界及其精确差额为

\[
\begin{aligned}
\mathcal L_{\rm nr}
&=(R-h)N_P+(R+2)N_D-h
+\mathcal C_{\rm nr}+\mathcal T_{\rm tail},\\
W-\mathcal L_{\rm nr}
&=\mathcal G_A+\mathcal G_{\rm bad}=\mathcal G\ge0,
\end{aligned}
\tag{5}
\]

\[
\begin{aligned}
\mathcal G_A
&=\sum_{w\in Z\cup\mathcal R}k_w
\left(\operatorname{rank}\Gamma_w-
\sum_{b+z=w}\theta_{b,z}\right),\\
\mathcal G_{\rm bad}
&=\sum_{\substack{(b,z)\notin\mathcal F\\b+z\notin A}}
(1-\theta_{b,z})k_{b+z}.
\end{aligned}
\tag{6}
\]

本文反驳的是一般候选 \(\mathcal L_{\rm nr}\ge0\)，不改变已经证明的 \(W\ge\mathcal L_{\rm nr}\) 或式 (5) 的精确恒等式。

## 真实四生成元族

**命题 1。** 对任意整数 \(t\ge2\)，设

\[
m=13,\qquad a=13t+1,\qquad b=13t+3,\qquad d=13t+9,
\qquad S_t=\langle13,a,b,d\rangle.
\tag{7}
\]

则四个数恰为最小生成元，并且

\[
\boxed{
\begin{aligned}
W(S_t)&=21t+19,\\
\mathcal G(S_t)&=\frac{71t+22}{3},\\
\mathcal L_{\rm nr}(S_t)&=\frac{35-8t}{3}.
\end{aligned}}
\tag{8}
\]

特别地，\(\mathcal L_{\rm nr}(S_t)<0\) 当且仅当整数 \(t\ge5\)，且 \(\mathcal L_{\rm nr}(S_t)\to-\infty\)。

### Apéry 最小性与全部表达

用形式变量 \(x,y,z\) 分别代表实际生成元 \(a,b,d\)，并以

\[
\operatorname{val}(x^iy^jz^u)=ia+jb+ud
\]

解释单项式。候选下闭集为

\[
\mathfrak B
=\{1,x,y,z,x^2,xy,xz,y^2,yz,z^2,x^2z,xy^2,yz^2\}.
\tag{9}
\]

候选的实际值及剩余如下。这里 \(\lambda\) 列使用后面由最大值证明的真实 conductor；右值的 \(\lambda\) 为零。

| 单项式 | 实际值 | 模 \(13\) 剩余 | \(\lambda\) |
| --- | --- | ---: | ---: |
| \(1\) | \(0\) | \(0\) | \(3t+1\) |
| \(x\) | \(a=13t+1\) | \(1\) | \(2t+1\) |
| \(y\) | \(b=13t+3\) | \(3\) | \(2t+1\) |
| \(z\) | \(d=13t+9\) | \(9\) | \(2t\) |
| \(x^2\) | \(2a=26t+2\) | \(2\) | \(t+1\) |
| \(xy\) | \(a+b=26t+4\) | \(4\) | \(t+1\) |
| \(xz\) | \(a+d=26t+10\) | \(10\) | \(t\) |
| \(y^2\) | \(2b=26t+6\) | \(6\) | \(t+1\) |
| \(yz\) | \(b+d=26t+12\) | \(12\) | \(t\) |
| \(z^2\) | \(2d=26t+18\) | \(5\) | \(t\) |
| \(x^2z\) | \(2a+d=39t+11\) | \(11\) | \(0\) |
| \(xy^2\) | \(a+2b=39t+7\) | \(7\) | \(1\) |
| \(yz^2\) | \(b+2d=39t+21\) | \(8\) | \(0\) |

这些剩余恰为 \(0,\ldots,12\) 各一次。七个未保留的三次单项式具有以下严格约化：

| 禁单项式 | 实际关系 | 提取的 \(13\) 的系数 |
| --- | --- | ---: |
| \(x^3\) | \(3a=b+13(2t)\) | \(2t\) |
| \(y^3\) | \(3b=d+13(2t)\) | \(2t\) |
| \(z^3\) | \(3d=a+13(2t+2)\) | \(2t+2\) |
| \(x^2y\) | \(2a+b=2d+13(t-1)\) | \(t-1\) |
| \(xz^2\) | \(a+2d=2b+13(t+1)\) | \(t+1\) |
| \(y^2z\) | \(2b+d=2a+13(t+1)\) | \(t+1\) |
| \(xyz\) | \(a+b+d=13(3t+1)\) | \(3t+1\) |

所有提取系数在 \(t\ge2\) 时为正。任意四次单项式都包含一个禁三次因子：指数型 \(4\) 或 \(31\) 含纯立方，型 \(22\) 在对应两轴的两个 \(21\) 型三次因子中至少含一个禁项，型 \(211\) 含 \(xyz\)。因而任何更高次数的单项式也有禁因子。

于是，任何不在 \(\mathfrak B\) 中的表达都可提取一个正倍数 \(13\)，并严格降低剩余非 \(13\) 表达的实际值。反复约化必终止在 \(\mathfrak B\)。包含生成元 \(13\) 的原表达先将其计入提取量即可。因此每个 \(S_t\) 元素均为某个 \(\operatorname{val}(\beta)\)、\(\beta\in\mathfrak B\)，加上非负倍数 \(13\)。

候选剩余互异，所以同一剩余下的所有半群元素都不小于该候选，证明

\[
A=\operatorname{Ap}(S_t,13)
=\{\operatorname{val}(\beta):\beta\in\mathfrak B\}.
\tag{10}
\]

这还证明每个 Apéry 值的全部 primitive 表达唯一：若另一份表达含 \(13\)，或含禁因子，约化后就会得到同剩余的严格更小候选，矛盾；若不含禁因子，则它已在 \(\mathfrak B\)，由剩余互异只能是原单项式。这里不是任意挑一份 canonical 表达后忽略其他表达。

又 \(\gcd(13,a)=1\)，而 \(a,b,d>13\)，所以 multiplicity 确为 \(13\)。三者满足 \(a<b<d<2a\)，两两差为 \(2,6,8\)，均是严格介于 \(0\) 与 \(13\) 之间的整数。因此它们不能由两个非 \(13\) 根相加，也不能由另一个非 \(13\) 根再加正倍数 \(13\)，且各自均不是 \(13\) 的倍数。这证明 \(e=4\)。

### 导子与左列

最大 Apéry 值为 \(b+2d=39t+21\)，故

\[
\boxed{
c=39t+9,\qquad q=3t+1,\qquad \rho=4.
}
\tag{11}
\]

全部二次值都在左侧，因为 \(2d=26t+18<c\)。三个三次值分别为

\[
2a+d=c+2,\qquad a+2b=c-2,\qquad b+2d=c+12.
\]

因此

\[
\begin{gathered}
P_L^*=\{a,b,d\},\qquad k=3,\qquad p=e=4,\qquad R=0,\\
Z=\{2a,a+b,a+d,2b,b+d,2d,a+2b\},\qquad h=7,\\
\mathcal R=\{2a+d,b+2d\}.
\end{gathered}
\tag{12}
\]

由表中的列长，

\[
\boxed{
N_P=6t+2,\qquad N_D=6t+4,\qquad
n=15t+7,\qquad W=21t+19.
}
\tag{13}
\]

这一步直接由真实半群计算 \(W\)，没有依赖任何待检验的容量充分条件。

## 完整允许对池

### 全部六个 PP

六个 PP 和值都是唯一表达的左 Apéry 值；对应对角各计一次。每行的左保留量等于 \(\omega-\ell_w\)。

| PP 对 | \(w\) | \(\omega\) | \(k_w\) | \(\varepsilon\) | \(\ell_w\) | \(\omega-\ell_w\) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| \(\{a,a\}\) | \(2a\) | \(4t+2\) | \(4t+2\) | \(0\) | \(4t+1\) | \(1\) |
| \(\{a,b\}\) | \(a+b\) | \(4t+2\) | \(4t+2\) | \(0\) | \(4t+1\) | \(1\) |
| \(\{a,d\}\) | \(a+d\) | \(4t+1\) | \(4t+1\) | \(0\) | \(4t\) | \(1\) |
| \(\{b,b\}\) | \(2b\) | \(4t+2\) | \(4t+1\) | \(1\) | \(4t+1\) | \(1\) |
| \(\{b,d\}\) | \(b+d\) | \(4t+1\) | \(4t+1\) | \(0\) | \(4t\) | \(1\) |
| \(\{d,d\}\) | \(2d\) | \(4t\) | \(4t\) | \(0\) | \(4t\) | \(0\) |

它们的总权为 \(24t+8=4N_P\)，全部六行对 \(\mathcal Q_L\) 的贡献合计为 \(5\)。

### 全部二十一个 PD

以下十个三次和值穷尽三个根与六个左二次值形成的十八个 PD。表中同格列出两个或三个对时，每个对都分别具有该行的 \((\omega,k_w,\varepsilon,\theta)\)；两种权不同的纤维分行列出。“非 A”表示实际和值不属于 Apéry。

| \(w\) | 所在位置 | PD 对 | \(\omega\) | \(k_w\) | \(\varepsilon\) | \(\theta\) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| \(3a\) | 非 A | \((a,2a)\) | \(3t+2\) | \(3t+2\) | \(0\) | \(0\) |
| \(2a+b\) | 非 A | \((a,a+b),(b,2a)\) | \(3t+2\) | \(3t+1\) | \(1\) | \(1/2\) |
| \(2a+d\) | 右 | \((a,a+d),(d,2a)\) | \(3t+1\) | \(3t+1\) | \(0\) | \(1/2\) |
| \(a+2b\) | 左 | \((a,2b),(b,a+b)\) | \(3t+2\) | \(3t+1\) | \(1\) | \(1/2\) |
| \(a+b+d\) | 非 A | \((a,b+d),(b,a+d),(d,a+b)\) | \(3t+1\) | \(3t+1\) | \(0\) | \(2/3\) |
| \(a+2d\) | 非 A | \((a,2d)\) | \(3t+1\) | \(3t\) | \(1\) | \(1/2\) |
| \(a+2d\) | 非 A | \((d,a+d)\) | \(3t\) | \(3t\) | \(0\) | \(1/2\) |
| \(3b\) | 非 A | \((b,2b)\) | \(3t+2\) | \(3t+1\) | \(1\) | \(0\) |
| \(2b+d\) | 非 A | \((b,b+d),(d,2b)\) | \(3t+1\) | \(3t+1\) | \(0\) | \(1/2\) |
| \(b+2d\) | 右 | \((b,2d)\) | \(3t+1\) | \(3t\) | \(1\) | \(1/2\) |
| \(b+2d\) | 右 | \((d,b+d)\) | \(3t\) | \(3t\) | \(0\) | \(1/2\) |
| \(3d\) | 非 A | \((d,2d)\) | \(3t\) | \(3t\) | \(0\) | \(0\) |

余下三个 PD 的 composite 端点均为唯一的左三次值 \(v=a+2b\)，其实际支持为 \(\{a,b\}\)：

| \(w\) | 所在位置 | PD 对 | \(\omega\) | \(k_w\) | \(\varepsilon\) | \(\theta\) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| \(2a+2b=52t+8\) | 非 A | \((a,v)\) | \(2t+2\) | \(2t+1\) | \(1\) | \(1/2\) |
| \(a+3b=52t+10\) | 非 A | \((b,v)\) | \(2t+2\) | \(2t+1\) | \(1\) | \(1/2\) |
| \(a+2b+d=52t+16\) | 非 A | \((d,v)\) | \(2t+1\) | \(2t+1\) | \(0\) | \(2/3\) |

这些四次和值都超过 \(c+12\)，故均不在 Apéry。它们互异，并且最小值比最大三次和值 \(39t+27\) 还大 \(13t-19\ge7\)。十个三次和值的常数项 \(3,5,11,7,13,19,9,15,21,27\) 也互异。最后，最小三次和值与最大二次和值之差为 \(13t-15>0\)。因此所有表格之间没有隐藏的实际和值碰撞。

对池共有六个 PP 和二十一个 PD；每个左 composite 都有三个允许根，所有对及对角均已纳入。

## 七项与尾项的精确值

### 邻域和分量根

六个 PP 都是左 Apéry，故对每个 \(r\in\{a,b,d\}\) 都有

\[
N_A(r)=\{a,b,d\},\qquad
C_z=\{a,b,d\}\quad(z\in Z),\qquad
\mathcal F=\varnothing.
\tag{14}
\]

这里确实包含三个对角方向，不能把简单图的无 loop 约定代入允许邻域。

每个二次 Apéry 纤维只有一个 PP，故 \(\pi_w=1,c_w=0,\kappa_w=1\)。每个三次 Apéry 纤维恰有两个 PD，其根相邻，交换图为 \(K_2\)，故 \(\pi_w=0,c_w=1,\kappa_w=1\)。于是

\[
\mathcal D_{\rm force}=\mathcal R_{\rm root}
=\mathcal P_{\rm bad}=0,\qquad
\mathcal G_A=0.
\tag{15}
\]

最后一个等式也可逐图看出：每个 \(K_2\) 的秩与两个支持系数之和都为 \(1\)；空 PD 图两者都为零。

### 逐项求和

三次 PD 的支持权合计为 \(24t+6\)；三个四次 PD 的系数之和为 \(5/3\)，共同基权为 \(2t+1\)。因此

\[
\mathcal B_{\rm supp}
=24t+6+\frac53(2t+1)
=\frac{82t+23}{3}.
\tag{16}
\]

六个左 PP 给 \(\mathcal Q_L\) 贡献 \(5\)。左三次纤维 \(a+2b\) 满足 \(k_w=\ell_w=3t+1\)、\(\eta_w=2\)，再给贡献 \(2\)。两个右纤维的 \(\eta_w\) 分别为 \(0,1\)，都不给 \(\mathcal Q_R\) 贡献。非 Apéry 三次对中的非零 \(\varepsilon\) 来自 \(3b\) 的一个、\(2a+b\) 的两个及 \(a+2d\) 的一个；四次对再给两个。因此

\[
\mathcal Q_L=7,\qquad
\mathcal Q_R=0,\qquad
\mathcal Q_{\rm bad}=6.
\tag{17}
\]

全部七项精确为

| 容量 | 值 |
| --- | ---: |
| \(\mathcal B_{\rm supp}\) | \((82t+23)/3\) |
| \(\mathcal D_{\rm force}\) | \(0\) |
| \(\mathcal R_{\rm root}\) | \(0\) |
| \(\mathcal Q_L\) | \(7\) |
| \(\mathcal Q_R\) | \(0\) |
| \(\mathcal P_{\rm bad}\) | \(0\) |
| \(\mathcal Q_{\rm bad}\) | \(6\) |

右值 \(2a+d\) 的基权是 \(q\)，但没有正取整；右值 \(b+2d\) 的基权是 \(q-1\)，且恰有一个正取整。两处的实际最大对权均为 \(q\)，所以 \(V_*=b_*=0\)。由此

\[
\boxed{
\mathcal C_{\rm nr}=\frac{82t+62}{3},
\qquad
\mathcal T_{\rm tail}=\rho=4.
}
\tag{18}
\]

基项则为

\[
(R-h)N_P+(R+2)N_D-h
=-7(6t+2)+2(6t+4)-7
=-30t-13.
\tag{19}
\]

将全部项代入式 (5)，立即得到

\[
\boxed{
\mathcal L_{\rm nr}
=-30t-13+\frac{82t+62}{3}+4
=\frac{35-8t}{3}.
}
\tag{20}
\]

### 未计余量的来源

由 \(\mathcal F=\varnothing\)，所有非 Apéry PD 都属于式 (6) 的未强制部分。七个非 Apéry 三次纤维各自留下恰好一份基权：纯立方只有一个系数为零的对；二根混合纤维有两个系数为 \(1/2\) 的对；三根混合纤维有三个系数为 \(2/3\) 的对。

| 非 Apéry 三次和值 | 留在 \(\mathcal G_{\rm bad}\) 中的权 |
| --- | ---: |
| \(3a\) | \(3t+2\) |
| \(3b\) | \(3t+1\) |
| \(3d\) | \(3t\) |
| \(2a+b\) | \(3t+1\) |
| \(a+2d\) | \(3t\) |
| \(2b+d\) | \(3t+1\) |
| \(a+b+d\) | \(3t+1\) |

三次部分合计 \(21t+6\)。三个四次 PD 另外留下

\[
\left(\frac12+\frac12+\frac13\right)(2t+1)
=\frac{8t+4}{3}.
\]

所以

\[
\boxed{
\mathcal G=\mathcal G_{\rm bad}
=21t+6+\frac{8t+4}{3}
=\frac{71t+22}{3}.
}
\tag{21}
\]

结合式 (13) 再次得到 \(W-\mathcal G=(35-8t)/3\)，独立核对式 (20)。这份损失完全来自非 Apéry 对；该族没有 Apéry 交换秩余量。

### 原对池的交叉核对

以 \(T_w\) 表示纤维总权，以 \(M_w\) 表示其最大对权。左、右、非 Apéry 对的原总权分别为

\[
\sum_{w\in Z}T_w=30t+12,\qquad
\sum_{w\in\mathcal R}T_w=12t+3,\qquad
\sum_{w\notin A}T_w=42t+19.
\]

三者之和为 \(84t+34\)，也等于逐端点双计数给出的

\[
4N_P+hN_P+3N_D=84t+34.
\tag{22}
\]

所有左纤维的精确保留量为 \(3t+8\)：六个 PP 留下 \(5\)，左三次纤维留下 \(2(3t+2)-(3t+1)=3t+3\)。两个右纤维留下的权分别为 \(3t+1\) 和 \(3t\)，故

\[
\begin{aligned}
E_{\rm par}+H_{\rm round}&=3t+8,\\
\Omega&=(42t+19)+(6t+1)=48t+20,\\
E_{\rm par}+H_{\rm round}+\Omega
&=51t+28
=\mathcal C_{\rm nr}+\mathcal G.
\end{aligned}
\tag{23}
\]

基项、此精确对池与尾项相加又给 \(21t+19\)。因此负值不来自漏选右对、遗漏 PP 对角、取整错位或重复扣除尾窗。

## 二项代表与关系阈值的定位

沿用 [关系容量的二项层](relation-capacity.md)，令 \(M_+=S_t\setminus\{0\}\)，并定义

\[
A_2=A\cap(2M_+\setminus3M_+),\qquad
A_+=(A\setminus(\{0\}\cup P))\setminus A_2.
\]

唯一表达证明给出：\(A_2\) 恰为六个二次值，\(A_+\) 恰为三个保留的三次值。每个 \(A_2\) 只有一个 PP 可选；任意代表选择 \(\sigma\) 因而都会选择全部六个 PP。若 \(U_\sigma\) 表示原 PP 池中未被选走的全部实际权，则

\[
U_\sigma=0,\qquad
B_0=\sum_{w\in Z\cup\mathcal R}(\kappa_w-1)=0,\qquad
B_1=\sum_{w\in A_+}(c_w-1)=0.
\tag{24}
\]

未加权恒等式在这里是

\[
B_0+\#\{\text{非 Apéry PP}\}
=\binom{k+1}{2}-|A_2|+B_1=6-6=0.
\]

这不构成恒等式的反例；它说明此族没有可供二项选择释放的剩余 PP 权，也没有多分量 Apéry 关系根。

三个纯平方的实际支持大小为 \(1\)，三个混合二次值和左三次值的支持大小均为 \(2\)。又 \(C_z=P_L^*\)，所以

\[
J_{\rm neigh}=J_{\rm supp}
=3+\frac32+\frac12=5,
\]

\[
R+\frac{B_0}{k}+\frac{\mathcal P_{\rm bad}}{N_P}
=R+\frac{B_1}{k}+\frac{U_\sigma}{N_P}=0.
\tag{25}
\]

因此非邻接／根／PP 阈值和未选 PP 改进阈值都失败。分母合法，因为 \(h=7\) 且 \(N_P=6t+2>0\)。

更细的关系预算也完全吻合。记 \(Q_2\) 为左二项值的 \(\ell_w\) 之和加上 \(q\) 倍右二项值数，则本族无右二项值，并有

\[
Q_2=24t+3,\qquad pN_P=24t+8,\qquad
\Xi=6.
\]

这里 \(\Xi\) 由左三次纤维的 \(\eta=2\)、两个右三次纤维的 \(\eta\) 总和 \(1\)，以及 \(\rho-\nu=4-1=3\) 组成；\(\nu\) 是右侧 \(k_w=q-1\) 的高层值数。故原关系组合精确为

\[
\begin{aligned}
\mathcal P_{\rm bad}+\mathcal R_{\rm root}
+\mathcal Q_L+\mathcal Q_R+\mathcal T_{\rm tail}
&=11\\
&=pN_P-Q_2+\Xi\\
&=U_\sigma+R_{\rm hi}+\Psi_\sigma,
\end{aligned}
\tag{26}
\]

其中 \(R_{\rm hi}=0,\Psi_\sigma=11\)。这些一般恒等式仍然正确，但没有自动支付式 (21) 中的全部非 Apéry 余量。

七条严格约化也解释了问题为何已出现在三次关系：所有二次值都是合法左 Apéry，允许邻域看不到缺失；七个三次值却实际含有可提取的正倍数 \(13\)，因而全部落在 Apéry 之外。唯一的左三次值再延伸还产生三个非 Apéry 四次值。此处只使用所列真实等值关系，不额外宣称它们组成半群关系理想的某个全局极小生成集。

## 已有 Wilf 证书的定位

唯一表达使式 (9) 自身就是全部三条非 multiplicity 轴上的 canonical Apéry 下闭集。其左二次代表包含全部三个 loop 和全部三条不同端点边，因此 [关系容量的二次图条件](relation-capacity.md) 中的潜在后继检查失败：每个 loop 的左端为 \(2\cdot2+2=6>d_{\rm ax}=3\)，每条非环边的左端为 \(2\cdot1+3(1+1)=8>d_{\rm ax}+2=5\)。粗最大度条件 \(e\ge2\Delta+3\) 也不成立，因为 \(\Delta=2,e=4<7\)。

但实际三次后继比这个完整二次图允许的潜在后继少。使用 [实际二次后继定理](successor-budget.md) 的记号 \(a_{\rm suc}(\beta)\) 和 \(b_{\rm bdry}(\beta)\)，六个二次点恰有下表：

| \(\beta\) | 唯一后继方向 | \(a_{\rm suc}(\beta)\) | \(b_{\rm bdry}(\beta)\) |
| --- | --- | ---: | ---: |
| \(x^2\) | \(z\) | \(1\) | \(4\) |
| \(xy\) | \(y\) | \(1\) | \(3\) |
| \(xz\) | \(x\) | \(1\) | \(3\) |
| \(y^2\) | \(x\) | \(1\) | \(4\) |
| \(yz\) | \(z\) | \(1\) | \(3\) |
| \(z^2\) | \(y\) | \(1\) | \(4\) |

每个二次点的高度都是 \(1\)，原点和单位点的边界权为零，三个三次点的高度为零。因此既有几何量为

\[
C=4+3+3+4+3+4=21,\qquad
J'=3,\qquad W\ge C-J'=18.
\tag{27}
\]

甚至真实模余量也不是此族的障碍。设 \(M_A=\max A=39t+21\)，写

\[
M_A-\operatorname{val}(\beta)=13k_\beta+r_\beta,
\qquad 0\le r_\beta<13.
\]

按上述六个二次点的次序，\(k_\beta\) 为 \(t+1,t+1,t,t+1,t,t\)，\(r_\beta\) 为 \(6,4,11,2,9,3\)。三个三次点 \(x^2z,xy^2,yz^2\) 的 \(k_\beta\) 为 \(0,1,0\)，\(r_\beta\) 为 \(10,1,0\)，边界权均为 \(6\)。于是

\[
\begin{gathered}
K=\sum_\beta b_{\rm bdry}(\beta)k_\beta=21t+17,\\
R_{\rm res}=\sum_\beta b_{\rm bdry}(\beta)r_\beta
=116+66=182,\qquad
Q_{\rm mod}=\frac{(3-1)13\cdot12}{2}=156,\\
H=\frac{Q_{\rm mod}-R_{\rm res}}{13}=-2,
\qquad W=K-H=21t+19.
\end{gathered}
\tag{28}
\]

这里 \(R_{\rm res}\) 与前文右 primitive 数 \(R=0\) 是不同的量。该定位同时说明：不能从本族的增强计数下界为负，推断已有进位／后继证书失败，更不能将其表述为 \(H>0\) 的困难族。

## 首个负成员与适用边界

对预先由通式阈值选出的 \(t=5\)，有

\[
S_5=\langle13,66,68,74\rangle,
\]

\[
A=\{0,66,68,74,132,134,136,140,142,148,202,206,216\},
\]

\[
\begin{gathered}
c=204,\qquad q=16,\qquad \rho=4,\qquad
N_P=32,\qquad N_D=34,\qquad n=82,\\
W=124,\qquad
\mathcal C_{\rm nr}=\frac{472}{3},\qquad
\mathcal G=\frac{377}{3},\\
\mathcal L_{\rm nr}=-163+\frac{472}{3}+4=-\frac53.
\end{gathered}
\tag{29}
\]

这只是通式的纸面代入，没有通过参数扫描寻找阈值。对 \(t=2,3,4\)，同一精确下界分别是 \(19/3,11/3,1\)；所有构造与恒等式从 \(t=2\) 起成立，严格负值的子族从 \(t=5\) 起成立。\(t=1\) 的约化系数 \(t-1\) 为零，本文不将唯一表达证明延伸到该端点。

本文得到的否定结论具有固定 \(m=13,e=4\)、真实 Apéry、唯一表达和完整原对池；负值无界不是增加形式自由原子或删去尾项造成的。它要求后续一般证明真正补回或替代式 (21) 的非 Apéry 余量。现有七项容量定理、关系恒等式、充分阈值及实际后继定理均保持成立；一般 Wilf 猜想仍未解决。
