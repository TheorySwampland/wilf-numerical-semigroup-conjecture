# 右 primitive 的四层、五层与删顶界

记录日期：2026-09-06。本文完整重读 [探索入口](../ENTRY.md)，继续上一批的六生成元非正窗口。本文作者与唯一理论子任务采用纸面推导，数学程序执行次数为零；没有参数、同余或形状扫描，没有研究联网或 Git 操作。本路线只新增此稿，这项零程序记录不代表负责人其他并行路线的计算用量。

记 \(m,c,e\) 为 multiplicity、conductor 和嵌入维数，\(P\) 为 primitive 集，并记

\[
n=|S\cap[0,c)|,\qquad W=en-c,\qquad q=\lceil c/m\rceil,\qquad
R=|(P\setminus\{m\})\cap[c,c+m)|.
\]

右 primitive 的计数 \(R\) 始终不包含 \(m\)。

**定理 1：任意右 primitive 的四层严格性。** 若 \(e=6\)、\(m>6\)、\(R\ge1\) 且 \(q=4\)，则

\[
\boxed{W\ge1.}
\tag{1}
\]

这里没有要求所选右 primitive 等于 \(c\)，也没有要求其他四个非 multiplicity primitive 位于左侧。

**定理 2：唯一右 primitive 的五层严格性。** 若 \(e=6\)、\(m>6\)、\(R=1\) 且 \(q=5\)，则

\[
\boxed{W\ge1.}
\tag{2}
\]

定理 2 使用剩余四根全部位于左侧；不能把它单独改写为任意 \(R\ge1\) 的结论。

**推论：primitive conductor 的非正窗口。** 与上一批的 [右轴余量与窗口定理](right-axis-surplus.md) 合并，得到

\[
\boxed{
\begin{gathered}
e=6,\quad c>m\text{ 为 primitive},\quad W=-k\le0,\quad k\in\mathbb Z_{\ge0}\\
\Longrightarrow\
R=1,\quad m\ge23,\quad n\ge4q-1,\quad
6\le q\le10,\quad 5m<c<10m.
\end{gathered}
}
\tag{3}
\]

每一份完整 canonical Apéry 截面仍必须含混合四次点。若删除 \(c\) 不是 strong，则进一步有

\[
\boxed{
c+5k\le9m-36,\qquad 6\le q\le9.
}
\tag{4}
\]

全部非正结论包含 \(k=0\)。本文没有统一排除式 (3) 或式 (4) 的剩余区域，没有证明一般六生成元 Wilf，也没有以一般五生成元 Wilf 支付删除费用。

## 固定截面与逐链影子

本节至五层证明固定 \(e=6,m>6\)；一般嵌入维数留到删顶部分。在同一组非 multiplicity primitive 上取字典序 canonical 下闭集 \(B\)。实际权重与原模 \(m\) 的标签在 \(B\) 中都单射，且

\[
\operatorname{wt}(B)=\operatorname{Ap}(S,m),\qquad |B|=m,\qquad
M=\max\operatorname{wt}(B)=c+m-1.
\]

这份构造和实际左链恒等式见 [Apéry 路线](apery-route.md) 与 [右 primitive 窗口](right-primitive-window.md)。对 \(w\in\operatorname{Ap}(S,m)\)，有

\[
\boxed{
\ell(w)=\left\lceil\frac{c-w}{m}\right\rceil\ge0,\qquad
n=\sum_{w\in\operatorname{Ap}}\ell(w),\qquad \ell(0)=q.
}
\tag{5}
\]

任意非 multiplicity 右 primitive \(p\) 属于 \([c,c+m)\)。它与另一个非 multiplicity primitive 的和至少为 \(c+m+1>M\)，所以其坐标只以孤立单位点出现。选取一个这样的 \(p\)，删去该单位及其坐标，得到

\[
\boxed{
C\subseteq\mathbb N^4,\qquad |C|=m-1,\qquad
\operatorname{wt}(C)\le M,\qquad
\ell(p)=0.
}
\tag{6}
\]

