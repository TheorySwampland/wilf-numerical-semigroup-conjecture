# 第六 conductor 层的实际左链

记录日期：2026-09-07。本文完整重读 [探索入口](../ENTRY.md)，从第二十五批已冻结的 [右 primitive 层数](right-primitive-layer.md) 继续。作者与唯一理论子任务全部采用纸面推导，数学程序执行次数为零，没有参数、同余或形状扫描，没有研究联网或 Git 操作。本路线另有独立短证 [六生成元 primitive conductor](six-generator-primitive-conductor.md)；这项零程序记录不代表负责人其他并行路线的计算用量。

记原数值半群为 \(T\)，其 multiplicity、conductor、嵌入维数为 \(m,c,e\)，primitive 集为 \(P\)。记

\[
n=|T\cap[0,c)|,\qquad W=en-c,\qquad q=\lceil c/m\rceil,\qquad
R=|(P\setminus\{m\})\cap[c,c+m)|.
\]

右 primitive 数 \(R\) 不计 multiplicity。

**定理 1：四次基底的全层左链界。** 设 \(e=6,R=1,q=6\)。若存在一份完整 canonical Apéry 截面，删去唯一右 primitive 的孤立单位后，剩余四轴截面含有一个四次点，则

\[
\boxed{n\ge m.}
\tag{1}
\]

该四次点可以是纯轴点。第五、六次层任意保留，不要求最高次数至多四。证明中的四层截断只是原模 \(m\) 上的部分链账本。

**定理 2：第六层的 Wilf 界。** 若 \(e=6,m>6,R=1,q=6\)，则

\[
\boxed{
W\ge0,\qquad c<6m\ \Longrightarrow\ W\ge1.
}
\tag{2}
\]

定理 1 没有覆盖四次层为空时的 \(n\ge m\)；该空层分支另由已有纯高次点严格定理支付。本文不把式 (2) 在 \(c=6m\) 的非负结论改写为普遍严格正。

**Primitive conductor 推论。** 对全部六生成元半群，有

\[
\boxed{
c>m\text{ 为 primitive},\quad q=6
\ \Longrightarrow\ W\ge1.
}
\tag{3}
\]

这里 \(R\ge2\) 的分支使用上一批右轴数量定理，\(m=e=6\) 的端点单独直接处理。

本文保留的是任意 conductor 的第六层左链判据。primitive conductor 的全部非正余量已由同批 [整数边界容量短证](six-generator-primitive-conductor.md) 统一处理；本稿不是该短证的依赖，也不再把旧的层数窗口当作尚未处理区域。一般 Wilf 猜想仍未由两稿解决。

## 原截面与新增链

本节至全层支付固定 \(e=6,R=1,q=6\)。从同一份字典序 canonical Apéry 截面剥离唯一右 primitive，得到

\[
\boxed{
C\subseteq\mathbb N^4,\qquad |C|=m-1,\qquad
\operatorname{wt}(y)=\sum_{i=1}^4 a_i y_i,\qquad
m+1\le a_i<c.
}
\tag{4}
\]

其实际值和原模 \(m\) 的标签均单射。唯一右 primitive 的链长为零，而其他四根均位于左侧。记

\[
M=c+m-1,\qquad
\ell(w)=\left\lceil\frac{c-w}{m}\right\rceil.
\]

由实际 Apéry 列有

\[
n=\sum_{y\in C}\ell(\operatorname{wt}(y)),\qquad \ell(0)=6,\qquad
\operatorname{wt}(C)\le M.
\]

即使被剥离的 primitive 是原最大 Apéry 值，也只使用这个实际上界，没有把它当作剩余最大值。由 \(5m<c\le6m\) 与 \(a_i\ge m+1\)，有

\[
\boxed{
|y|\le6\quad(y\in C),\qquad
\beta\le\alpha\in C,\ |\alpha|-|\beta|=h\ge1
\Longrightarrow \ell(\operatorname{wt}(\beta))\ge h.
}
\tag{5}
\]

后半式的直接证明是
\(\operatorname{wt}(\beta)\le M-h(m+1)<c-(h-1)m\)。

第六层还允许增加几类真实左链：