因此 \(n\) 仍是 \(C\) 上的实际链长总和。这里始终使用原来的 \(m\)；\(C\) 不被看作模 \(m-1\) 的 Apéry 集。即使所选 \(p=M\)，式 (6) 也仅使用保留下来的实际上界，没有假定剩余最大值仍为 \(M\)。

记 \(C\) 的四个轴权重为 \(a_i\)，即 \(\operatorname{wt}(y)=\sum_i a_i y_i\)；它们均至少为 \(m+1\)。于是

\[
|\alpha|\le q\quad(\alpha\in C),
\]

因为 \((q+1)(m+1)>qm+m-1\ge M\)。若 \(\beta\le\alpha\in C\)，且 \(|\alpha|-|\beta|=h\ge1\)，则

\[
\boxed{
\operatorname{wt}(\beta)
\le c-(h-1)m-h-1<c-(h-1)m,\qquad
\ell(\operatorname{wt}(\beta))\ge h.
}
\tag{7}
\]

令 \(F_j\) 为 \(C\) 的总次数 \(j\) 层；令 \(r_j,v_j,u_j,t_j\) 分别为 \(F_j\) 的一次、二次、三次、四次影子数。影子只取对应次数的除子，空层的各影子数为零。相同低次数的影子随 \(j\) 递增而嵌套，所以式 (7) 的逐层贡献没有重计。

以下所用正规影子界都可直接由加权边计数证明。在 \(a\) 个变量中，给上升边 \(\beta\to\beta+e_i\) 权重 \(\beta_i+1\)。次数 \(j\) 的每个点收到总权 \(j\)，次数 \(j-1\) 的每个点至多送出总权 \(j+a-1\)，故

\[
\boxed{
j|F_j|\le(j+a-1)|\partial F_j|.
}
\tag{8}
\]

本稿使用 \(a=4\)。特别地，记 \(v=|F_2|,u=|F_3|,t=|F_4|,s=|F_5|\)，则

\[
\boxed{
\begin{gathered}
v\le\tfrac52r_2,\quad
u\le2v_3,\quad
t\le\tfrac74u_4,\quad
s\le\tfrac85t_5,\\
v_3\le\tfrac52r_3,\quad
u_4\le2v_4,\quad
t_5\le\tfrac74u_5.
\end{gathered}
}
\tag{9}
\]

这些式子适用于任意保留子族，不要求完整同次层。

## 四层排除

当 \(q=4\) 时，式 (6)–(7) 给出

\[
\boxed{
m=6+v+u+t,\qquad
n\ge H_4:=4+r_2+r_3+r_4+v_3+v_4+u_4.
}
\tag{10}
\]

逐组使用式 (9)，得到

\[
\begin{aligned}
6H_4-4m
&\ge -4r_2+r_3+6r_4+4v_4.
\end{aligned}
\tag{11}
\]

例如二次组满足 \(6r_2-4v\ge-4r_2\)，三次组满足 \(6r_3+6v_3-4u\ge r_3\)，四次组满足 \(6r_4+6v_4+6u_4-4t\ge6r_4+4v_4\)。

若存在混合四次点，则 \(r_4\ge2,r_3\ge2,v_4\ge1\)，而 \(r_2\le4\)。因此

\[
\boxed{
6n-4m\ge2,\qquad W=6n-c\ge2.
}
\tag{12}
\]

若不存在混合四次点，则全部次数至少四的点都为纯轴点。完整的原 \(B\) 也具有这一性质，因为被剥离的点只是孤立单位。上一批 [纯高次点定理](right-axis-surplus.md) 在 \(m>6\) 时给 \(W\ge1\)。这包括四次层为空的情形，故定理 1 得证。

这段证明没有使用剩余四根的左侧性质，因而允许剥离任意一个右 primitive。

## 五层的重复根余量

本节假设 \(q=5\) 且 \(R=1\)。剥离唯一右 primitive 后，\(C\) 的四根全部位于 \([m+1,c)\)，各自至少贡献一条左链。仍有

\[
m=6+v+u+t+s.
\]

令 \(\mathcal R\) 为三次层中至少以指数二出现的轴集合，记 \(a=|\mathcal R|\)、\(r=r_3\)。令 \(\mathcal S_4\) 为四次层的活跃轴集合，\(b=|\mathcal R\cup\mathcal S_4|\)。三次点中若出现 \(2a_i+a_j\)，允许 \(i=j\)，则

\[
2a_i\le c-2.
\]

因 \(c>4m\)，有 \(a_i<c-2m\)，所以该轴实际满足 \(\ell(a_i)\ge3\)。四次活跃轴也由式 (7) 满足 \(\ell(a_i)\ge3\)。二者取并集，只增加一次第三条链。由此得到

\[
\boxed{
n\ge
9+r+b+r_5+v_3+v_4+v_5+u_4+u_5+t_5.
}
\tag{13}
\]

这里常数九是 \(\ell(0)=5\) 加四条左根基线。\(r\) 增加第二条根链，\(b\) 增加第三条，\(r_5\) 增加第四条；其余贡献来自不同次数的点。

### 三次部分的统一亏损

三次点只能是纯三次、\(2+1\) 或 \(1+1+1\)。固定一个重复轴，前两类合计至多有 \(r\) 个点。因此

\[
\boxed{
v\le10,\qquad u\le2v_3,\qquad
u\le ra+\binom r3.
}
\tag{14}
\]

定义

\[
\mathcal B=24+6r+6b+6v_3-5v-5u.
\]

只要三次层非空，就有

\[
\boxed{\mathcal B\ge-18.}
\tag{15}
\]

完整核算如下。由于 \(b\ge a\) 及 \(v\le10\)，只需证明 \(6r+6a+6v_3-5u\ge8\)。

* 若 \(r=4,a\le3\)，则 \(6v_3-5u\ge-2u\)，式 (14) 给下界 \(24+6a-2(4a+4)=16-2a\ge10\)。
* 若 \(r=4,a=4\)，用 \(u\le2v_3\) 及 \(v_3\le10\)，下界为 \(48-4v_3\ge8\)。
* 若 \(r=3\)，式 (14) 给下界 \(18+6a-2(3a+1)=16\)。
* 若 \(r=2\)，下界为 \(12+6a-4a=12+2a\)。
* 若 \(r=1\)，恰有 \(u=v_3=a=1\)，该表达式等于十三。

因此所有非空三次层均满足式 (15)。

### 全部第五层

记

\[
Q_4=6v_4+6u_4-5t,\qquad
Q_5=6(r_5+v_5+u_5+t_5)-5s.
\]

式 (9) 给出

\[
\boxed{
Q_4\ge\tfrac12v_4\ge0,\qquad
Q_5\ge6r_5+6v_5+\tfrac52u_5.
}
\tag{16}
\]

若 \(r_5\ge2\)，则 \(v_5,u_5\ge2\)。否则某个正次影子只有一点，会迫使全部第五层只支撑同一纯轴。因此 \(Q_5\ge29\)。

若 \(r_5=1\)，则第五层恰为该轴的唯一纯五次点，且四个影子数均为一；必须保留这项精确计数，得到 \(Q_5=24-5=19\)。

所以只要 \(s>0\)，由式 (13) 及式 (15) 有

\[
\boxed{
6n-5m\ge\mathcal B+Q_4+Q_5\ge1.
}
\tag{17}
\]

第五层自动使三次层非空，故这里可以使用式 (15)。这一步排除了全部非空第五层。

## 四次层的低 conductor 半窗

现在假设 \(s=0\)。若没有混合四次点，上一批纯高次点定理已给 \(m>6\) 时严格正余量。以下固定至少一个混合四次点，因此 \(r\ge2\)。

当 \(c\le9m/2\) 时，从式 (13) 得

\[
\begin{gathered}
12n-9m\ge\mathcal B_0+K_4,\\
\mathcal B_0=54+12r+12b+12v_3-9v-9u,\qquad
K_4=12v_4+12u_4-9t.
\end{gathered}
\tag{18}
\]

先由式 (9) 得

\[
K_4\ge12v_4-\tfrac{15}{4}u_4
\ge\tfrac92v_4>0.
\]