* 若 \(2e_i\in C\)，则 \(a_i\le M/2\)，所以 \(c-a_i\ge(c-m+1)/2>2m\)，即 \(\ell(a_i)\ge3\)。
* 若 \(3e_i\in C\)，则 \(a_i\le M/3\)，所以 \(c-a_i\ge(2c-m+1)/3>3m\)，即 \(\ell(a_i)\ge4\)。同一个条件还给 \(c-2a_i\ge(c-2m+2)/3>m\)，即 \(\ell(2a_i)\ge2\)。
* 若 \(2e_i+e_j,e_i+2e_j\in C\)，把两个权重上界相加，得到 \(3(a_i+a_j)\le2M\)，因而 \(\ell(a_i+a_j)\ge2\)。
* 若 \(2\beta\in C\) 且 \(|\beta|=2\)，则 \(\operatorname{wt}(\beta)\le M/2\)，所以 \(\ell(\operatorname{wt}(\beta))\ge3\)。

这些深度可合写为

\[
\boxed{
\begin{array}{c|c}
\text{存在的点或点对}&\text{相应链长下界}\\ \hline
2e_i&\ell(a_i)\ge3\\
3e_i&\ell(a_i)\ge4,\ \ell(2a_i)\ge2\\
2e_i+e_j,\ e_i+2e_j&\ell(a_i+a_j)\ge2\\
2\beta,\ |\beta|=2&\ell(\operatorname{wt}(\beta))\ge3
\end{array}
}
\tag{6}
\]

后面的计数对相同点取并集，避免把这些增加量与普通影子链重复相加。

## 四层的部分账本

令 \(F_j=\{y\in C:|y|=j\}\)。先只使用 \(F_2,F_3,F_4\)，允许第五、六次层同时存在。记

\[
v=|F_2|,\qquad u=|F_3|,\qquad t=|F_4|,\qquad
m_4=6+v+u+t.
\]

\(m_4\) 只是低四层加孤立右单位的点数，不是新半群的 multiplicity。

对整个二次层，令 \(\mathcal P_2\) 为有平方的轴集合，\(\mathcal E_0\) 为交叉二次点对应的边集合。因此

\[
v=|\mathcal P_2|+|\mathcal E_0|,\qquad |\mathcal E_0|\le6.
\]

将三次点分成纯三次、\(2+1\)、平方自由三次三类，数目分别为 \(x,y,z\)，所以 \(u=x+y+z\)。进一步记：

* \(\mathcal X\) 为纯三次轴集合，\(|\mathcal X|=x\)。
* \(\mathcal A\) 为在三次层以指数至少二出现的轴集合，\(a=|\mathcal A|\)。
* \(r\) 为三次层的活跃轴数。
* \(\mathcal E\) 为三次层的二次影子中的交叉边集合；完整二次影子记为 \(V_3\)，所以 \(|V_3|=a+|\mathcal E|\)。
* \(\mathcal E_y\) 为至少出现在一个 \(2+1\) 点中的交叉边集合。
* \(\mathcal D\) 为两个 \(2+1\) 方向都存在的交叉边集合；其端点均属于 \(\mathcal A\)。
* \(\mathcal E_\triangle=\mathcal E\setminus\mathcal E_y\)。

于是

\[
\boxed{
y=|\mathcal E_y|+|\mathcal D|,\qquad
\mathcal E=\mathcal E_y\mathbin{\dot\cup}\mathcal E_\triangle.
}
\tag{7}
\]

对四次层，令 \(V_4,U_4\) 为二次、三次影子，记 \(u_4=|U_4|\)。令 \(\mathcal P\) 为 \(V_4\) 中有平方的轴集合，\(p=|\mathcal P|\)，\(\mathcal E_4\) 为 \(V_4\) 的交叉边集合。

四次偶指数点只有纯四次和 \(2+2\) 两类。记它们的数目为 \(D_4\)，并记其互异半点集为

\[
\mathcal H_4=\{\beta:|\beta|=2,\ 2\beta\in F_4\},\qquad
|\mathcal H_4|=D_4.
\]

定义由式 (6) 保证至少两条链的二次点集

\[
\mathcal B_2=
\{2e_i:i\in\mathcal X\}\ \cup\
\{e_i+e_j:\{i,j\}\in\mathcal D\}.
\]

它满足 \(\mathcal B_2\subseteq V_3\)，而
\(\mathcal H_4\subseteq V_4\subseteq V_3\)。

由式 (5)–(6)，可以取下面的部分链账本：

\[
\boxed{
\begin{aligned}
N_4={}&10+r+|\mathcal P_2\cup\operatorname{supp}(F_4)|+x\\
&+|V_3|+|\mathcal B_2\cup V_4|+D_4+u_4,\qquad n\ge N_4.
\end{aligned}
}
\tag{8}
\]