另一方面，式 (14) 给

\[
\mathcal B_0\ge-36+12r+12a-3u.
\]

以下分支证明 \(\mathcal B_0\ge0\)；在所指出的小分支中，使用式 (18) 保留更精确的 \(v_3\)。

* \(r=4,a\le3\)：用 \(u\le4a+4\)，下界为零。
* \(r=4,a=4\)：用 \(u\le20\)，下界为零。
* \(r=3,a\ge1\)：用 \(u\le3a+1\)，下界为 \(3a-3\ge0\)。
* \(r=3,a=0\)：只能有唯一平方自由三次点，故 \(u=1,v_3=3\)；式 (18) 给下界二十七。
* \(r=2,a=2\)：用 \(u\le4\)，下界为零。
* \(r=2,a=1\)：有 \(u\le2,v_3\ge2\)，式 (18) 给下界六。

当 \(r=2\) 时不可能有 \(a=0\)，而混合四次点已排除 \(r\le1\)，所以列表完备。由此

\[
\boxed{
12n-9m>0,\qquad
c\le\tfrac92m\ \Longrightarrow\ W>0.
}
\tag{19}
\]

## 四次影子的缺边预算

以下给出高 conductor 半窗所需的纯组合引理。它适用于四变量中任意四次点族 \(F\)，只假设其中至少有一个混合点。令 \(V,U\) 分别是其二次、三次影子，暂记

\[
v=|V|,\qquad u=|U|,\qquad t=|F|,\qquad
Q=6v+6u-5t.
\]

令 \(\mathcal T\) 为 \(U\) 中出现纯三次点的轴集合，\(T=|\mathcal T|\)。等价地，\(\mathcal T\) 是 \(F\) 中曾出现指数至少三的轴集合。

**引理。**

\[
\boxed{Q+6T\ge19.}
\tag{20}
\]

本节的 \(v,u,t\) 是四次族及其影子计数，不是上一节的整个二次、三次层计数。

### 加权缺边

令 \(\mathcal P\) 为 \(V\) 中有平方的轴集合，\(p=|\mathcal P|\)，\(z=p-T\)。记 \(b_*\) 为 \(U\) 中重复轴属于 \(\mathcal P\setminus\mathcal T\) 的 \(2+1\) 型点数。每个这类平方轴都在某个四次点中以指数恰二出现，因而至少产生一个重复轴不同的 \(2+1\) 除子。所以

\[
b_*\ge z.
\]

令 \(\alpha,\beta\) 分别为 \(U,V\) 中所有不属于 \(\mathcal P\) 的轴的出现总次数。这样的轴在所计各点中的指数至多为一。

沿用式 (8) 的边权。从 \(V\) 向三次层上升时，每次把非平方轴从指数一增加到二，都缺少权二的边；每个 \(\mathcal P\setminus\mathcal T\) 平方另缺少通向纯三次点的权三边。从 \(U\) 向四次层上升时，同类非平方轴仍各缺权二；重复轴属于 \(\mathcal P\setminus\mathcal T\) 的 \(2+1\) 点另缺通向 \(3+1\) 的权三边。两类轴互不相交，故这些缺边可以相加：

\[
\boxed{
3u\le6v-2\beta-3z,\qquad
4t\le7u-2\alpha-3b_*.
}
\tag{21}
\]

代入 \(Q\)，再用第一式消去系数为负的 \(u\)，得到

\[
\boxed{
Q\ge
\frac v2+\frac{11}{6}\beta+\frac{11}{4}z
+\frac52\alpha+\frac{15}{4}b_*.
}
\tag{22}
\]

### 没有三重复轴

设 \(T=0\)，则四次点的指数均至多为二。

若 \(p\ge3\)，由 \(z=p,b_*\ge p\) 得 \(Q\ge13p/2+v/2>18\)。

若 \(p=2\)，且某个非平方轴在四次族中出现，则包含该轴的点只能是 \(2+1+1\) 或 \(1+1+1+1\)。该轴至少出现在两个三次除子与两个二次除子中，所以 \(\alpha,\beta\ge2\)。式 (22) 给

\[
Q\ge13+\frac{11}{3}+5>18.
\]

若 \(p=2\) 且没有非平方轴出现，则只有这两轴上的唯一 \(2+2\) 点；准确计数为 \(v=3,u=2,t=1\)，所以 \(Q=25\)。

若 \(p=1\)，平方的存在强制一个 \(2+1+1\) 点。另两个轴都不是平方轴，其除子给 \(\alpha,\beta\ge4,b_*\ge2\)，式 (22) 再给 \(Q>18\)。

若 \(p=0\)，只能有四变量的唯一平方自由四次点，且 \(v=6,u=4,t=1\)，所以 \(Q=55\)。

因此 \(T=0\) 的全部情形满足 \(Q>18\)。

### 一个三重复轴

设 \(T=1\)。若 \(p\ge3\)，有 \(z,b_*\ge2\)，故 \(Q\ge13>12\)。

若 \(p=2\) 且某个非平方轴出现，则 \(\alpha,\beta\ge1,v\ge3,z,b_*\ge1\)。式 (22) 给

\[
Q\ge\frac32+\frac{11}{6}+\frac{11}{4}+\frac52+\frac{15}{4}
=12+\frac13>12.
\]

若 \(p=2\) 且没有非平方轴出现，记唯一三重复轴为 \(x\)，另一轴为 \(y\)。四次点只能是 \(x^4,x^3y,x^2y^2\)。为保留 \(y\) 的平方，第三点必须存在；为保留 \(T=1\)，前两点至少存在一个。所以 \(v=u=3,t\le3\)，从而 \(Q\ge21\)。

若 \(p=1\) 且有 \(2+1+1\) 或平方自由四次点，其除子给 \(\alpha,\beta\ge4\)，足以推出 \(Q>12\)。

最后，若 \(p=1\) 且没有这两类点，则整个族恰由可能存在的 \(x^4\) 及若干 \(x^3y\) 构成。记混合点数为 \(h\ge1\)，纯点数为 \(\varepsilon\in\{0,1\}\)，则

\[
v=u=1+h,\qquad t=h+\varepsilon,\qquad
Q=12+7h-5\varepsilon\ge14.
\]

故 \(T=1\) 时始终有 \(Q+6>18\)。

### 两个三重复轴

设 \(T=2\)。若某个不属于 \(\mathcal T\) 的轴有平方，则 \(z,b_*\ge1,v\ge2\)。式 (22) 给

\[
Q+12\ge12+1+\frac{11}{4}+\frac{15}{4}=19.5>18.
\]

否则，所有不属于 \(\mathcal T\) 的轴均为平方自由轴。每个含这类轴的三次影子点都缺至少一条权二的上升边。完全支撑在 \(\mathcal T\) 两轴上的三次点至多有四个，因此

\[
4t\le7u-2(u-4)=5u+8.
\]

结合 \(u\le2v\)，得到

\[
Q+12\ge6v-\frac u4+2\ge\frac{11}{2}v+2.
\]

两条三重复轴给两个平方，而混合四次点另给一个交叉二次点，所以 \(v\ge3\)。于是 \(Q+12\ge18.5>18\)。

### 至少三个三重复轴

若 \(T\ge3\)，由式 (9) 的同型界有 \(Q\ge v/2\)。混合四次点保证 \(v\ge2\)，所以 \(Q+6T\ge19\)。

前面 \(T=0,1,2\) 的每个分支均严格大于十八，且 \(Q+6T\) 为整数。因此全部分支合并得到式 (20)。以上分类只按平方轴与三重复轴的数量和支撑结构分支，覆盖任意四次子族，没有扫描单项式族。

## 五层的高 conductor 半窗

回到式 (13) 的四根截面，假设 \(s=0\)、存在混合四次点且 \(c>9m/2\)。对四次点中指数至少三的任一轴，删去另一个因子后有

\[
3a_i\le c-2.
\]

因此 \(a_i<c-3m\)，其实际链长至少为四。这个轴已经属于三次重复轴与四次活跃轴的并集，式 (13) 恰计了前三条根链，所以可以再增加一条，没有重复计数。