常数十是零点六条链加四条左根基线。根在三次影子中增加一次，在 \(\mathcal P_2\cup\operatorname{supp}(F_4)\) 中再增加一次，纯三次根再增加一次。若某个平方根不在三次影子中，这样仅计两条，仍低于式 (6) 允许的三条。每个纯三次根则已经处于前两集合中，准确可计四条。

二次点的三次影子计第一条，\(\mathcal B_2\cup V_4\) 计第二条，\(\mathcal H_4\) 计第三条；三次点的四次影子计第一条。各层嵌套与集合并集保证没有重复使用同一条链。

下面证明，只要 \(F_4\ne\varnothing\)，总有 \(N_4\ge m_4\)。

## 四次层去偶点的预算

本节只研究任意四变量四次点族 \(F_4\)。将其三次影子 \(U_4\) 按纯三次、\(2+1\)、平方自由三次分为 \(x_4,y_4,z_4\) 个点。定义

\[
g_4=t-u_4-D_4.
\]

给上升边 \(\beta\to\beta+e_i\) 权重 \(\beta_i+1\)。每个三次点送出的总权为七，每个四次点收到的总权为四。

先从全部三次后继中去掉所有偶指数四次候选：每个纯三次点去掉一条权四边，每个 \(2+1\) 点去掉通向 \(2+2\) 的权二边。再把实际保留的偶指数四次点加回，每个点准确补回总入权四。因此

\[
\boxed{
4t\le7u_4-4x_4-2y_4+4D_4,\qquad
4g_4\le-x_4+y_4+3z_4.
}
\tag{9}
\]

每条交叉边至多支持两个 \(2+1\) 方向，且在四变量中至多属于两个平方自由三次点，故

\[
y_4\le2|\mathcal E_4|,\qquad
3z_4\le2|\mathcal E_4|.
\]

由式 (9) 得

\[
\boxed{g_4\le|\mathcal E_4|.}
\tag{10}
\]

### 按平方轴细化

把 \(\mathcal E_4\) 分成两端都属于 \(\mathcal P\)、恰一端属于 \(\mathcal P\)、两端都不属于 \(\mathcal P\) 的边，数目记为 \(E_{PP},E_{PQ},E_{QQ}\)。重复轴必须是平方轴，所以

\[
y_4\le2E_{PP}+E_{PQ}.
\]

再用平方自由三次点的边计数，式 (9) 给

\[
4g_4
\le4E_{PP}+3E_{PQ}+2E_{QQ}.
\]

当 \(p=1,2,3,4\) 时，右侧分别至多为十五、十八、二十一、二十四。例如 \(p=2\) 时，三项上界为 \(4\cdot1+3\cdot4+2\cdot1=18\)。由整数性得到

\[
\boxed{g_4\le p+2.}
\tag{11}
\]

若 \(p=0\) 且 \(F_4\ne\varnothing\)，唯一四次点为平方自由四次点，\(g_4=1-4=-3\)，故式 (11) 同样成立。

### 至多一个平方轴

还可以证明更强的

\[
\boxed{p\le1\ \Longrightarrow\ g_4\le0.}
\tag{12}
\]

\(p=0\) 已直接算出。若 \(p=1\)，设唯一平方轴为 \(x\)。除可能存在的偶点 \(x^4\) 外，四次点只能是 \(x^3y\)、\(x^2yz\) 或平方自由四次点。作如下单射到三次影子：

\[
x^3y\longmapsto x^2y,\qquad
x^2yz\longmapsto xyz,\qquad
xyzw\longmapsto yzw.
\]

第一类图像重复 \(x\)，第二类平方自由且含 \(x\)，第三类平方自由且不含 \(x\)；同类内部也互异。所以 \(t-D_4\le u_4\)，式 (12) 得证。

## 四层账本的统一支付

令

\[
h=|\mathcal X\cup\mathcal P|,\qquad
o=|\operatorname{supp}(F_4)\setminus\mathcal P_2|.
\]

有 \(h\ge p,o\ge0,\mathcal P\subseteq\mathcal A\)。二次集合按平方与交叉边分拆后，

\[
|\mathcal B_2\cup V_4|
=h+|\mathcal D|+|\mathcal E_4\setminus\mathcal D|.
\]

在式 (8) 中代入 \(v=|\mathcal P_2|+|\mathcal E_0|\)、\(u=x+y+z\) 及式 (7)，先得到准确差式，再仅使用 \(|\mathcal E_0|\le6\)：