应用式 (20) 于实际四次层，令 \(T\) 为这些轴的数量，得到

\[
\boxed{
6n-5m
\ge\mathcal B+Q_4+6T
\ge-18+19=1.
}
\tag{23}
\]

式 (17)、式 (19)、式 (23) 与纯高次点定理覆盖全部 \(q=5,R=1,m>6\) 情形，定理 2 得证。式 (23) 自身不依赖 \(c<5m\) 的严格性，因而没有遗漏 \(c=5m\) 的整数端点。

## 唯一最高点的间隙

下面的纤维引理暂时不涉及半群。设有限下闭集 \(A\subseteq\mathbb N^d\) 有 \(N\ge2\) 个点，各轴权重 \(\lambda_i>0\)，且 \(\operatorname{wt}(y)=\lambda\cdot y\)。设唯一最高点为 \(\gamma\)，次数 \(t=|\gamma|\)。记最高权为 \(M_A\)，次高权为 \(M_A-\kappa\)，其中 \(\kappa>0\)。

对每个 \(y\in A\)，令 \(\operatorname{top}_i(y)\) 为穿过 \(y\) 的第 \(i\) 方向纤维顶点。纤维亏损具有准确形式

\[
\boxed{
D_A:=
\sum_{i=1}^{d}\sum_{y\in A}
\bigl(M_A-\operatorname{wt}(\operatorname{top}_i(y))\bigr)
=dNM_A-(d+1)\sum_{y\in A}\operatorname{wt}(y).
}
\tag{24}
\]

右侧恒等式可逐条纤维求和得到，也即 [锐纤维亏损](deformation-sharpness.md) 使用的实际亏损账本。

第 \(i\) 方向恰有 \(\gamma_i+1\) 个基点的纤维顶点是 \(\gamma\)。这些零亏损项总计 \(t+d\) 个；其余 \(dN-t-d\) 个方向—基点对的顶点都不是 \(\gamma\)，各贡献至少 \(\kappa\)。所以

\[
\boxed{D_A\ge\kappa\bigl[d(N-1)-t\bigr].}
\tag{25}
\]

删去 \(\gamma\) 后的 \(C=A\setminus\{\gamma\}\) 仍下闭，其真实最大权为 \(M_C=M_A-\kappa\)，按式 (24) 用这个真实最大值定义 \(D_C\)。若 \(\gamma_i>0\)，原来经过 \(\gamma\) 的第 \(i\) 方向纤维在 \(C\) 中留下 \(\gamma_i\) 个点，顶点变为 \(\gamma-e_i\)。这条纤维每项的亏损为 \(\lambda_i-\kappa\ge0\)。不同方向分别计数，故

\[
\boxed{
D_C\ge
\sum_i\gamma_i(\lambda_i-\kappa)
=M_A-t\kappa\ge0.
}
\tag{26}
\]

最后一个非负性也可直接由每个被使用的轴权 \(\lambda_i\ge\kappa\) 得到。式 (25) 与式 (26) 是不同的界；后面的删除预算使用式 (26)。

## Primitive conductor 的单列核心

本节允许一般 \(e\ge3\)。设数值半群 \(T\) 的 \(c>m\) 为 primitive，记 \(W(T)=-k\)、\(k\ge0\)。本节的单列构造与通用预算不要求右 primitive 唯一，也不要求 \(m>3e\)。

令

\[
H=\langle P(T)\setminus\{c\}\rangle,\qquad d=e-2.
\]

这里 \(m\ge e\ge3\)。由于 \(c+1,c+2\in T\)，且其表达不可能使用 \(c\) 后再加小于 \(m\) 的正元素，所以这两个连续整数都属于 \(H\)。故 \(H\) 仍是数值半群。其余旧 primitive 不会因删去一个生成元而变得可分解，因而 \(H\) 的 multiplicity 仍为 \(m\)，嵌入维数为 \(e-1\)。

原 Apéry 集除 \(c\) 外的每个点都不能在表达中使用 \(c\)，因此它们属于 \(H\)，并仍是各自剩余类的最小值。只有 \(c\) 的剩余类被替换为

\[
\boxed{
\operatorname{wt}(\gamma)=c+\tau m,\qquad \tau\in\mathbb Z_{\ge1}.
}
\tag{27}
\]

在其余 \(d=e-2\) 个非 multiplicity 生成元上沿用同一字典序，可以选择

\[
\operatorname{Ap}(H,m)\longleftrightarrow A=C\cup\{\gamma\},
\]

其中 \(C\) 正是原 canonical 集删去 \(c\) 的孤立单位后留下的部分。原最大 Apéry 值 \(c+m-1\) 不等于 \(c\)，因此准确留在 \(C\) 中。于是

\[
\boxed{
|A|=m,\quad |C|=m-1,\quad
M_A=c+\tau m,\quad M_C=c+m-1,\quad
\kappa=(\tau-1)m+1.
}
\tag{28}
\]

这里 \(\gamma\) 是唯一最高点。它不是 \(H\) 的旧生成元，因为每个旧 primitive 都小于 \(c+m\)，故 \(t=|\gamma|\ge2\)。

### 删除与次数端点

\(T\) 与 \(H\) 只在一列相差

\[
c,c+m,\ldots,c+(\tau-1)m.
\]

令 \(S=T\setminus\{c\}\)。小于 \(c+m\) 的旧可分解元素没有使用 \(c\) 的表达，所以删除后仍可分解。非 strong 删除恰好对应 \(\tau=1\)，此时 \(H=S\)。若 \(\tau\ge2\)，则 \(c+m\notin H\)，在 \(S\) 中成为新的 primitive；任何更大的新候选都可写成 \(m+(x-m)\)，其中 \(x-m\ge c+1\) 属于 \(S\)，所以没有别的新 primitive。因此

\[
\boxed{
\begin{array}{ll}
\tau=1\quad(\text{非 strong}):&
c(S)=c+1,\quad n(S)=n,\quad e(S)=e-1,\\
& W(S)=-k-n-1;\\[2pt]
\tau\ge2\quad(\text{strong}):&
c(S)=c+1,\quad n(S)=n,\quad e(S)=e,\\
& W(S)=-k-1.
\end{array}
}
\tag{29}
\]

这些是实际变化式，没有假设子半群满足 Wilf。

对 \(\gamma_i>0\) 的任一方向，\(\gamma-e_i\in C\) 都给 \((t-1)(m+1)\le c+m-1\)，因此 \(t\le q+1\)。当 \(\tau=1\) 时，另有 \(t(m+1)\le c+m\)，从而 \(t\le q\)。

设

\[
J=(t-1)(\tau-1).
\]

式 (26)、式 (28) 及 \(M_A\ge t\kappa\) 给出

\[
\boxed{
\begin{gathered}
D_C\ge c+m-t-Jm,\\
c\ge(J-1)m+t,\qquad 0\le J\le q,\\
2\le t\le q+1,\qquad
\tau=1\Longrightarrow J=0,\ t\le q.
\end{gathered}
}
\tag{30}
\]

\(J\le q\) 使用 \(c\le qm\) 与 \(t>0\)。若为 strong，则 \(\tau-1\ge1\)，还直接有 \(t\le J+1\)。

### 一般嵌入维数的预算

原 Selmer 求和恒等式准确给出

\[
\boxed{
\sum_C\operatorname{wt}
=(m-1)c-mn+\frac{m(m-1)}2.
}
\tag{31}
\]

由于 \(C\) 的真实最大值确为 \(c+m-1\)，式 (24) 在维数 \(d=e-2\) 中给

\[
\begin{gathered}
D_C=(e-1)mn-(m-1)c+A_e,\\
A_e=\frac{m-1}{2}\bigl[(e-3)m-2(e-2)\bigr].
\end{gathered}
\tag{32}
\]

代入 \(en=c-k\)，得到

\[
\boxed{
eD_C=-(m-e)c-(e-1)mk+eA_e.
}
\tag{33}
\]

再使用式 (30) 的删顶下界，整理为