\[
\boxed{
\begin{aligned}
N_4-m_4
={}&4+r+o+a+h-z+|\mathcal E_\triangle|
 +|\mathcal E_4\setminus\mathcal D|-g_4-|\mathcal E_0|\\
\ge{}&r-2+o+a+h-z+|\mathcal E_\triangle|
 +|\mathcal E_4\setminus\mathcal D|-g_4.
\end{aligned}
}
\tag{13}
\]

由式 (10)，以及 \(\mathcal D\) 两端都属于 \(\mathcal A\)，还有

\[
\boxed{
g_4-|\mathcal E_4\setminus\mathcal D|
\le|\mathcal E_4\cap\mathcal D|
\le\binom a2.
}
\tag{14}
\]

以下按三次重复轴数 \(a=0,\ldots,4\) 完整分类。因为 \(F_4\ne\varnothing\)，三次层非空；总有 \(a\le r\le4\) 及 \(z\le\binom r3\le r\)。

**\(a=0\)。** 三次点全部平方自由，故 \(r\ge3,y=0,\mathcal E_\triangle=\mathcal E\)，且 \(3z\le2|\mathcal E|\)。又有 \(p=0,g_4\le0\)。式 (13) 至少为 \(r-2+z/2\ge0\)。

**\(a=1\)。** 有 \(p\le1,g_4\le0\)，式 (13) 至少为

\[
r-1+h-z+|\mathcal E_\triangle|.
\]

若 \(r\le3\)，则 \(z\le1\)；结合 \(r=1\) 时 \(z=0\)，下界非负。若 \(r=4,z\le3\)，同样非负。最后，若 \(r=4,z=4\)，四个平方自由三次点给 \(|\mathcal E|=6\)，而唯一重复轴最多产生三个 \(2+1\) 点，所以 \(y\le3\)、\(|\mathcal E_\triangle|\ge3\)，下界仍非负。

**\(a=2\)。** 若 \(p\le1\)，用式 (12)，式 (13) 至少为 \(r-z\ge0\)。若 \(p=2\)，用式 (14) 及 \(h\ge2\)，下界至少为 \(r+1-z\ge0\)。

**\(a=3\)。** 若 \(p\le1\)，用式 (12)，下界至少为 \(r+1-z\ge0\)。若 \(p\ge2\)，用式 (14) 的上界三及 \(h\ge2\)，下界至少为 \(r-z\ge0\)。

**\(a=4\)。** 此时 \(r=4\)。用式 (11) 及 \(h\ge p\)，式 (13) 至少为 \(4-z\ge0\)。

至此全部分支给出

\[
\boxed{F_4\ne\varnothing\ \Longrightarrow\ N_4\ge m_4.}
\tag{15}
\]

证明仅使用低四层的真实点与原链长度。因此式 (15) 在第五、六次层非空时仍可作为同一原半群的部分账本，不能把 \(m_4\) 当成另一个模数。

## 第五层的唯一一单位费用

令 \(f_5=|F_5|\)。记第五层的活跃轴集合为 \(\mathcal S_5\)，二次、三次、四次影子为 \(V_5,U_5,T_5\)，其后三者基数为 \(v_5,u_5,t_5\)。

在 \(N_4\) 上可以继续增加：

* \(\mathcal S_5\setminus\mathcal X\) 中根的第四条链；这些根已处于三次、四次影子中，但此前没有用纯三次条件领取第四条。
* \(V_5\setminus\mathcal H_4\) 中二次点的第三条链。
* \(U_5\) 中三次点的第二条链。
* \(T_5\) 中四次点的第一条链。

因此扣除新第五层点数后的净量为

\[
\boxed{
L_5=
|\mathcal S_5\setminus\mathcal X|
+|V_5\setminus\mathcal H_4|
+u_5+t_5-f_5.
}
\tag{16}
\]

由加权上升边计数，有 \(f_5\le8t_5/5\)、\(t_5\le7u_5/4\)。四变量三次影子至多二十点，所以

\[
\boxed{
L_5\ge u_5+t_5-f_5
\ge u_5-\frac35t_5
\ge-\frac{u_5}{20}\ge-1.
}
\tag{17}
\]

若 \(L_5<0\)，整数性迫使 \(L_5=-1\)。式 (17) 中每步均须取等，故

\[
\boxed{
u_5=20,\qquad t_5=35,\qquad f_5=56.
}
\tag{18}
\]