\[
\boxed{
c+(e-1)k
\le
\frac{e(e-3)m}{2}
-\frac{e(3e-5)}2
+\frac{e(e-2+t)}m
+eJ.
}
\tag{34}
\]

这里保留了真实的 \(J\) 项。strong 分支中它未被统一支付，不能把非 strong 的改进直接移植过去。

## 六生成元的非 strong 上界

回到 \(e=6,c>m\) primitive、\(W=-k\le0\)。上一批已经独立证明式 (3) 中的 \(R=1,m\ge23,n\ge4q-1,q\le10,c<10m\)；本稿定理 1–2 将下端提高到 \(q\ge6\)。这些输入对 \(k=0\) 同样成立，没有先用负例密度界处理零余量。

在六生成元中，式 (33) 准确化为

\[
\boxed{
6D_C=-(m-6)c-5mk+9m^2-33m+24.
}
\tag{35}
\]

若非 strong，则 \(\tau=1,J=0,t\le q\le10\)。直接代入式 (30) 得

\[
\boxed{
m(c+5k)\le9m^2-39m+24+6t.
}
\tag{36}
\]

由于 \(m\ge23\)，有 \(24+6t\le84<4m\)。所以 \(c+5k<9m-35\)，再用整数性得到

\[
c+5k\le9m-36.
\]

这就是式 (4)，并且严格给 \(c<9m\)，从而 \(q\le9\)。证明没有使用 \(W(H)\ge0\)；事实上该子半群的准确余量仍是式 (29) 中的 \(-n-1-k\)。

作为已经核准的附加限制，strong 时若 \(J\le6\)，则 \(t\le J+1\le7\)。式 (34) 给

\[
\boxed{
c+5k\le9m-3+\frac{66}{m}<9m
\qquad(m\ge23).
}
\tag{37}
\]

因此尚存的 \(q=10\) 分支必须为 strong，并满足 \(7\le J\le10\)。这只是同一预算的必要条件，没有排除该分支。

## 端点与依赖范围

当 \(m=e=6\) 时，直接由 \(n\ge q\) 得 \(W\ge6q-c=qm-c\ge0\)。若另有 \(c>m\) primitive，则 \(m\nmid c\)，所以 \(W\ge1\)。定理 1–2 的 \(m>6\) 条件与这个最大嵌入维数端点分别处理，没有把普通半群 \(c=m\) 的零值排除。\(S=\mathbb N\) 的 \(W=0\) 也不属于上述六生成元范围。

对于 primitive conductor 的非正反设，上一批右轴数量定理在 \(R\ge2\) 时已经给 \(W\ge U\ge1\)，其中 \(U=|P\cap[c,qm)|\)。因此 \(R=1\) 的使用发生在五层证明之前。任意右 primitive 的四层定理、唯一右 primitive 的五层定理，以及 primitive conductor 的窗口推论，三者量词不同。

本稿只使用已冻结的以下输入：canonical Apéry 下闭集及实际链账本、右轴为孤立单位的性质、上一批任意三次层加纯高次点的严格定理、以及上一批已覆盖零余量的 \(m\ge23,q\le10,c<10m\) 窗口。正规影子界、重复根余量、四次缺边引理、最高点间隙和单列删顶预算均在本文给出完整纸面证明。没有重新建立旧窗口，没有使用新的计算证据，也没有使用一般五生成元 Wilf。

四层和五层分层证明由作者提出，唯一理论子路线逐式重建根链并集、三次预算、低 conductor 分支与全部四次缺边分类；两个三重复轴分支由子路线给出独立简化。非 strong 删顶由子路线先提出，作者独立重建并推广到唯一最高点的间隙计数；单列核心、一般 \(e,\tau\) 系数及整数端点均由双方分别核验。

上述子路线参与构造与交审，不计作未参与构造者的独立全文终审。全文写成后由作者完整自读，并交唯一子路线全文复核；随后由未参与构造者完成独立全文终审，全部三十七式与证明审查通过，见 [全文审查](review-right-primitive-layer.md)。主文件转录由负责人另行安排。本文结果仍限于式 (1)–(4) 的新覆盖与式 (37) 的附加必要条件。