这意味着第五层是四变量完整第五次层，并强制二、三、四次层全部完整。此时式 (8) 的每项可直接准确计算：

\[
\boxed{
N_4=6+16+30+20=72,\qquad
m_4=6+10+20+35=71.
}
\tag{19}
\]

四根共计十六条链，十个二次点各计三条，二十个三次点各计一条。于是四层基底的一单位余量准确支付 \(L_5=-1\)。

如果不出现式 (18)，则 \(L_5\ge0\)，直接由式 (15) 支付。故在全部情形中均有

\[
N_4-m_4+L_5\ge0.
\]

这里完整第五层只是正规界的负整数端点，不是需要程序搜索的例外族。

## 第六层的严格增量

令 \(f_6=|F_6|\)，其一次至五次影子数分别为 \(r_6,v_6,u_6,t_6,s_6\)。在前面的账本上，每个相应点再领取下一条链：根的第五条、二次点的第四条、三次点的第三条、四次点的第二条、五次点的第一条。因此

\[
\boxed{
L_6=r_6+v_6+u_6+t_6+s_6-f_6.
}
\tag{20}
\]

全部这些点已经处于所需的低次影子或前一步并集中，新计的层号不同，没有重复领取。由

\[
f_6\le\frac32s_6,\qquad s_6\le\frac85t_6,
\]

得到

\[
\boxed{
L_6\ge r_6+v_6+u_6+\frac15t_6\ge0,
}
\tag{21}
\]

并且 \(F_6\ne\varnothing\) 时严格为正。

由于原截面次数至多六，原来的完整点数为 \(m=m_4+f_5+f_6\)，而式 (16)、式 (20) 正是新增链数减新增点数。因此

\[
\boxed{
n-m\ge(N_4-m_4)+L_5+L_6\ge0.
}
\tag{22}
\]

这证明定理 1。若第六层非空，式 (21) 还给 \(n>m\)，但定理 1 的一般结论只取 \(n\ge m\)。

## 严格性与适用范围

对 \(e=6,m>6,R=1,q=6\)，若所选截面含四次点，式 (22) 给 \(W\ge6m-c\ge0\)，当 \(c<6m\) 时至少为一。

若四次层为空，第五、六次层也为空，完整原截面的高次点条件由 [纯高次点定理](right-axis-surplus.md) 直接覆盖，给 \(W\ge1\)。这只使用旧定理支付该空层分支，没有据此声称其 \(n\ge m\)。定理 2 得证。

现在另设 \(c>m\) 为 primitive。若 \(R\ge2\)，上一批右轴数量定理给 \(W\ge|P\cap[c,qm)|\ge1\)。若 \(m=e=6\)，由 \(n\ge q\) 得 \(W\ge qm-c\)，而 primitive \(c>m\) 不可能被 \(m\) 整除，故仍严格为正。剩余 \(m>6,R=1,q=6\) 由定理 2 支付，同样因 \(m\nmid c\) 排除 \(c=6m\)。因此 primitive conductor 推论得证。

## 证据与范围

本稿的主要新输入是第六 conductor 层的平方根、纯三次根及配对二次链长；这些余量与四次影子必须取并集。四层支付保留所有旧平方、全部交叉二次点以及三次点的三种类型，允许第五、六次层同时存在。去偶点边计数与按重复轴数的分类给出完整纸面基底；第五层唯一负整数端点由完整低层的一单位余量支付，第六层则给严格正增量。

四层部分账本、全部去偶点计数与五个重复轴分支由作者提出，唯一理论子路线分别重建并寻找重计和漏分支；第五、六层增量及完整第五层端点也已逐式交审。全部数学推导均为纸面，本路线数学程序执行次数为零。

旧输入只包括 canonical Apéry 构造、实际链账本、纯高次点严格定理及右轴数量定理。本文不重做旧四层、五层证明，不使用新增计算证书，不把四层部分点数当作原 multiplicity，也不把三次、四次截断当作另一个半群。

作者完整自读与唯一子路线的全文构造复核均已通过；该子路线参与推导。其后，未参与推导、写作及构造复核的审查者已完成 [独立全文终审](review-q-six-quartic-left.md)，全部二十二式通过（PASS），无必要数学修订。主文件转录由负责人安排。本稿的独立价值是定理 1 的实际左链下界，以及定理 2 在任意 conductor 下的第六层非负结论。关于全部 primitive conductor 的严格定理另见同批短证，一般研究目标保持未完成。
